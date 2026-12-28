# Read the Market Radar

The cockpit freezes each observation with its UTC timestamps. The example below uses 28 December 2026 at 15:35 UTC. The daily candle, four-hour bands and half-hour liquidation window describe different intervals.

```mermaid
flowchart LR
    Daily[Completed BTC daily close and EMA50] --> Shield[Spot cash shield]
    Bars[Completed four-hour closes] --> Bands[Width and upper-band gaps]
    Derivatives[Observed liquidations and options skew] --> Context[Wave context]
    Calls[Source-attributed calls] --> Review[Consensus review]
    Shield --> Review
    Context --> Review
    Bands --> Preview[Two public rows]
    Bands --> Scanner[Eight-pair scanner]
```

## Read the five displays

1. **Regime and Tide/Wave.** The daily close of $49,282 was 10.80% below its $55,250 EMA50. The long-only spot gate requires a strict close above the average. Tide combines macro, stablecoin and BTC inputs. An incomplete reading leaves the score null. Wave observed $3.60M of liquidations over 30 minutes and +4.98 BTC seven-day, 25-delta options skew. Stream coverage is partial. Compass recorded 853 cycles and 777 matured observations; overlapping observations can belong to the same market episode.
2. **Compression.** On closed 4H bars, use a 20-close mean with bands two population standard deviations either side. Width equals (upper − lower) / mean. Compare it to the tenth percentile of the prior 1,080 widths (180 days). Width / threshold ≤ 1 marks compression when the threshold is positive. Missing history leaves the ratio unavailable. Proximity is a separate quantity, 100 × (upper / close − 1). BNB needed a 4.51% rise and BTC 5.05%. Neither was compressed. A breakout requires a later close beyond the prior upper band following compression and positive volume.
3. **Referee.** Group by coin and direction within the review window. Count at least two independent original channels. Keep the full @source for each original call in the review record and collapse reposts. Check the daily gate and options skew for context. Mixed or stale inputs hold a call for review. Skew alone establishes no directional threshold. This workflow issues no orders.
4. **Execution.** Check the spread, active tick and stop distance before estimating a tradable size. [Read the collar and sizing worked example](../execution/ADAPTIVE_COLLAR_AND_CASH_SHIELD.md).
5. **Access.** The free guide includes the calculator and two proximity rows. The proposed $25/month scanner covers eight spot pairs and alerts on confirmed compression. The $199 self-hosted kit is a Docker paper-mode cockpit. The proposed technical guarantees apply to data uptime and paper-mode boot time.

## Use the snapshot

Read `cycle_close_utc` for the market interval, `cycle_observed_utc` for collection time, and `daily_available_utc` for daily candle availability. Use `intel_decision_utc` for feature computation and `radar_generated_utc` for the report. A refreshed page can still contain an old sample. Consumers should hold new classifications when cycle data exceeds 45 minutes or intelligence exceeds 20 minutes, the daily observation exceeds 24 hours, or the radar report exceeds four hours. Hold future or inconsistent timestamps as well.

In this sample `tide_score` is null, `tide_quality` is PARTIAL and `regime_filter` is UNAVAILABLE. A reader can still inspect the daily shield and the two band distances. The public file contains rounded source observations and excludes private positions, raw messages and subscriber details.

[Open the visual Radar](https://stackafterdark.pages.dev/radar/) · [Read the JSON](https://stackafterdark.pages.dev/radar/preview.json) · [Telegram channel](https://t.me/AfterdarkSignals)

Educational & observational software/data only. Not financial advice. Not directed towards UK consumers.
