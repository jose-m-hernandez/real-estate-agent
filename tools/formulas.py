"""Tested formulas the financing commands call, so figures come from code, not model arithmetic.

Arithmetic rule: money is decimal.Decimal with getcontext().prec = 50. Every
rounding is half-up to cents (ROUND_HALF_UP). The loan schedule rounds each
month's interest to cents; the monthly payment is rounded to cents; the final
payment of the term pays the remaining balance exactly.

Subcommands:
  closing   sum closing-cost rows (low, high) and compare 2.5% of price
  fiveyear  five-year cash out the door over 60 months
  loan      payment, 5- and 10-year tested columns, then assumptions kept apart

Usage: python3 tools/formulas.py <subcommand> ...
"""

import argparse
import sys
from decimal import ROUND_HALF_UP, Decimal, getcontext

getcontext().prec = 50

CENT = Decimal("0.01")
ZERO = Decimal(0)
ROUNDING_NOTE = "Rounding: Decimal, half-up to cents."
BENCHMARK_RATE = Decimal("0.025")
RESERVE_RATE = Decimal("0.01")
HORIZON_YEARS = (5, 10)


def cents(value):
    return Decimal(value).quantize(CENT, rounding=ROUND_HALF_UP)


def fmt(value):
    return "{:,.2f}".format(cents(value))


def pct(value):
    return "{:f}".format(Decimal(value).normalize()) if Decimal(value) != 0 else "0"


# ---------- F1: closing check ----------

def closing_check(price, rows):
    """Return (low_total, high_total, benchmark, status).

    status is 'below', 'above' or 'inside'. Equal to an end is inside.
    """
    low_total = sum((cents(low) for low, _ in rows), ZERO)
    high_total = sum((cents(high) for _, high in rows), ZERO)
    benchmark = cents(Decimal(price) * BENCHMARK_RATE)
    if benchmark < low_total:
        status = "below"
    elif benchmark > high_total:
        status = "above"
    else:
        status = "inside"
    return low_total, high_total, benchmark, status


# ---------- F2: five-year total ----------

def five_year_total(price, closing, repairs, payment, tax, insurance, hoa=ZERO):
    """Return a dict of every term and the total (cash out the door, 60 months)."""
    monthly = Decimal(payment) + Decimal(tax) + Decimal(insurance) + Decimal(hoa)
    monthly_x60 = monthly * 60
    reserve = cents(Decimal(price) * RESERVE_RATE / 12)
    reserve_x60 = reserve * 60
    total = Decimal(closing) + Decimal(repairs) + monthly_x60 + reserve_x60
    return {
        "closing": Decimal(closing),
        "repairs": Decimal(repairs),
        "monthly": monthly,
        "monthly_x60": monthly_x60,
        "reserve": reserve,
        "reserve_x60": reserve_x60,
        "total": total,
    }


# ---------- F3: loan columns ----------

def monthly_payment(principal, rate_pct, years):
    principal = Decimal(principal)
    n = int(years) * 12
    if Decimal(rate_pct) == 0:
        return cents(principal / n)
    r = Decimal(rate_pct) / 100 / 12
    return cents(principal * r / (1 - (1 + r) ** -n))


def loan_columns(principal, rate_pct, years):
    """Return (payment, {horizon_years: column dict}). Tested figures only.

    Reads no investment or appreciation rate.
    """
    principal = Decimal(principal)
    n = int(years) * 12
    payment = monthly_payment(principal, rate_pct, years)
    r = Decimal(rate_pct) / 100 / 12
    wanted = {}
    for horizon in HORIZON_YEARS:
        wanted.setdefault(min(horizon * 12, n), []).append(horizon)
    balance = principal
    paid = ZERO
    principal_paid = ZERO
    interest_paid = ZERO
    columns = {}
    for month in range(1, max(wanted) + 1):
        interest = cents(balance * r)
        if month == n:
            this_principal = balance
            this_payment = balance + interest
        else:
            this_principal = payment - interest
            this_payment = payment
        balance -= this_principal
        paid += this_payment
        principal_paid += this_principal
        interest_paid += interest
        if month in wanted:
            assert paid == principal_paid + interest_paid
            for horizon in wanted[month]:
                columns[horizon] = {
                    "horizon_years": horizon,
                    "months": month,
                    "capped": month != horizon * 12,
                    "paid": paid,
                    "principal_paid": principal_paid,
                    "interest_paid": interest_paid,
                    "balance": balance,
                }
    return payment, columns


