"""Check that legacy 100%-stacked charts keep their normalization after conversion."""

import argparse
import re
import subprocess
from pathlib import Path

import yaml


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def fences(markdown):
    lines = markdown.splitlines()
    index = 0
    while index < len(lines):
        opening = re.fullmatch(r" {0,3}(\x60{3,}|~{3,})(.*)", lines[index])
        index += 1
        if not opening:
            continue
        fence, info = opening.groups()
        closing = re.compile(r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*")
        start = index
        while index < len(lines) and not closing.fullmatch(lines[index]):
            index += 1
        if index < len(lines):
            yield start, info.strip().split(), "\n".join(lines[start:index])
        index += 1


def records(node):
    if isinstance(node, dict):
        yield node
        for child in node.values():
            yield from records(child)
    elif isinstance(node, list):
        for child in node:
            yield from records(child)


def legacy_axes(markdown):
    for _, info, body in fences(markdown):
        if info[:1] != ["chart"] or "normalize" not in body:
            continue
        for node in records(yaml.safe_load(body)):
            encoding = node.get("encoding") or {}
            source = (node.get("data") or {}).get("name")
            for axis in ("x", "y"):
                channel = encoding.get(axis, {})
                if isinstance(channel, dict) and channel.get("stack") == "normalize":
                    if not source:
                        raise ValueError(f"normalized {axis} axis has no named Vega data source")
                    yield axis, source, channel.get("title"), (channel.get("axis") or {}).get("format")


def converted_blocks(markdown):
    marks = []
    queries = {}
    for line, info, body in fences(markdown):
        if info[:1] == ["sql"]:
            for option in info[1:]:
                if option.startswith("id="):
                    queries[option[3:]] = body
        if info[:1] != ["spec"]:
            continue
        for plot in records(yaml.safe_load(body)):
            for mark in plot.get("plot") or []:
                if isinstance(mark, dict):
                    marks.append((line, plot, mark))
    return marks, queries


def sql_normalizes(query, field, group):
    if not isinstance(field, str) or not isinstance(group, str):
        return False
    # The supported SQL form divides each value by the total for its stack.
    query = re.sub(r"--[^\n]*|/\*.*?\*/", "", query, flags=re.DOTALL)
    column = r'(?:"[^"]+"|\b\w+)'
    group = re.escape(group)
    partition = rf'(?:"{group}"|{group})'
    pattern = (
        rf"(?P<value>{column})(?:::\w+)?\s*/\s*sum\(\s*(?P=value)\s*\)"
        rf'\s*over\s*\(\s*partition\s+by\s+{partition}\s*\)\s+as\s+"?'
        + re.escape(field)
        + r'"?(?=\s|,|$)'
    )
    return bool(re.search(pattern, query, re.IGNORECASE))


def problems(previous, converted):
    marks, queries = converted_blocks(converted)
    for axis, source, label, tick_format in legacy_axes(previous):
        matches = []
        for line, plot, mark in marks:
            if mark.get("mark") != f"bar{axis.upper()}":
                continue
            data = mark.get("data")
            new_source = data.get("from") if isinstance(data, dict) else None
            if new_source in {source, source + "_v"} or (label and plot.get(axis + "Label") == label):
                matches.append((line, plot, mark, new_source))
        name = f"{source} ({axis}, {label or 'untitled'})"
        if len(matches) != 1:
            yield f"{name}: expected one corresponding bar mark, found {len(matches)}"
            continue
        line, plot, mark, new_source = matches[0]
        if tick_format and plot.get(axis + "TickFormat") != tick_format:
            yield f"{line}: {name}: axis tick format changed from {tick_format!r}"
        if mark.get("offset") == "normalize":
            continue
        group_axis = "y" if axis == "x" else "x"
        normalized = sql_normalizes(queries.get(new_source, ""), mark.get(axis), mark.get(group_axis))
        if plot.get(axis + "Domain") != [0, 1] or not normalized:
            yield f"{line}: {name}: 100% stack normalization is missing (normalize the mark, or plot the SQL share on [0, 1])"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before-ref", required=True, help="Git revision with the Vega-Lite articles")
    parser.add_argument("--after-ref", help="Git revision to check instead of the working tree")
    args = parser.parse_args()
    paths = git("ls-tree", "-r", "--name-only", args.before_ref, "--", "content/showcase").splitlines()
    checked = 0
    errors = []
    for path in paths:
        if not path.endswith("/index.md"):
            continue
        previous = git("show", f"{args.before_ref}:{path}")
        count = sum(1 for _ in legacy_axes(previous))
        if not count:
            continue
        converted = git("show", f"{args.after_ref}:{path}") if args.after_ref else Path(path).read_text(encoding="utf-8")
        checked += count
        errors.extend(f"{path}:{problem}" for problem in problems(previous, converted))
    if errors:
        print("\n".join(errors))
    print(f"Checked {checked} legacy 100% stack axis(es); {len(errors)} problem(s).")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
