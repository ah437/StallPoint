# Build the Salesforce seller queue
The org is not built yet. Use a free Developer Edition org.

1. On **Account**, add these fields: `Seller Key` (text 40, External ID, unique), `Signed On` and `First Sale` (date), `Rep Name`, `Segment`, `Lead Type`, `Lead Source` (text), `Next Step` (picklist: Call, Fix listing, Escalate) and `Next Step On` (date).
2. Add a checkbox formula field `Needs Contact`:
   `AND(ISBLANK(First_Sale__c), TODAY() - Signed_On__c >= 14, TODAY() - Signed_On__c <= 90)`
3. Run `python automation/export_tools.py` so the dates are current.
4. Load `sellers.csv` into Accounts with the Data Import Wizard, matching on Seller Key.
5. Create a list view **No sale yet**: Needs Contact = true and Next Step is blank. Sort by Signed On, oldest first.
6. Add a validation rule: `AND(NOT(ISBLANK(TEXT(Next_Step__c))), ISBLANK(Next_Step_On__c))`
7. Create a report grouped by Rep Name and place it on a dashboard.
8. Record a one-minute demo of one seller moving from flagged to actioned.

Dates are moved forward for the demo. Say so when you show it.