def investment_gain(retained, invest_rate_pct, months):
    r = Decimal(invest_rate_pct) / 100 / 12
    return cents(Decimal(retained) * ((1 + r) ** months - 1))


def home_value(value, appreciation_pct, years):
    return cents(Decimal(value) * (1 + Decimal(appreciation_pct) / 100) ** years)


# ---------- input parsing ----------

def _number(text):
    try:
        value = Decimal(text)
    except Exception:
        raise argparse.ArgumentTypeError("not a number: %r" % text)
    if not value.is_finite():
        raise argparse.ArgumentTypeError("not a finite number: %r" % text)
    return value


def nonneg(text):
    value = _number(text)
    if value < 0:
        raise argparse.ArgumentTypeError("must not be negative: %r" % text)
    return value


def positive(text):
    value = nonneg(text)
    if value == 0:
        raise argparse.ArgumentTypeError("must be above zero: %r" % text)
    return value


def whole_years(text):
    value = positive(text)
    if value != value.to_integral_value():
        raise argparse.ArgumentTypeError("years must be a whole number: %r" % text)
    return int(value)


def row_pair(text):
    parts = text.split(",")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError("row must be LOW,HIGH: %r" % text)
    low, high = nonneg(parts[0]), nonneg(parts[1])
    if low > high:
        raise argparse.ArgumentTypeError("row low is above high: %r" % text)
    return (low, high)


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        sys.stderr.write("%s: error: %s\n" % (self.prog, message))
        sys.exit(2)


def build_parser():
    parser = _Parser(prog="formulas.py", description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="cmd")
    sub.required = True

    c = sub.add_parser("closing")
    c.add_argument("--price", type=positive, required=True)
    c.add_argument("--row", type=row_pair, action="append", required=True)

    f = sub.add_parser("fiveyear")
    f.add_argument("--price", type=positive, required=True)
    f.add_argument("--closing", type=nonneg, required=True)
    f.add_argument("--repairs", type=nonneg, required=True)
    f.add_argument("--payment", type=nonneg, required=True)
    f.add_argument("--tax", type=nonneg, required=True)
    f.add_argument("--insurance", type=nonneg, required=True)
    f.add_argument("--hoa", type=nonneg, default=ZERO)

    lo = sub.add_parser("loan")
    lo.add_argument("--principal", type=positive, required=True)
    lo.add_argument("--rate-pct", type=nonneg, required=True)
    lo.add_argument("--years", type=whole_years, required=True)
    lo.add_argument("--cash-available", type=nonneg)
    lo.add_argument("--cash-to-close", type=nonneg)
    lo.add_argument("--invest-rate-pct", type=nonneg)
    lo.add_argument("--home-value", type=nonneg)
    lo.add_argument("--appreciation-pct", type=nonneg)
    return parser


# ---------- subcommands ----------

def run_closing(args):
    rows = args.row
    low_total, high_total, benchmark, status = closing_check(args.price, rows)
    out = [ROUNDING_NOTE, "Closing rows (low, high):"]
    for i, (low, high) in enumerate(rows, 1):
        out.append("  row %d: %s, %s" % (i, fmt(low), fmt(high)))
    out.append("Low total: %s" % fmt(low_total))
    out.append("High total: %s" % fmt(high_total))
    out.append("2.5%% of price = %s" % fmt(benchmark))
    if status == "below":
        out.append("FLAG: 2.5% of price is below the low total")
    elif status == "above":
        out.append("FLAG: 2.5% of price is above the high total")
    else:
        out.append("OK: 2.5% of price is inside the rows' range")
    return out


