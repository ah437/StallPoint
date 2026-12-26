# Process map: from signed to first sale

The data shows when a seller signed and when they first sold. It doesn't show what Olist's team did in between, so **the current process below is an assumption**. The first job in a real project would be to check it with the people who do the work.

## Today (assumed)

```mermaid
flowchart LR
  A[Rep signs seller] --> B[Deal marked won]
  B --> C[Rep moves to next lead]
  B --> D{Seller lists and sells?}
  D -->|"Yes: 291 of 665"| E[Active by day 90]
  D -->|"No: 374 of 665"| F[Nobody is told]
```

## Proposed

```mermaid
flowchart LR
  A[Rep signs seller] --> B[Weekly data check]
  B --> C{Sale by day 30?}
  C -->|Yes| D[No action]
  C -->|No| E[Seller goes on rep's list]
  E --> F{What is blocking them?}
  F -->|Gone quiet| G[Call]
  F -->|Weak listing| H[Fix listing]
  F -->|Technical| I[Escalate]
  G --> J[Next step and date recorded]
  H --> J
  I --> J
  J --> K{Recorded within 7 days?}
  K -->|No| L[Sales ops follows up]
  K -->|Yes| M[Result reviewed at day 90]
```

## What changes

| Gap today | Change | Owner | How you'd know it works |
| --- | --- | --- | --- |
| "Won" is treated as the finish line | First sale becomes the finish line | Head of Sales | Share with no sale by day 90 is reported monthly |
| Nobody sees a stalled seller | A list every Monday | Sales ops | Every rep with a flagged seller gets a list |
| No agreed next step | Call, fix listing or escalate | Rep | 90% have a next step within 7 days |
| Nobody knows if follow-up helps | A comparison group | Sales ops | First-sale rates for both groups at day 90 |

## Questions to ask first
1. Who owns a seller after signing: the rep, support or nobody?
2. Does anyone already call new sellers? If so, the comparison isn't "check-in against nothing".
3. Are reps paid for signing or for sales? Extra unpaid work tends not to get done.
4. Can a rep see whether a seller has listed any products?
