"""Tests for tools/formulas.py. Exact Decimal assertions, no tolerance.

Rounding rule under test: Decimal, half-up to cents; the monthly payment is
rounded to cents; each month's interest is rounded to cents; principal paid is
payment minus interest; the final payment of the term clears the balance.
All figures are invented.
"""

import os
import subprocess
import sys
import unittest
from decimal import Decimal as D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import formulas  # noqa: E402

ROWS = [
    (D(3000), D(3000)), (D(600), D(800)), (D(500), D(700)),
    (D(2000), D(3000)), (D(1500), D(2000)), (D(200), D(200)),
    (D(1200), D(1200)), (D(1800), D(2400)), (D(467), D(467)),
]
ROW_ARGS = ["--row", "3000,3000", "--row", "600,800", "--row", "500,700",
            "--row", "2000,3000", "--row", "1500,2000", "--row", "200,200",
            "--row", "1200,1200", "--row", "1800,2400", "--row", "467,467"]


def run_cli(*args):
    return subprocess.run([sys.executable, os.path.join("tools", "formulas.py")] + list(args),
                          cwd=ROOT, capture_output=True, text=True)


class ClosingTests(unittest.TestCase):
    def check(self, price):
        return formulas.closing_check(D(price), ROWS)

    def test_1A_flag_below(self):
        low, high, bench, status = self.check(400000)
        self.assertEqual((low, high, bench), (D("11267.00"), D("13767.00"), D("10000.00")))
        self.assertEqual(status, "below")

    def test_1B_inside(self):
        self.assertEqual(self.check(480000)[3], "inside")
        self.assertEqual(self.check(480000)[2], D("12000.00"))

    def test_1C_low_boundary_no_flag(self):
        low, _, bench, status = self.check(450680)
        self.assertEqual(bench, D("11267.00"))
        self.assertEqual(bench, low)
        self.assertEqual(status, "inside")

    def test_high_boundary_no_flag(self):
        _, high, bench, status = self.check(550680)
        self.assertEqual(bench, D("13767.00"))
        self.assertEqual(bench, high)
        self.assertEqual(status, "inside")

    def test_above_high_flags(self):
        self.assertEqual(self.check(550720)[3], "above")

    def test_cli_prints_flag_and_exits_zero(self):
        r = run_cli("closing", "--price", "400000", *ROW_ARGS)
        self.assertEqual(r.returncode, 0)
        self.assertIn("2.5% of price = 10,000.00", r.stdout)
        self.assertIn("FLAG: 2.5% of price is below the low total", r.stdout)
        self.assertIn("Low total: 11,267.00", r.stdout)
        self.assertIn("High total: 13,767.00", r.stdout)

    def test_cli_ok_line(self):
        r = run_cli("closing", "--price", "480000", *ROW_ARGS)
        self.assertEqual(r.returncode, 0)
        self.assertIn("OK: 2.5% of price is inside the rows' range", r.stdout)
        self.assertNotIn("FLAG", r.stdout)


class FiveYearTests(unittest.TestCase):
    def test_2A(self):
        t = formulas.five_year_total(D(300000), D(8000), D(5000), D(1500), D(300), D(100), D(50))
        self.assertEqual(t["monthly"], D(1950))
        self.assertEqual(t["monthly_x60"], D(117000))
        self.assertEqual(t["reserve"], D("250.00"))
        self.assertEqual(t["reserve_x60"], D("15000.00"))
        self.assertEqual(t["total"], D("145000.00"))

    def test_2B_no_hoa_no_repairs(self):
        t = formulas.five_year_total(D(240000), D(6000), D(0), D(1200), D(200), D(80), D(0))
        self.assertEqual(t["total"], D("106800.00"))

    def test_hoa_defaults_zero(self):
        t = formulas.five_year_total(D(240000), D(6000), D(0), D(1200), D(200), D(80))
        self.assertEqual(t["total"], D("106800.00"))

    def test_cli_wording(self):
        r = run_cli("fiveyear", "--price", "300000", "--closing", "8000", "--repairs", "5000",
                    "--payment", "1500", "--tax", "300", "--insurance", "100", "--hoa", "50")
        self.assertEqual(r.returncode, 0)
        self.assertIn("60 x", r.stdout)
        self.assertIn("reserve", r.stdout)
        self.assertIn("TOTAL", r.stdout)
        self.assertIn("145,000.00", r.stdout)


