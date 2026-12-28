"""Size a spot paper purchase with quote-currency fees and no borrowing."""

import argparse
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction


@dataclass(frozen=True)
class PaperSize:
    quantity: Fraction
    entry_cost: Fraction
    stop_loss: Fraction
    risk_budget: Fraction
    aligned_stop: Fraction


def size_spot(cash, equity, entry, stop, *, fee="0.001", risk="0.01",
              tick="0.01", lot="0.000001"):
    """Use decimal strings. Entry must be on tick. Round the sell stop down.

    Return exact rational amounts. Both fills pay the same fee in quote
    currency. A gap through the modeled stop can increase actual loss.
    """
    cash, equity, entry, stop, fee, risk, tick, lot = (
        Fraction(str(value)) for value in
        (cash, equity, entry, stop, fee, risk, tick, lot)
    )
    if cash < 0 or equity < 0 or min(entry, stop, tick, lot) <= 0:
        raise ValueError("Balances must be nonnegative and prices and steps positive")
    if not (0 <= fee < 1 and 0 < risk <= 1):
        raise ValueError("Use a fee in [0, 1) and a risk fraction in (0, 1]")
    if entry % tick or stop >= entry:
        raise ValueError("Use an on-tick entry and a lower stop")
    aligned_stop = (stop // tick) * tick
    if aligned_stop == 0:
        raise ValueError("Stop rounds to zero")
    cost_per_unit = entry * (1 + fee)
    loss_per_unit = cost_per_unit - aligned_stop * (1 - fee)
    budget = equity * risk
    max_units = min(cash / cost_per_unit, budget / loss_per_unit)
    quantity = (max_units // lot) * lot
    return PaperSize(quantity, quantity * cost_per_unit, quantity * loss_per_unit,
                     budget, aligned_stop)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cash", "equity", "entry", "stop"):
        parser.add_argument("--" + name, required=True)
    for name, default in (("fee", "0.001"), ("risk", "0.01"),
                          ("tick", "0.01"), ("lot", "0.000001")):
        parser.add_argument("--" + name, default=default)
    args = parser.parse_args()
    try:
        result = size_spot(**vars(args))
    except (ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    for name, value in vars(result).items():
        print(f"{name}: {Decimal(value.numerator) / Decimal(value.denominator):f}")


if __name__ == "__main__":
    main()
