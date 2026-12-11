# K-12 Student Performance Dashboard

An end-to-end, portfolio-ready analytics project using **Python, SQL and Power BI** to monitor student attendance, course completion, learning engagement, academic performance and early-warning risk indicators.

> **Important:** All included records are synthetic and generated for demonstration. They do not represent real students or a real school. Do not upload identifiable student information (FERPA-protected or otherwise) to this public repository.

## Business problem
School and virtual-learning leaders need a consistent view of participation, progress and outcomes so they can identify students who may benefit from timely support. This project creates a reproducible analytics pipeline and a Power BI-ready data model.

## Dashboard questions
1. What is the attendance rate by grade, school and course?
2. What percentage of course enrollments are completed?
3. How actively are students using the learning platform?
4. How are assessment scores distributed across grades and subjects?
5. Which students meet the configurable early-warning criteria?

## Repository structure
```text
k12_student_performance_dashboard/
├── data/
│   ├── raw/                 # Synthetic source CSVs
│   └── processed/           # Generated student-level KPI output
├── docs/                    # Data dictionary, model and dashboard guide
├── notebooks/               # Exploratory analysis notebooks
├── power_bi/                # DAX measures, theme and Power BI build guide
├── sql/                     # SQLite schema, views and analysis queries
├── src/                     # Reusable Python analytics pipeline
├── tests/                   # Unit tests for KPI and risk logic
├── requirements.txt
└── README.md
```

## Quick start
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python src/build_analytics.py
pytest -q
```

The pipeline creates:
- `data/processed/student_kpis.csv`
- `data/processed/course_kpis.csv`
- `data/processed/at_risk_students.csv`
- `data/processed/dashboard_summary.json`
- `data/processed/k12_analytics.db`

## SQL
The project uses SQLite so it can run locally without a database server. The schema and analytical views are in `sql/`. After running the Python pipeline, open `data/processed/k12_analytics.db` with DB Browser for SQLite or query it with Python.

Example:
```sql
SELECT grade_level, ROUND(AVG(attendance_rate), 1) AS avg_attendance_pct
FROM vw_student_kpis
GROUP BY grade_level
ORDER BY grade_level;
```

## Power BI
Power BI Desktop is used to create the interactive report:
1. Open Power BI Desktop.
2. Get Data → Text/CSV and load the six CSVs from `data/raw/` (or use processed outputs).
3. Follow `power_bi/POWER_BI_BUILD_GUIDE.md` to create relationships and measures.
4. Add the visuals and slicers described in the guide.
5. Save the report as `K12_Student_Performance_Dashboard.pbix` on your machine.

**About the Power BI file:** `.pbix` is a binary report authored and saved by Power BI Desktop. This repository includes the data, DAX measures, theme and build instructions, but cannot truthfully include a working `.pbix` generated outside Power BI Desktop. Create and commit the `.pbix` after opening the model in Power BI Desktop if you want to publish that binary report to GitHub. Do not confuse `.pbix` with `.pbx`.

## Suggested dashboard pages
### 1. Executive overview
- KPI cards: active students, attendance rate, course completion rate, average assessment %
- Monthly attendance trend
- Enrollment/completion by grade
- Risk count by grade and school

### 2. Engagement
- Events per student
- Active learning days
- Event mix
- Engagement by course and grade

### 3. Academic performance
- Average assessment score
- Score distribution
- Performance by subject and grade
- Completion vs. score scatter plot

### 4. Student intervention list
- Student ID (synthetic), grade, attendance %, completion %, engagement score, assessment average, risk level and risk reasons
- Use conditional formatting and drill-through to student/course detail

## Risk methodology (transparent and configurable)
A student is flagged **High** if at least two of the following are true:
- Attendance below 75%
- Average course completion below 60%
- Engagement score below 35/100
- Average assessment percentage below 60%

A student is flagged **Medium** if exactly one condition is true. Otherwise **Low**.
This is a portfolio demonstration, not a validated educational or clinical prediction model. Risk flags should support human review, not determine student placement, discipline or access to services. Thresholds must be reviewed with educators before real-world use.

## Data model
- `students` 1-to-many `enrollments`, `attendance`, `activity_events`, `assessments`
- `courses` 1-to-many `enrollments`, `attendance`, `activity_events`, `assessments`
- Fact tables: enrollments, attendance, activity_events, assessments
- Dimensions: students, courses, date (recommended to create in Power BI)

## Quality and reproducibility
- Fixed random seed in data generation logic used to create this sample.
- Unit tests cover KPI calculations and risk classification.
- All measures are defined in `power_bi/measures.dax`.
- Data dictionary is in `docs/DATA_DICTIONARY.md`.

## Portfolio presentation
When discussing this project in an interview, explain:
1. The operational question and stakeholder audience.
2. How source data was cleaned and joined using SQL/Python.
3. How KPIs were defined and validated.
4. Why the risk logic is explainable and not a black-box decision.
5. What interventions a school team might investigate after reviewing the dashboard.

## License
Add a license of your choice before public distribution. The synthetic dataset and code are provided for portfolio demonstration.
