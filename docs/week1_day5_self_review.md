\# Week 1 – Day 5 Self-Review Checklist



\*\*Task:\*\* Three-Agent Sequential CrewAI Workflow  

\*\*Branch:\*\* `feat/aiml-W1-salma`  

\*\*CrewAI Version:\*\* 1.15.32



\## 1. Implementation Checklist



\- \[x] Created three agents: Researcher, Analyst, and Writer.

\- \[x] Configured sequential execution using `Process.sequential`.

\- \[x] Implemented a custom deterministic `DatasetMockLLM` using `BaseLLM`.

\- \[x] Executed the workflow using `crew.kickoff()`.

\- \[x] Used the processed Day 4 dataset (`crewai\_full\_data.csv`).

\- \[x] Validated required columns and numeric data.

\- \[x] Generated agent outputs and a final executive report.



\## 2. Output Files



\- \[x] Generated `results/week1\_results.csv`.

\- \[x] Generated `results/week1\_report.md`.

\- \[x] Verified the generated CSV and Markdown report.



\## 3. Documentation and Evidence



\- \[x] Updated `README.md`.

\- \[x] Updated `requirements.txt`.

\- \[x] Captured four updated screenshots in `docs/evidence/day5/`.

\- \[x] Documented the local deterministic mock LLM execution mode.

\- \[x] Documented the calculated order value methodology and limitations.



\## 4. Testing and Review



\- \[x] Python compilation successful.

\- \[x] CrewAI workflow executed successfully.

\- \[x] Confirmed all three agents completed their tasks.

\- \[x] Verified generated output files.

\- \[x] `git diff --check` passed.

\- \[x] Completed CIA review and follow-up interaction.



\## 5. Limitations



\- The workflow uses a local deterministic mock LLM, not a live external AI model.

\- Calculated order value is Quantity × Unit Price; it is not verified actual revenue.

\- Discounts, taxes, and shipping are excluded.

\- No Matplotlib or Seaborn chart is included in this Day 5 workflow.



\## 6. Pending Before Submission



\- \[ ] Complete final self-review.

\- \[ ] Commit code and results.

\- \[ ] Commit documentation and evidence separately.

\- \[ ] Push changes to the feature branch.

\- \[ ] Verify updates in the existing pull request.



\*\*Self-review status:\*\* Implementation and CIA review completed; Git submission pending.



