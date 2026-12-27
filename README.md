# StallPoint

Finds newly signed sellers who haven't made a sale yet, and gives each sales rep a weekly list of who to contact.

Built on real public data from Olist, a Brazilian e-commerce company. **56% of the sellers I could track had no sale in their first 90 days.**

![Moving the check-in day, setting next steps on the contact list, and comparing lead sources](docs/images/demo.gif)

To try the demo, download the repo and open `docs/index.html`.

## How it works

1. SQL (DuckDB) joins 8,000 leads, 842 signed sellers and their orders.
2. Data checks run first. Duplicate sellers or a sale before signing will stop the run.
3. It pulls sellers who signed 14 to 90 days ago and have no sale.
4. Each rep gets a CSV, with the sellers closest to day 90 on top.

GitHub Actions runs it every Monday. The data is from 2017 and 2018, so the lists don't change. The schedule just shows how it would work with live data.

## Run it

Needs Python 3.10+.

```bash
git clone https://github.com/ah437/StallPoint.git
cd StallPoint
pip install -r requirements.txt
python automation/weekly_run.py
```

```
374 of 665 tracked sellers (56.2%) had no sale within 90 days
73 sellers to contact, split across 15 rep files in 0.14s
```

Lists go to `output/`. Add `--pilot` to hold back a comparison group, or run `pytest` to check the numbers.

## What I found

- **Stalled sellers mostly stay stalled.** Of the 374, only 53 sold something later.
- **There's no perfect check-in day.** On day 30 you'd contact 554 sellers, but 180 of them would have sold by day 90 anyway.
- **Social and email leads rarely sign.** They're 23% of leads but 10% of signed sellers.
- **I couldn't predict who stalls.** Lead type showed a 24-point gap in the first test and 4 in the second, so I dropped it.
- **Check-ins have a cost.** Under my assumptions, they need to get about 9 more sellers per 100 active to break even. Math is in the [business case](reports/business_case.md).

## Limits

- "No sale" means no sale in Olist's public orders. If those are incomplete, the real number is below 56%.
- I don't know if contacting a seller actually helps. That needs a pilot, which is planned in the [decision memo](reports/decision_memo.md).
- There's no marketing cost data, so I can't say which lead source is the best value.

## Layout

```
sql/          queries behind every number
automation/   weekly script and exports
docs/         interactive demo
excel/        workload, break-even and pilot model
powerbi/      three-page report (tested, not opened in Power BI Desktop yet)
salesforce/   data and setup steps, not set up yet
reports/      memo, business case, process map, rollout plan, assumptions
tests/        checks on the main numbers
```

## Credits

Data is Olist's [Marketing Funnel](https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist) and [Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) datasets, CC BY-NC-SA 4.0 ([details](data/README.md)). Independent student project, not connected to Olist. I used Claude to help write the code and docs.
