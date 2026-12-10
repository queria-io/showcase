import unittest

from check_normalized_stacks import problems


def vega(axis, stack="normalize"):
    return (
        '\x60\x60\x60chart\n'
        f'{{"data": {{"name": "counts"}}, "encoding": {{"{axis}": '
        f'{{"stack": "{stack}", "title": "Share", "axis": {{"format": "%"}}}}}}}}\n'
        '\x60\x60\x60\n'
    )


def mosaic(axis, *, field="n", options="", domain="", query="SELECT n FROM counts"):
    group_axis = "y" if axis == "x" else "x"
    return (
        f'\x60\x60\x60sql id=counts_v\n{query}\n\x60\x60\x60\n'
        f'\x60\x60\x60spec\n'
        f'{axis}Label: Share\n{axis}TickFormat: "%"\n{domain}'
        f'plot:\n  - mark: bar{axis.upper()}\n    data: {{from: counts_v}}\n    {axis}: {field}\n    {group_axis}: group_id\n{options}'
        '\x60\x60\x60\n'
    )


class NormalizationCheckTests(unittest.TestCase):
    def test_rejects_percent_formatted_raw_counts_in_both_orientations(self):
        for axis in ("x", "y"):
            with self.subTest(axis=axis):
                issues = list(problems(vega(axis), mosaic(axis)))
                self.assertEqual(len(issues), 1)
                self.assertIn("100% stack normalization is missing", issues[0])

    def test_axis_limits_alone_do_not_normalize_counts(self):
        self.assertTrue(list(problems(vega("x"), mosaic("x", domain="xDomain: [0, 1]\n"))))

    def test_accepts_explicit_mark_normalization(self):
        self.assertFalse(list(problems(vega("y"), mosaic("y", options="    offset: normalize\n"))))

    def test_accepts_inline_rows_with_mark_normalization(self):
        output = mosaic("x", options="    offset: normalize\n").replace(
            "{from: counts_v}", "[{group_id: sample, n: 2}]"
        )
        self.assertFalse(list(problems(vega("x"), output)))

    def test_accepts_sql_shares_on_a_unit_axis(self):
        output = mosaic(
            "x", field="share", domain="xDomain: [0, 1]\n",
            query="SELECT *, n::DOUBLE / SUM(n) OVER (PARTITION BY group_id) AS share FROM counts",
        )
        self.assertFalse(list(problems(vega("x"), output)))

    def test_running_total_is_not_a_stack_total(self):
        output = mosaic(
            "x", field="share", domain="xDomain: [0, 1]\n",
            query="SELECT *, n / SUM(n) OVER (PARTITION BY group_id ORDER BY n) AS share FROM counts",
        )
        self.assertTrue(list(problems(vega("x"), output)))

    def test_wrong_partition_does_not_normalize_the_stacks(self):
        output = mosaic(
            "x", field="share", domain="xDomain: [0, 1]\n",
            query="SELECT *, n / sum(n) OVER (PARTITION BY color) AS share FROM counts",
        )
        self.assertTrue(list(problems(vega("x"), output)))

    def test_commented_out_normalization_does_not_count(self):
        output = mosaic(
            "x", field="share", domain="xDomain: [0, 1]\n",
            query="-- SELECT n / sum(n) OVER (PARTITION BY group_id) AS share\nSELECT n AS share FROM counts",
        )
        self.assertTrue(list(problems(vega("x"), output)))

    def test_unrelated_percent_chart_is_ignored(self):
        self.assertFalse(list(problems(vega("x", stack="zero"), mosaic("x"))))

    def test_missing_converted_chart_is_an_error(self):
        issues = list(problems(vega("x"), "Plain text."))
        self.assertEqual(len(issues), 1)
        self.assertIn("found 0", issues[0])
