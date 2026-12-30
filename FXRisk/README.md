# FX budget risk for euro-area importers
Archived single-currency analysis. [Current project and reproducible dashboard](https://github.com/Rohith-gargula/Euro-FX-Budget-Risk).
[Run the interactive scenario](https://rohith-gargula.github.io/Rohith-gargula/fx/) · [SQL](risk.sql) · [Python](build.py) · [Month-end rates](monthly.csv)

**Which invoices deserve a liquidity review?** For a €100,000 booking with €3,000 held in reserve, USD exceeded the reserve twice as often as CHF. Yet CHF produced a much larger single shortfall. Track both the frequency of funding gaps and the amount needed in a stress month.

|Invoice currency|Months above 3% out of 132|95th percentile cost increase|Largest gap after reserve|
|---|---:|---:|---:|
|USD|8|3.14%|€4,395|
|GBP|4|2.54%|€2,630|
|PLN|2|2.21%|€1,229|
|SEK|6|2.91%|€727|
|CHF|4|2.22%|€11,864|
|INR|7|3.07%|€6,421|

**Try it.** Increase the buffer to 5% for CHF. Even with €105,000 available, the January 2015 payment would have required another €9,864. Check the timing and concentration of actual CHF obligations before proposing a reserve policy.

## Reproduce the analysis
Run `python FXRisk/build.py` from the repository root with Python 3.11+ and open `FXRisk/historical.html`. Use `python FXRisk/build.py --refresh` to rebuild the fixed-period snapshot from the [European Central Bank reference rates](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip). Source ECB, transformed from daily to last published observation per month. No packages required.

December 2014 supplies the first booking rate. Each simulated invoice fixes foreign units equal to €100,000 at booking. SQLite LAG pairs consecutive month-ends. Divide booking rate by settlement rate and subtract one to measure the change in euro cost. Each currency must have every settlement month from January 2015 to December 2025. The nearest-rank 95th percentile uses the 126th ordered observation.

These are independent scenarios in the sense of separate invoices, with shared market conditions across currencies. The results describe historical reference rates. They exclude actual trades, spreads, fees, hedges and intramonth moves. A reserve covers a gap without reducing the cost.
