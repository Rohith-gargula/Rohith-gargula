# MinuteCheck
**Which commitments from a project meeting need follow-up this week?**

A local review tool for a programme office. A classifier proposes a label for each line. A reviewer checks the evidence, fills in missing details and releases a weekly brief. Built with Python, scikit-learn, SQLite and Streamlit by Rohith Goud Gargula with AI coding assistance.

![Streamlit showing the synthetic supplier pilot and editable review queue](review.png)

## Try a two-minute review
1. Keep the synthetic supplier pilot and the 7 January 2027 review date. The classifier proposes four actions. Nothing enters the weekly brief yet.
2. Check each label against its source and tick Reviewed. Elina's reconciliation is overdue. Arun has until 10 January. The finance review has no owner and “Friday” needs a confirmed date.
3. Test a correction by marking Elina's task closed. Check the overdue count, then download the reviewed brief and CSV. Treat the close as a scenario only.
4. Ask “What could delay settlement?” to retrieve statement 3. Search uses the original notes, including unreviewed lines.

## Run locally in Windows PowerShell
Use Python 3.11 or 3.12 from the repository folder.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe evaluate.py
.\.venv\Scripts\python.exe -m streamlit run app.py
~~~

## What the evidence supports
TF-IDF unigrams and bigrams feed a four-class logistic regression trained on 42 synthetic statements. A separate [24-line set](holdout.txt) contains six hand-labelled examples per class. [See the scores and every mistake](evaluation.txt).

| Check | Result | Implication |
|---|---:|---|
| Correct labels | 21/24 | Small synthetic demonstration only |
| Risks found | 4/6 | Check apparent decisions for missed risks |
| Action lines found | 6/6 | Owner and date quality require separate checks |

The simple baseline of assigning a single class would score 6/24 on this balanced set. The authoring style overlaps across sets. These results cannot establish real meeting accuracy, time savings or production readiness. A next trial would use separately labelled, approved meeting records, measure reviewer time and compare missed actions against manual minutes.

## Controls and architecture
- One statement per line. The classifier proposes types. Separate patterns look for a single capitalised first name before will, to or must, and an ISO date following by. They can miss names, misread negation or confuse a team with an individual.
- SQLite computes review, closed, incomplete, overdue and open states in that order. Incomplete actions can also be late. Review that queue separately. Source IDs refer to nonblank statements in one input.
- The weekly brief groups checked lines verbatim. It does not infer extra commitments. Export before leaving. The in-memory register has no durable approval history. Use synthetic or authorised material only.
- **Optional local generation** requires Ollama running locally with `ollama pull qwen2.5:3b`. The app retrieves up to three TF-IDF matches. Only pressing the answer button sends excerpts and the question to the loopback service. [The reusable prompt](engine.py) requests numbered sources. Citation IDs are checked, factual support still needs review. The test mocks an invalid citation. Live model output was not evaluated.
- **Power BI handoff** Import [Actions.csv](PowerBI/Actions.csv) as Actions, set Due and AsOf to Date, add the [measures](PowerBI/Measures.dax) and plot Action Count by Status with an Owner slicer. This sample assumes all lines reviewed. Expect one overdue, one open and two incomplete. Replace with one app export per refresh. The measures are provided as source and have not been tested in Power BI Desktop.

All people, meetings and deadlines in this demonstration are fictional. No employer data is included.
