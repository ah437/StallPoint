# SOP: weekly seller check-in

**Purpose:** every new seller with no sale gets a next step within seven days.
**Owner:** sales operations. **Status:** proposed, not used at Olist.

| Step | Who | When | Action |
| --- | --- | --- | --- |
| 1 | Sales ops | Monday 9:00 | Run `python automation/weekly_run.py`. If a critical check fails, fix the data first. |
| 2 | Sales ops | Monday 10:00 | Send each rep their list. Sellers closest to day 90 are at the top. |
| 3 | Rep | By Friday | Choose one next step per seller and record the date. |
| 4 | Sales ops | Next Monday | Escalate sellers with no next step after seven days. |
| 5 | Sales ops | Monthly | Report how many sellers had no sale by day 90. Only the pilot's random groups can show whether contact helped. |

## Next steps
- **Call:** the seller has not listed products or has gone quiet.
- **Fix listing:** products are live but photos, price or stock are holding them back.
- **Escalate:** the block is technical, such as an integration or account problem.

## During the pilot
Run `python automation/weekly_run.py --pilot` in step 1. It lists sellers from day 30, not day 14, and keeps the comparison group in a separate file. Don't send that file to reps.

Do not contact sellers in the comparison group early. It would hide whether the check-in works.
