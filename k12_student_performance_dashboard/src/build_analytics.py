"""Build student, course and early-warning analytics from the synthetic source CSVs."""
from pathlib import Path
import json
import sqlite3
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"

def load_sources():
    names = ["students", "courses", "enrollments", "attendance", "activity_events", "assessments"]
    return {n: pd.read_csv(RAW / f"{n}.csv") for n in names}

def build_student_kpis(t):
    students, enroll, att, events, assess = (t[k] for k in ["students","enrollments","attendance","activity_events","assessments"])
    e = enroll.groupby("student_id").agg(
        course_count=("course_id","nunique"),
        avg_completion_pct=("completion_pct","mean"),
        completed_courses=("enrollment_status",lambda x:(x=="Completed").sum())
    )
    a = att.groupby("student_id").agg(
        attendance_sessions=("is_present","size"),
        present_sessions=("is_present","sum")
    )
    a["attendance_rate"] = 100*a["present_sessions"]/a["attendance_sessions"]
    v = events.groupby("student_id").agg(
        event_count=("event_id","count"),
        active_days=("event_date","nunique"),
        total_engagement_minutes=("duration_minutes","sum")
    )
    # Transparent engagement score: event volume and active days, normalized to 0-100.
    v["engagement_score"] = np.clip(
        0.65 * (v["event_count"] / max(v["event_count"].quantile(.95),1) * 100) +
        0.35 * (v["active_days"] / max(v["active_days"].quantile(.95),1) * 100), 0, 100)
    q = assess.assign(score_pct=100*assess["score"]/assess["max_score"]).groupby("student_id").agg(
        assessment_avg_pct=("score_pct","mean")
    )
    out = students.merge(e,left_on="student_id",right_index=True,how="left") \
                  .merge(a,left_on="student_id",right_index=True,how="left") \
                  .merge(v,left_on="student_id",right_index=True,how="left") \
                  .merge(q,left_on="student_id",right_index=True,how="left")
    numeric = ["course_count","avg_completion_pct","completed_courses","attendance_sessions","present_sessions",
               "attendance_rate","event_count","active_days","total_engagement_minutes","engagement_score","assessment_avg_pct"]
    out[numeric] = out[numeric].fillna(0)
    out["risk_reason_count"] = (
        (out["attendance_rate"] < 75).astype(int) +
        (out["avg_completion_pct"] < 60).astype(int) +
        (out["engagement_score"] < 35).astype(int) +
        (out["assessment_avg_pct"] < 60).astype(int)
    )
    out["risk_level"] = np.select([out["risk_reason_count"]>=2,out["risk_reason_count"]==1],["High","Medium"],default="Low")
    return out

def build_course_kpis(t):
    courses, enroll, att, events, assess = (t[k] for k in ["courses","enrollments","attendance","activity_events","assessments"])
    e = enroll.groupby("course_id").agg(
        enrolled_students=("student_id","nunique"),
        completion_rate=("enrollment_status",lambda x:100*(x=="Completed").mean()),
        avg_completion_pct=("completion_pct","mean")
    )
    a = att.groupby("course_id").agg(attendance_rate=("is_present",lambda x:100*x.mean()))
    v = events.groupby("course_id").agg(event_count=("event_id","count"),engagement_minutes=("duration_minutes","sum"))
    q = assess.assign(score_pct=100*assess.score/assess.max_score).groupby("course_id").agg(assessment_avg_pct=("score_pct","mean"))
    return courses.merge(e,left_on="course_id",right_index=True,how="left").merge(a,left_on="course_id",right_index=True,how="left").merge(v,left_on="course_id",right_index=True,how="left").merge(q,left_on="course_id",right_index=True,how="left")

def write_database(t, student_kpis, course_kpis):
    OUT.mkdir(parents=True,exist_ok=True)
    db=OUT/"k12_analytics.db"
    if db.exists(): db.unlink()
    with sqlite3.connect(db) as con:
        for name,df in t.items(): df.to_sql(name,con,index=False,if_exists="replace")
        student_kpis.to_sql("student_kpis",con,index=False,if_exists="replace")
        course_kpis.to_sql("course_kpis",con,index=False,if_exists="replace")
    return db

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    t=load_sources()
    sk=build_student_kpis(t)
    ck=build_course_kpis(t)
    sk.to_csv(OUT/"student_kpis.csv",index=False)
    ck.to_csv(OUT/"course_kpis.csv",index=False)
    sk[sk.risk_level=="High"].sort_values(["risk_reason_count","attendance_rate"],ascending=[False,True]).to_csv(OUT/"at_risk_students.csv",index=False)
    summary={
        "active_students":int(t["students"].is_active.sum()),
        "attendance_rate_pct":round(float(t["attendance"].is_present.mean()*100),2),
        "course_completion_rate_pct":round(float((t["enrollments"].enrollment_status=="Completed").mean()*100),2),
        "average_assessment_pct":round(float((100*t["assessments"].score/t["assessments"].max_score).mean()),2),
        "high_risk_students":int((sk.risk_level=="High").sum()),
        "medium_risk_students":int((sk.risk_level=="Medium").sum()),
        "low_risk_students":int((sk.risk_level=="Low").sum())
    }
    (OUT/"dashboard_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    write_database(t,sk,ck)
    print("Analytics built successfully:",summary)

if __name__=="__main__":
    main()
