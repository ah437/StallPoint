# Build the Power BI report
The report is not built yet. These steps and measures have not been run in Power BI Desktop, so check each number in step 5.

1. Get data > Text/CSV. Load the four files in `powerbi/data`. Leave blank dates and `days_to_first_sale` as null.
2. View > Themes > Browse for themes. Pick `stallpoint_theme.json`.
3. Model view: link `dim_seller[seller_id]` to `fact_order[seller_id]`, and `dim_date[date]` to `fact_lead[first_contact]` and `fact_order[ordered_on]`. All one-to-many, single direction. Leave `fact_lead` and `dim_seller` unlinked; `origin` exists in both.
4. Create the check-in parameter, then add the measures in `measures.dax`.
5. Check before designing: Tracked Sellers 665, Active Sellers 291, Stalled Sellers 374, Sellers To Contact at day 30 = 554, Queue Size 73, Leads 8,000, Signed 842.
6. Build three pages:
   - **Activation:** stalled share, first sale by day, and the check-in slider.
   - **Weekly queue:** sellers with no sale, by rep, sorted by days since signing.
   - **Lead sources:** share of leads against share of signed sellers. Filter `first_contact` to January 2018 onward.
