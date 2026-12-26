# Power BI report

Three pages: **Stalled sellers**, **Weekly work list** and **Lead sources**.

**Status:** built as a Power BI project and checked by automated tests, but **not opened in Power BI Desktop yet**. That's the last step.

## Open it

You need Windows and [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop), which is free.

1. Download the repo and open `powerbi/StallPoint.pbip`.
2. If it asks how to connect, pick **Anonymous**. If it asks about privacy, pick **Public**. The data is already public.
3. Click **Refresh now**. The report is empty until you do.
4. Check the numbers below, with no filters picked.

| Number | Should be |
| --- | --- |
| No sale by day 90 | 56.2% |
| Sellers followed for 90 days | 665 |
| Stalled sellers | 374 |
| Stalled, but sold something later | 53 |
| Would sell anyway, day 30 column | 180 |
| Sellers to contact | 73 |
| 14 days or less until day 90 | 22 |
| Reps with sellers to contact | 15 |
| Hours needed | 24.3 |
| Leads | 5,998 |
| Signed | 781 |
| Leads that signed | 13.0% |

5. If something looks wrong, fix it in Power BI Desktop and save. It writes back to the same text files.
6. Save a screenshot of each page.

## How it's put together

- `Seller` has one row per signed seller, and `Lead` has one row per lead. They aren't linked, because lead source is in both.
- `Check-in option` is a short list of days. It isn't linked to anything, so one chart can compare every day at once.
- All the calculations are in [`Figures.tmdl`](StallPoint.SemanticModel/definition/tables/Figures.tmdl), each with a short description.
- The report reads its files from this repo on GitHub. To use a local copy, change `Load` under **Transform data**.
