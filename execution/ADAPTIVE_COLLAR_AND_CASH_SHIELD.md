# Adaptive collar and cash shield

A signal can be directionally correct and still lose money to execution. Crossing a spread on entry and exit, then paying fees on both fills, consumes part of each small move. Repeated reversals compound those costs.

## Two opportunities to enter

The first qualifying bar proposes a passive pullback limit for one candle. A qualifying second consecutive signal permits a marketable limit within five basis points of the current proposed rate. For a buy, round the upper limit down to an active price tick. For a sell, round the lower limit up. A $100 buy proposal with a $0.02 tick caps at $100.04. A move beyond the limit can leave the order unfilled. Recheck the stop bracket, elapsed signal time and affordable size at the final quote.

## What the paper observation measures

| Paper sleeve | Starting capital | Cumulative closed P&L |
| --- | ---: | ---: |
| Control | $200 | −$30.51 |
| Adaptive collar with active-tick sizing | $200 | −$5.07 |

The difference is $25.44. Dividing by $30.51 gives an 83.4% smaller realized loss. These are forward paper-ledger balances with different start dates and trade sets. Open positions, peak equity and later troughs are outside this calculation. Measuring drawdown requires a time series of marked equity. Attributing the difference to the collar would require matched opportunities and execution costs on the same dates.

The long-only spot sleeve held cash while the daily BTC gate was closed. In the observed cash-only interval it retained 100% of its paper balance with $0.00 drawdown. It also missed any rally during that interval. The shield can incur losses once it takes exposure.

## Size a spot paper position

With quote-currency fees on both fills, let E be the entry price, S the planned sell-stop fill rounded down to a tradable tick, and f the fee per side. Buying one unit costs E × (1 + f); selling it at the stop returns S × (1 − f). The difference is the modeled unit loss. For equity V and free cash C:

    risk budget = 0.01 × V
    cash-limited entry notional = C / (1 + f)
    units = min(C / (E × (1 + f)), risk budget / unit loss)
    tradable units = floor(units / quantity step) × quantity step

With $200 equity and cash, entry $100, stop $98 and a 0.1% fee per side, one unit risks $2.198. A 0.001-unit lot gives 0.909 units, $90.9909 entry cost and $1.997982 modeled loss. The tool keeps exact rational arithmetic until display. Run from the repository root with Python 3.9 or later:

```sh
python3 tools/fee_exact_risk_sizer.py --cash 200 --equity 200 --entry 100 --stop 98 --lot 0.001
python3 -m unittest discover -s tools -p 'test_risk_sizer.py'
```

The tool models an unlevered long with a specified stop fill. Gaps, slippage, fees taken in another asset and exchange minimum order sizes require separate handling. Round quantities down and check the venue minimum before using an estimate in a paper simulation.

[See the cockpit](https://stackafterdark.pages.dev/radar/) · [Telegram channel](https://t.me/AfterdarkSignals)
