# BikeShare status

Local build on an empty main branch in cyrkaade/final_algos. Gate 1 approved. No commit, publication, registration or submission yet. BikeShare is the working team prefix. Both Opus 5.5 XHigh reviews completed. Gate 2 pending.

## Verified locally

- Executed 21 notebook code cells via nbconvert with Python 3.11. Eight report pages, 14 slides and nine notebook plots. The application and notebook contain no Python comment tokens.
- 17,379 unique observed hours, 17 original and 23 cleaned columns, 3,292,679 rentals. No empty cells or duplicate records. Retained 505 IQR peaks. Gaps cover 165 hours.
- The workday mean peaks at 17:00 and the day-off mean at 13:00. Summer leads. Casual demand rises on days off. See the report for the six comparisons.
- Searched IDs 15000 and 20000. Tested missing, boundary and empty inputs, both sort directions, two keys and repeated values. Reversed 1,000-row rental data took 495,041 insertion comparisons and 5,628 merge comparisons.
- Train 13,903 hours, test 3,476. Linear MAE 143.30, RMSE 189.48, R² 0.261. Forest MAE 53.35, RMSE 80.82, R² 0.866. Random seed 42, 60 trees. These are historical estimates.
- Streamlit AppTest exercised all five pages, empty filters, a missing ID, ranking, algorithm comparisons and prediction. The extracted website loaded the expected total. The 11 ZIP entries matched the source files byte for byte.
- Created the PBIX with pbix-mcp and independently read its embedded table with PBIXRay. All ten fields matched every row. Checked six measures and data bindings on 13 visuals plus a summary text box. Power BI Desktop installation failed at Windows elevation. Desktop rendering and slicer behavior remain unverified.
- Checked exported slide and report PDF page images and text bounds. Local build tools and the submission ZIP are ignored by Git.

## Review revisions

The first review found no blocking bug. The revised notebook tests descending insertion sort on both keys, labels and orders the charts, compares growth against Big-O and ends with six recommendations. The report and deck include the growth comparison and recommendations. Power BI now includes a seasonal chart, chart titles and a summary. Both slide formats are in the ZIP. Re-executed the notebook and the five-page app tests. Verified the PBIX data, bounds and the archive again.

Opus 5.5 XHigh checked the saved revisions and confirmed all five fixes with no blocking issues or regressions. The reviewer did not re-run the notebook, app or PBIXRay. In a fresh extraction the builder ran the app and notebook again, reproducing the cleaned CSV byte for byte and the same forest MAE. Desktop visual rendering, slicer behavior and default ordering are still unverified.

## Next steps

Check Power BI Desktop interactions when available. Confirm the topic and source are in the lecturer's registration sheet. Both students should rehearse the complete notebook and explain their roles. Do not publish or submit automatically.
