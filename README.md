# StallPoint

**Olist's sales team signed 665 shops early enough to follow for 90 days. 374 of them (56%) had no recorded sale in that time.** StallPoint finds those sellers while there is still time to help, gives each one an owner, and shows what the check-in policy costs.

![StallPoint overview: each dot is one signed seller, placed by the day of its first sale](docs/images/overview.png)

This is an independent analysis of public data. It is not affiliated with Olist.

## The problem
[Olist](https://olist.com) puts small Brazilian shops onto large marketplaces. A signature is not the finish line: a shop that never sells brings in nothing. The sales data ends at "won", so stalled sellers are easy to miss.

## Findings
1. **The stall comes after the sale.** 56% of tracked sellers had no recorded sale by day 90. Another 53 sold later.
2. **Timing is a trade-off.** Checking in at day 30 reaches 554 sellers, and 180 of them would have sold by day 90 anyway.
3. **Predicting who will stall did not hold up.** Lead type gave a 24-point gap in one test and 4 points in the next, so the process checks in with everyone.
4. **Two lead sources underperform.** Social and email brought 23% of leads and 10% of signed sellers.

## What changes
| | Before (assumed) | Proposed |
| --- | --- | --- |
| After signing | No view of who has sold | Weekly list of sellers with no sale, day 14 to day 90 |
| Owner | Unclear | The rep who signed them |
| Action | Ad hoc | Call, fix the listing or escalate within seven days |
| Proof | None | A randomized pilot before any rollout |

```mermaid
flowchart LR
  A[Load and check data] --> B[Flag sellers with no sale]
  B --> C[Send each rep a list]
  C --> D{Next step in 7 days}
  D -->|Call| E[Record result]
  D -->|Fix listing| E
  D -->|Escalate| E
  E --> F[Review the check-in day each quarter]
  F --> A
```

See the [decision memo](reports/decision_memo.md), [SOP](reports/sop_weekly_checkin.md) and [assumptions](reports/assumptions.md).

## Run it
```
pip install -r requirements.txt
pytest
python automation/weekly_run.py     # checks the data and writes one list per rep to output/
python automation/export_tools.py   # refreshes the Power BI and Salesforce files
python automation/build_site.py     # rebuilds the page
```
Open `docs/index.html` for the interactive version.

## What is in here
| Folder | Holds | Status |
| --- | --- | --- |
| `sql/` | Eight DuckDB queries, from loading to the targeting test | Working |
| `automation/` | Weekly run, exports, page build | Working |
| `tests/` | Seven checks on the data and headline numbers | Passing |
| `excel/` | Check-in, workload, pilot size and lead source model | Working |
| `docs/` | Interactive page | Working |
| `powerbi/` | Data model, measures, theme, build steps | Report to be built |
| `salesforce/` | Sample sellers and build steps | Org to be built |

## Limits
- "No sale" means none in the orders Olist released. If those orders are a sample, the true stall rate is lower.
- The data covers 2017 and 2018 and has no lost deals, pipeline stages or marketing costs.
- No sales gain is claimed. Whether a check-in helps is what the pilot would test.

## Data and credit
[Marketing Funnel](https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist) and [Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) by Olist, CC BY-NC-SA 4.0. Details in [data/README.md](data/README.md). Fonts: Sofia Sans, SIL Open Font License.
