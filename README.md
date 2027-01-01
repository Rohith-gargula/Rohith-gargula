# Rohith Goud Gargula

**Data Analyst · Business Intelligence · Riga, Latvia**  
[LinkedIn](https://www.linkedin.com/in/rohith-gargula/) · [Dashboard gallery](gallery/) · [Retail brief](https://github.com/Rohith-gargula/Retail-Retention-Analytics/blob/main/RepeatPurchase/Brief.pdf)

I spent 15 months checking sales and finance records and building reports at HRCS India. I now study Data Analytics and Artificial Intelligence at TSI in Riga. I’m looking for analyst roles in reporting, finance and operations.

## Selected projects

[**MinuteCheck · AI programme support**](MinuteCheck/) — Review meeting actions, trace decisions to source notes and check the risks the model missed.

<a href="https://github.com/Rohith-gargula/RevenueLeak"><img width="32%" src="gallery/RevenueLeak-cover.svg" alt="RevenueLeak"></a> <a href="https://github.com/Rohith-gargula/DataTrust"><img width="32%" src="gallery/DataTrust-cover.svg" alt="DataTrust"></a> <a href="https://github.com/Rohith-gargula/TradePulse"><img width="32%" src="gallery/TradePulse-cover.svg" alt="TradePulse"></a>

<a href="https://github.com/Rohith-gargula/Retail-Retention-Analytics"><img width="32%" src="gallery/retail-cover.svg" alt="Retail-Retention-Analytics"></a> <a href="https://github.com/Rohith-gargula/VendorLab-Supplier-Risk-Analytics"><img width="32%" src="gallery/vendor-cover.svg" alt="VendorLab-Supplier-Risk-Analytics"></a> <a href="https://github.com/Rohith-gargula/Euro-FX-Budget-Risk"><img width="32%" src="gallery/fx-cover.svg" alt="Euro-FX-Budget-Risk"></a>

<a href="https://github.com/Rohith-gargula/SmartRoute-Riga"><img width="32%" src="gallery/Smart-cover.svg" alt="SmartRoute-Riga"></a> <a href="https://github.com/Rohith-gargula/BalticTransport-NLP"><img width="32%" src="gallery/Transport-cover.svg" alt="BalticTransport-NLP"></a> <a href="https://github.com/Rohith-gargula/Baltic-power-price-compass"><img width="32%" src="gallery/Power-cover.svg" alt="Baltic-power-price-compass"></a>

<a href="https://github.com/Rohith-gargula/covid19-data-platform"><img width="32%" src="gallery/COVID-cover.svg" alt="covid19-data-platform"></a> <a href="https://github.com/Rohith-gargula/logistics-delivery-analysis"><img width="32%" src="gallery/Logistics-cover.svg" alt="logistics-delivery-analysis"></a> <a href="https://github.com/Rohith-gargula/sales-data-analysis"><img width="32%" src="gallery/Sales-cover.svg" alt="sales-data-analysis"></a>

<a href="https://github.com/Rohith-gargula/weather-etl-pipeline"><img width="32%" src="gallery/Weather-cover.svg" alt="weather-etl-pipeline"></a> <a href="https://github.com/Rohith-gargula/BalticTransport-NLP/tree/main/BalticTransport-ML"><img width="32%" src="gallery/Journey-cover.svg" alt="Journey duration"></a> 

Open a cover for the code and analysis, or [browse the dashboard screenshots](gallery/).

## How I check a data pipeline

```mermaid
flowchart LR
    A[Extract<br/>APIs, CSV, GTFS] --> B{Validate<br/>contracts, tests}
    B -->|pass| C[(Model<br/>SQL warehouse)]
    B -->|fail| Q[Quarantine<br/>and review]
    C --> D[Explain<br/>BI, ML, NLP]
```

## Three decisions you can test

| Business question | What I found | Explore |
|---|---|---|
| When should a retailer follow up? | A 30-day window missed 639 of the 991 buyers who returned within 90 days. | [Try the reminder calculator](https://rohith-gargula.github.io/Rohith-gargula/retail/) · [SQL and models](https://github.com/Rohith-gargula/Retail-Retention-Analytics) |
| Which supplier needs a closer look? | Two vendors represented 33.6% of assessed volume and 73.6% of delays. | [Compare suppliers](https://rohith-gargula.github.io/Rohith-gargula/) · [Power BI and Python](https://github.com/Rohith-gargula/VendorLab-Supplier-Risk-Analytics) |
| Would a 3% cash reserve cover a currency shock? | Under a simulated 10% euro decline, moving from 50% to 75% cover closed a €32,167 funding gap. | [Change the assumptions](https://rohith-gargula.github.io/Rohith-gargula/fx/) · [View the backtest](https://github.com/Rohith-gargula/Euro-FX-Budget-Risk) |

## More work in analytics and data engineering
| Project | Question it answers | Evidence | Stack |
|---|---|---|---|
| [**RevenueLeak**](https://github.com/Rohith-gargula/RevenueLeak) | Is a cash gap timing or a real exception? | 541,909 transaction lines; 84/84 *simulated* exceptions detected | Python, SQL, Power BI, DAX |
| [**DataTrust**](https://github.com/Rohith-gargula/DataTrust) ([live](https://rohith-gargula.github.io/DataTrust/)) | Can analysts trust this data before publishing? | 10/10 *injected* faults detected; 24 automated tests | Python, SQL, data contracts |
| [**TradePulse**](https://github.com/Rohith-gargula/TradePulse) ([live](https://rohith-gargula.github.io/TradePulse/)) | Where is import dependency concentrated? | 4,049 trade records; 60/60 reconciliation checks | Python, SQL, REST APIs |
| [**SmartRoute-Riga**](https://github.com/Rohith-gargula/SmartRoute-Riga) | How many QR validations will a route see next hour? | MAE 8.44 vs 21.97 persistence baseline | scikit-learn, Random Forest |

## Baltic data lab
- [**BalticTransport-NLP**](https://github.com/Rohith-gargula/BalticTransport-NLP) ([demo](https://huggingface.co/spaces/rohithgoudgargula/BalticTransport-NLP)): GTFS timetable analytics for Latvia, plus a Latvian, Russian and English NLP pipeline.
- [**Baltic Power Price Compass**](https://github.com/Rohith-gargula/Baltic-power-price-compass): wholesale electricity prices in Latvia, Lithuania and Estonia, with Riga weather.

<details>
<summary><b>More projects</b></summary>

- [**COVID-19 Data Platform**](https://github.com/Rohith-gargula/covid19-data-platform): Snowflake, MongoDB, FastAPI and Dash. Capstone for the Accenture Modern Data Engineering Bootcamp (2026).
- [**Logistics Delivery Analysis**](https://github.com/Rohith-gargula/logistics-delivery-analysis): 96,470 delivered orders, 91.9% on time.
- [**Sales Data Analysis**](https://github.com/Rohith-gargula/sales-data-analysis): RFM segmentation on synthetic retail data.
- [**Weather ETL Pipeline**](https://github.com/Rohith-gargula/weather-etl-pipeline): raw snapshots, cleaning and SQL window functions.

</details>

## Toolbox
| Layer | Tools used in the projects above |
|---|---|
| Languages | Python, SQL |
| Storage | SQLite, PostgreSQL, Snowflake, MongoDB |
| Pipelines and quality | pandas, REST APIs, data contracts, automated tests, GitHub Actions |
| Analytics and ML | Power BI, DAX, Excel, scikit-learn, statsmodels |
| Apps | FastAPI, Dash, Plotly, Gradio |

## Recently updated
<!--RECENT:START-->
- [BalticTransport-NLP](https://github.com/Rohith-gargula/BalticTransport-NLP) - 2026-12-31
- [weather-etl-pipeline](https://github.com/Rohith-gargula/weather-etl-pipeline) - 2026-12-31
- [sales-data-analysis](https://github.com/Rohith-gargula/sales-data-analysis) - 2026-12-31
- [logistics-delivery-analysis](https://github.com/Rohith-gargula/logistics-delivery-analysis) - 2026-12-31
- [covid19-data-platform](https://github.com/Rohith-gargula/covid19-data-platform) - 2026-12-31
<!--RECENT:END-->