# Rollout plan: pilot first

**Status:** a plan. It hasn't been run, and Olist isn't involved.

## Phases

| Phase | Length | What happens | Move on when |
| --- | --- | --- | --- |
| 1. Check the basics | 2 weeks | Confirm the current process, commission, staff cost and who owns a new seller | The Head of Sales agrees the inputs |
| 2. Trial run | 2 weeks | Two reps use the lists. Time every check-in | Lists are right and the average time is known |
| 3. Pilot | About 6 months to enrol 736 sellers, then 90 days | Half get a check-in, half don't | The last seller reaches day 90 |
| 4. Decide | 2 weeks | Compare the groups using the rule below | A decision is written down |

**The 6 months could be wrong.** It uses 147 signings a month, the February to May average. June to August averaged 42, which would mean about 21 months. The lead file stops in May 2018, so that drop may be missing data. Check the real pace in phase 1, before promising a date.

## Running the pilot

```bash
python automation/weekly_run.py --pilot
```

- Sellers with no sale by day 30 are split in two by a hash of their ID, so nobody picks who gets help.
- Reps only get the check-in group. The other half goes in a separate file for sales ops.
- The first run also finds older sellers. Leave them out of the results, and only count sellers from the week they reach day 30.
- Compare everyone in each group, including sellers a rep never reached. Dropping them would flatter the result.

## The decision rule, set in advance

| Result at day 90 | Decision |
| --- | --- |
| Lift is statistically clear and above break-even | Roll out to all reps |
| Lift is statistically clear but below break-even | Shorten the check-in and work out the cost again |
| No clear lift | Stop, and write up why |

Break-even is 8.7 points with today's assumptions. The pilot can reliably detect 10 points, so a real gain just above break-even could be missed.

## Who does what

| | Sales ops | Rep | Head of Sales |
| --- | --- | --- | --- |
| Run the list and check the data | **Does it** | | |
| Contact sellers and record a next step | Follows up | **Does it** | |
| Protect the comparison group | **Does it** | Kept informed | Backs it up |
| Make the final decision | Prepares it | Consulted | **Decides** |

## What to track

| Measure | Starting point | Target |
| --- | --- | --- |
| No sale by day 90, all sellers | 56.2% | Falls |
| Flagged sellers who sell by day 90 | 32.5% | 42.5% in the check-in group |
| Next step recorded within 7 days | Not measured | 90% |
| Minutes per check-in | 20, assumed | Measured in phase 2 |

## Risks

| Risk | What to do |
| --- | --- |
| Reps skip it because it doesn't pay commission | Agree on credit before phase 2 |
| A rep contacts the comparison group | Never send them that list. Log any contact that happens |
| Sellers find the contact annoying | One check-in each, and stop if they ask |
| The order data is only a sample | Run on full order data before the pilot |
