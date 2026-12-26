# StallPoint

StallPoint looks at what happens after a sales team wins a customer. Using real data from Olist, a Brazilian e-commerce company, I found that **56% of newly signed shops had no recorded sale in their first 90 days**. The project spots those shops early and gives a sales rep a list of who to contact each week.

![StallPoint in ten seconds. Track: leads flow through the sales pipeline. Detect: 56% of tracked shops get stuck before a first sale. Analyze: a chart shows how many still have no sale by day 90. Act: stalled shops become a contact list with a next step for each](docs/images/overview.gif)

## The problem

Olist helps small shops sell on big online marketplaces. Its sales team finds a shop, signs it up, and moves on to the next one.

But signing up isn't the same as selling. If a shop never gets its first order, all the work that went into signing it was for nothing. The sales data stops at "won", so nobody looking at it would notice.

## Why I built it

I'm a Business Technology Management student at Toronto Metropolitan University, and I'm interested in sales operations. A lot of sales dashboards I came across stop at the closed deal, and many use made-up companies. I wanted to use real data and ask what happens next.

I also didn't want to end with just a chart. I wanted something a team could use on a Monday morning.

## See it in action

![Demo: moving the check-in day, setting next steps on the contact list, and comparing lead sources](docs/images/demo.gif)

- **Pick a check-in day.** Drag the slider to see how many shops you'd have to contact, and how many would have been fine without you.
- **Work the list.** Each shop gets a next step: call, fix the listing, or escalate.
- **Compare lead sources.** See what you'd lose if the team stopped chasing leads from social media or email.

To try it yourself, download the repo and open `docs/index.html` in your browser.

## How it works

1. **Combine the data.** SQL joins 8,000 leads, 842 signed shops and their orders.
2. **Check it.** If something important is broken, like duplicate sellers, the run stops.
3. **Find the stalled shops.** It looks for shops that signed 14 to 90 days ago and still have no sale.
4. **Make the lists.** Each rep gets a file with their own shops, starting with the ones closest to day 90.

GitHub runs the tests and the script every Monday. The data is from 2017 and 2018, so the lists don't change. The schedule is there to show how it would run with live data.

## What I found

- **Most stalled shops stay stalled.** Of 665 shops I could follow for 90 days, 374 had no sale in that time. Only 53 of those sold something later.
- **There's no perfect day to check in.** On day 30 you'd contact 554 shops, but 180 of them would have made a sale by day 90 anyway. If you wait longer, you make fewer calls but have less time to help.
- **Social media and email leads rarely sign.** They made up 23% of leads but only 10% of signed shops.
- **Checking in isn't free money.** With my cost and commission assumptions, it has to turn about 9 more sellers in every 100 active just to break even. That's why I recommend a pilot. [The business case](reports/business_case.md) shows the math.
- **I couldn't predict who would stall.** Lead type looked like a great clue in my first test, with a 24-point gap. In the second test the gap was only 4 points, so I dropped the idea. The list includes everyone instead.

## Run it

You need Python 3.10 or newer.

```bash
pip install -r requirements.txt
python automation/weekly_run.py   # creates the lists in output/
python automation/weekly_run.py --pilot   # holds back a comparison group
pytest                            # checks the main numbers
```

## What's in the repo

| Folder | What it's for |
| --- | --- |
| `sql/` | The queries behind every number |
| `automation/` | The weekly script and file exports |
| `excel/` | A model for call workload, break-even and planning a pilot |
| `docs/` | The interactive page |
| `reports/` | A short [decision memo](reports/decision_memo.md), [process map](reports/process_map.md), [business case](reports/business_case.md), [rollout plan](reports/rollout_plan.md), the [weekly process](reports/sop_weekly_checkin.md) and my [assumptions](reports/assumptions.md) |
| `tests/` | Checks that the numbers are still right |
| `powerbi/` | A three-page report and [how to open it](powerbi/BUILD.md) |
| `salesforce/` | Data and setup steps for the next piece |

## What it can't tell you

- "No sale" means no sale in the orders Olist made public. If those are only part of its orders, the real number is lower than 56%.
- I don't know if calling a shop would help. The memo explains how I'd test that with a pilot.
- The data doesn't include marketing costs, so I can't say which lead source is the best value.

## What's next

- [ ] Open the [Power BI report](powerbi/BUILD.md) in Power BI Desktop and add screenshots. It's built and tested, but hasn't been opened yet
- [ ] Set up the seller list in Salesforce
- [ ] Get feedback from someone who works in sales operations

## Credits

I used Claude, an AI assistant, to help write the code and documents.

The data comes from Olist's public [Marketing Funnel](https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist) and [Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) datasets, shared under CC BY-NC-SA 4.0. This is my own independent project and isn't connected to Olist. More details are in [data/README.md](data/README.md).
