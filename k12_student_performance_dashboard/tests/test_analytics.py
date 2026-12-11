import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from build_analytics import build_student_kpis

def test_student_kpi_and_risk_classification():
    t = {
      "students": pd.DataFrame([{"student_id":"S1","grade_level":7,"school_id":"SCH01","is_active":True}]),
      "enrollments": pd.DataFrame([{"student_id":"S1","course_id":"C1","enrollment_status":"In Progress","completion_pct":40}]),
      "attendance": pd.DataFrame([{"student_id":"S1","is_present":0},{"student_id":"S1","is_present":1}]),
      "activity_events": pd.DataFrame([{"student_id":"S1","event_id":"EV1","event_date":"2026-01-01","duration_minutes":10}]),
      "assessments": pd.DataFrame([{"student_id":"S1","score":50,"max_score":100}]),
      "courses": pd.DataFrame()
    }
    result = build_student_kpis(t).iloc[0]
    assert result["attendance_rate"] == 50
    assert result["avg_completion_pct"] == 40
    assert result["assessment_avg_pct"] == 50
    assert result["risk_level"] == "High"