class LoanTests(unittest.TestCase):
    def test_3A_zero_rate(self):
        payment, cols = formulas.loan_columns(D(120000), D(0), 10)
        self.assertEqual(payment, D("1000.00"))
        self.assertEqual(cols[5]["paid"], D("60000.00"))
        self.assertEqual(cols[5]["principal_paid"], D("60000.00"))
        self.assertEqual(cols[5]["interest_paid"], D("0.00"))
        self.assertEqual(cols[5]["balance"], D("60000.00"))
        self.assertEqual(cols[10]["balance"], D("0.00"))

    def test_3B_positive_rate(self):
        payment, cols = formulas.loan_columns(D(200000), D(6), 30)
        self.assertEqual(payment, D("1199.10"))
        self.assertEqual(cols[5]["months"], 60)
        self.assertEqual(cols[5]["paid"], D("71946.00"))
        self.assertEqual(cols[5]["principal_paid"], D("13891.20"))
        self.assertEqual(cols[5]["interest_paid"], D("58054.80"))
        self.assertEqual(cols[5]["balance"], D("186108.80"))
        self.assertEqual(cols[10]["months"], 120)
        self.assertEqual(cols[10]["paid"], D("143892.00"))
        self.assertEqual(cols[10]["principal_paid"], D("32628.40"))
        self.assertEqual(cols[10]["interest_paid"], D("111263.60"))
        self.assertEqual(cols[10]["balance"], D("167371.60"))
        for h in (5, 10):
            self.assertEqual(cols[h]["paid"], cols[h]["principal_paid"] + cols[h]["interest_paid"])

    def test_short_term_caps_and_says_so(self):
        _, cols = formulas.loan_columns(D(120000), D(0), 5)
        self.assertEqual(cols[10]["months"], 60)
        self.assertTrue(cols[10]["capped"])
        self.assertFalse(cols[5]["capped"])
        self.assertEqual(cols[10]["balance"], D("0.00"))
        r = run_cli("loan", "--principal", "120000", "--rate-pct", "0", "--years", "5")
        self.assertIn("term is shorter", r.stdout)

    def loan_out(self, invest, appreciation):
        r = run_cli("loan", "--principal", "200000", "--rate-pct", "6", "--years", "30",
                    "--cash-available", "400000", "--cash-to-close", "11267",
                    "--invest-rate-pct", invest, "--home-value", "300000",
                    "--appreciation-pct", appreciation)
        self.assertEqual(r.returncode, 0, r.stderr)
        head, sep, tail = r.stdout.partition("Assumptions, not tested")
        self.assertEqual(sep, "Assumptions, not tested")
        return head, tail

    def test_invariance_of_tested_block(self):
        h0, t0 = self.loan_out("0", "0")
        h1, t1 = self.loan_out("4.5", "3")
        h2, t2 = self.loan_out("7", "10")
        self.assertEqual(h0, h1)
        self.assertEqual(h1, h2)
        self.assertIn("Cash retained (available - to close): 388,733.00", h0)
        self.assertNotEqual(t1, t2)
        self.assertIn("4.5%", t1)
        self.assertIn("3%", t1)
        self.assertIn("7%", t2)
        self.assertIn("10%", t2)
        for word in ("compounded monthly", "compounded annually"):
            self.assertIn(word, t1)
            self.assertNotIn(word, h1)
        for rate in ("4.5", "3"):
            self.assertIn(rate, t1)
            self.assertNotIn(rate + "%", h1)

    def test_cash_retained_needs_both(self):
        r = run_cli("loan", "--principal", "200000", "--rate-pct", "6", "--years", "30",
                    "--cash-available", "400000")
        self.assertNotIn("Cash retained", r.stdout)

    def test_wording(self):
        r = run_cli("loan", "--principal", "200000", "--rate-pct", "6", "--years", "30")
        self.assertIn("Assumptions, not tested", r.stdout)
        self.assertIn("Monthly payment: 1,199.10", r.stdout)


class RefusalTests(unittest.TestCase):
    def refuses(self, *args):
        r = run_cli(*args)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, "")
        self.assertNotEqual(r.stderr, "")

    def test_negative_price(self):
        self.refuses("closing", "--price", "-1", "--row", "3000,3000")

    def test_zero_price(self):
        self.refuses("fiveyear", "--price", "0", "--closing", "8000", "--repairs", "5000",
                     "--payment", "1500", "--tax", "300", "--insurance", "100")

    def test_years_zero(self):
        self.refuses("loan", "--principal", "200000", "--rate-pct", "6", "--years", "0")

    def test_non_numeric(self):
        self.refuses("loan", "--principal", "abc", "--rate-pct", "6", "--years", "30")

    def test_negative_repairs(self):
        self.refuses("fiveyear", "--price", "300000", "--closing", "8000", "--repairs", "-5000",
                     "--payment", "1500", "--tax", "300", "--insurance", "100")

    def test_nan_refused(self):
        self.refuses("closing", "--price", "NaN", "--row", "3000,3000")


if __name__ == "__main__":
    unittest.main()
