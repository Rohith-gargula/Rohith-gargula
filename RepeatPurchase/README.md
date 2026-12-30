# How long should a retailer wait to measure repeat purchases?

[Compare the three windows](https://rohith-gargula.github.io/Rohith-gargula/retail/) · [SQL](cohorts.sql) · [Aggregate data](cohorts.csv)

Across 2,432 buyers, 352 returned within 30 days (14.5%), 721 within 60 (29.6%) and 991 within 90 (40.7%). A 30-day scorecard misses 639 of the 991 observed repeat buyers. Use the short window as an early indicator and report the 90-day outcome alongside it.

**Decision.** Randomise a day-31 reminder among contactable, consenting buyers who have yet to return. Compare the 90-day repeat rate by assigned group and track net margin and opt-outs. The data cannot establish whether a reminder would work.

**Design.** Python reads 541,909 lines. SQLite deduplicates positive-price, positive-quantity purchases by identified buyer and date, excluding cancellation invoices. ROW_NUMBER identifies the first two distinct shopping dates. December 2010 provides initial history. January through August 2011 are the complete entry months with 90 days of observation before the December 9 cutoff. The pooled rate weights buyers equally. Buyers may predate the file, and subsequent credits are not matched. A UK retailer with wholesale customers may have different purchasing cycles from a consumer store.

**Reproduce.** Install openpyxl with `python -m pip install openpyxl` and run `python RepeatPurchase/build.py` from the repository root. Supply the original UCI ZIP path as an optional argument for offline use. The script regenerates the CSV and docs/retail/index.html. Only aggregates are published.

Source adapted from Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
