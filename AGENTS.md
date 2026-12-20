# BikeShare project rules

Read PROJECT_CONTEXT.md, README.md, docs/research-plan.md, docs/decisions.md and docs/protocols/analysis.md. The local references folder holds the course requirements and syllabus. Keep it private. This standalone repository is unrelated to formalization.

- Follow the assignment and syllabus. Keep Python short and beginner-friendly. No Python comments, including inline comments. Use notebook Markdown explanations.
- Keep the notebook self-contained and retain executed outputs. Match the app's algorithm and model settings to the notebook. Implement searches and sorts manually. Use built-in sorting only to check correctness.
- Keep all six questions, at least eight meaningful plots, five supported conclusions, ML, the interactive app and Power BI. Use the same original anime theme in the website and defense slides.
- Never invent results, contributions or submission status. Update the live context after verification. Keep temporary builds and course materials out of Git.
- For dev-flow, obtain plan approval before building. Verify, update docs and get the requested independent review before Gate 2. Do not commit or push without explicit ship approval.

## Checks

Use Python 3.11 with requirements.txt. Execute a verification copy with `jupyter nbconvert --to notebook --execute project.ipynb --output verify.ipynb --output-dir .build` after creating .build. Check the six group comparisons and held-out errors against PROJECT_CONTEXT.md. Timings vary. Launch with `python -m streamlit run website/app.py` and follow README.md. Compare the PBIX totals, inspect both PDFs, and verify ZIP contents against the assignment. Update benchmark numbers across deliverables if the saved run changes.
