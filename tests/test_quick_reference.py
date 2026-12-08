"""Guard for the Quick Reference section of .claude/commands/assumable-loan.md.

Every P&I figure in that section must equal what tools/formulas.py computes
(half-up to cents, printed with thousands separators). All loans are invented.
"""

import os
import re
import sys
import unittest
from decimal import Decimal as D, ROUND_HALF_UP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import formulas  # noqa: E402

DOC = os.path.join(ROOT, ".claude", "commands", "assumable-loan.md")
HEADING = "## Quick Reference Formulas"
ROW = re.compile(
    r"^\|\s*\$?([\d,]+)\s*\|\s*(\d+(?:\.\d+)?)%\s*\|\s*(\d+)\s*\|"
    r"\s*\$?([\d,]+\.\d\d)\s*\|\s*$"
)
INVEST = re.compile(r"^\$([\d,]+) × (\d+(?:\.\d+)?)% / 12 = \$([\d,]+\.\d\d)/mo$")


def read_doc():
    with open(DOC, encoding="utf-8") as fh:
        return fh.read()


def section():
    text = read_doc()
    start = text.index(HEADING)
    return text[start:]


def rows():
    out = []
    for line in section().splitlines():
        m = ROW.match(line)
        if m:
            out.append(m.groups())
    return out


def fmt(value):
    return "{:,.2f}".format(value)


class QuickReference(unittest.TestCase):
    def test_a_every_table_figure_matches_the_tool(self):
        found = rows()
        self.assertTrue(found, "no table rows found in the Quick Reference")
        for principal, rate, years, shown in found:
            p = D(principal.replace(",", ""))
            expected = fmt(formulas.monthly_payment(p, D(rate), int(years)))
            self.assertEqual(
                shown, expected,
                "P&I for %s at %s%% over %s years" % (principal, rate, years),
            )

    def test_b_table_is_not_silently_empty(self):
        self.assertGreaterEqual(len(rows()), 7)

    def test_c_open_definitions_stay_marked(self):
        text = read_doc()
        self.assertIn("#### Assumptions, not tested", text)
        self.assertIn("definition not settled", text)
        self.assertNotIn("not ruled", text)

    def test_d_no_dollar_figure_outside_table_and_investment_example(self):
        invest = 0
        for line in section().splitlines():
            if "$" not in line or ROW.match(line):
                continue
            m = INVEST.match(line)
            self.assertIsNotNone(m, "stray dollar figure: %r" % line)
            invest += 1
            principal = D(m.group(1).replace(",", ""))
            rate = D(m.group(2))
            result = (principal * rate / D(100) / D(12)).quantize(
                D("0.01"), rounding=ROUND_HALF_UP)
            self.assertEqual(m.group(3), fmt(result))
        self.assertEqual(invest, 1)


if __name__ == "__main__":
    unittest.main()
