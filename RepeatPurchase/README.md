# How long should a retailer wait to measure repeat purchases?

[Compare the three windows](https://rohith-gargula.github.io/Rohith-gargula/retail/) · [SQL](cohorts.sql) · [Aggregate data](cohorts.csv)

Across 2,432 buyers, 352 returned within 30 days (14.5%), 721 within 60 (29.6%) and 991 within 90 (40.7%). A 30-day scorecard misses 639 of the 991 observed repeat buyers. Use the short window as an early indicator and report the 90-day outcome alongside it.

**Decision.** Randomise a day-31 reminder among contactable, consenting buyers who have yet to return. Compare the 90-day repeat rate by assigned group and track net margin and opt-outs. The data cannot establish whether a reminder would work.

**Design.** Python reads 541,909 lines. SQLite deduplicates positive-price, positive-quantity purchases by identified buyer and date, excluding cancellation invoices. ROW_NUMBER identifies the first two distinct shopping dates. December 2010 provides initial history. January through August 2011 are the complete entry months with 90 days of observation before the December 9 cutoff. The pooled rate weights buyers equally. Buyers may predate the file, and subsequent credits are not matched. A UK retailer with wholesale customers may have different purchasing cycles from a consumer store.

**Reproduce.** Install openpyxl with `python -m pip install -r RepeatPurchase/requirements.txt` and run `python RepeatPurchase/build.py` from the repository root. Supply the original UCI ZIP path as an optional argument for offline use. The script regenerates the CSV and docs/retail/index.html. Only aggregates are published.

Source adapted from Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## From purchase timing to a campaign decision

[Executive brief](Brief.pdf) · [Power BI](PowerBI/) · [Models](models.csv) · [Customer groups](segments.csv) · [Experiment](experiment.csv) · [Value scenarios](value.csv)

Run with Python 3.11. Open PowerBI/Retention.pbip in Power BI Desktop and refresh to load the embedded aggregates. The cohort page counts repeat shopping days by buyer. The second page compares the subsequent 90 days of spend per buyer with forecasts by group.

**Out-of-time comparison.** The May 31, 2011 sample has 2,247 active buyers. The August 31 sample has 2,298, of whom 793 made no purchase in the next 90 days. Each snapshot uses the previous 120 days including cutoff. Buyers may recur across snapshots. Identifiers are excluded from predictors. Inactivity is a churn proxy. We compare a training prior, recency alone, logistic regression and a random forest using log-transformed features. Forest ROC AUC 0.7114 narrowly exceeded logistic 0.7093. Logistic average precision 0.5133 narrowly exceeded forest 0.5130. One seasonal split cannot establish superiority.

**Value assumptions.** Recent means at most 30 days since purchase, repeat means at least two shopping dates and high means at least the training median £432.10. Prior group means predicted gross spend with £949 mean absolute error against £1,019 for the global training mean. All positive lines count toward spend, including possible duplicates and fees. The four-quarter customer value proxy applies assumed 30% contribution margin, 2% quarterly discount and 50%, 70% or 90% continuation to that first quarter estimate. It excludes acquisition costs and cannot establish actual lifetime profit.

**Experiment protocol.** Among 2,080 buyers without a repeat by day 30, 639 returned by day 90. Recheck that baseline in a current population. Randomise consenting day-31 customers equally between a reminder and holdout. Use intention-to-treat difference in day-90 repeat proportions with a 95% confidence interval. Monitor net margin and opt-outs. A fixed two-sided normal approximation at 5% significance and 80% power requires 1,392 per arm to detect five percentage points. Plan for attrition. No campaign was run. The calculator assumes £15 contribution per incremental buyer and £0.50 per contacted buyer.