def run_fiveyear(args):
    t = five_year_total(args.price, args.closing, args.repairs, args.payment,
                        args.tax, args.insurance, args.hoa)
    return [
        ROUNDING_NOTE,
        "Cash out the door over 60 months; no appreciation, principal credit or investment return.",
        "Closing: %s" % fmt(t["closing"]),
        "Immediate repairs: %s" % fmt(t["repairs"]),
        "Monthly (payment + tax + insurance + HOA): %s + %s + %s + %s = %s" % (
            fmt(args.payment), fmt(args.tax), fmt(args.insurance), fmt(args.hoa),
            fmt(t["monthly"])),
        "60 x monthly: 60 x %s = %s" % (fmt(t["monthly"]), fmt(t["monthly_x60"])),
        "Monthly reserve (price x 1%% / 12): %s" % fmt(t["reserve"]),
        "60 x reserve: 60 x %s = %s" % (fmt(t["reserve"]), fmt(t["reserve_x60"])),
        "TOTAL = %s + %s + %s + %s = %s" % (
            fmt(t["closing"]), fmt(t["repairs"]), fmt(t["monthly_x60"]),
            fmt(t["reserve_x60"]), fmt(t["total"])),
    ]


def run_loan(args):
    payment, columns = loan_columns(args.principal, args.rate_pct, args.years)
    out = [ROUNDING_NOTE + " Monthly interest rounded to cents; final payment clears the balance.",
           "Loan: %s at %s%% a year over %d years" % (
               fmt(args.principal), pct(args.rate_pct), args.years),
           "Monthly payment: %s" % fmt(payment),
           "", "Tested (cash paid and balances only)"]
    retained = None
    if args.cash_available is not None and args.cash_to_close is not None:
        retained = args.cash_available - args.cash_to_close
    for horizon in HORIZON_YEARS:
        col = columns.get(horizon)
        if col is None:
            continue
        label = "%d years" % horizon
        if col["capped"]:
            label += " (term is shorter: capped at %d payments)" % col["months"]
        out.append("After %s:" % label)
        out.append("  Payments made: %d" % col["months"])
        out.append("  Total paid: %s" % fmt(col["paid"]))
        out.append("  Principal paid: %s" % fmt(col["principal_paid"]))
        out.append("  Interest paid: %s" % fmt(col["interest_paid"]))
        out.append("  Balance: %s" % fmt(col["balance"]))
        if retained is not None:
            out.append("  Cash retained (available - to close): %s" % fmt(retained))
    out.append("")
    out.append("Assumptions, not tested")
    shown = False
    if args.invest_rate_pct is not None and retained is not None:
        for horizon in HORIZON_YEARS:
            col = columns.get(horizon)
            if col is None:
                continue
            out.append("  After %d years: Investment gain on retained cash at %s%% a year, compounded monthly (retained x ((1 + rate/100/12)^months - 1)): %s" % (
                horizon, pct(args.invest_rate_pct),
                fmt(investment_gain(retained, args.invest_rate_pct, col["months"]))))
            shown = True
    if args.home_value is not None and args.appreciation_pct is not None:
        for horizon in HORIZON_YEARS:
            out.append("  After %d years: Home value at %s%% a year appreciation, compounded annually (value x (1 + pct/100)^years): %s" % (
                horizon, pct(args.appreciation_pct),
                fmt(home_value(args.home_value, args.appreciation_pct, horizon))))
            shown = True
    if not shown:
        out.append("  (none requested)")
    return out


def main(argv):
    args = build_parser().parse_args(argv)
    runner = {"closing": run_closing, "fiveyear": run_fiveyear, "loan": run_loan}[args.cmd]
    lines = runner(args)
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
