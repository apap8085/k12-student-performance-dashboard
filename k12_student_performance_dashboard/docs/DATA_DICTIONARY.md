# Data dictionary

All data is synthetic. IDs are artificial and do not identify real people.

| File/table | Grain | Important fields |
|---|---|---|
| students | One row per student | student_id, grade_level, school_id, program_type, is_active |
| courses | One row per course | course_id, course_name, subject, target_grade |
| enrollments | One row per student-course enrollment | enrollment_status, completion_pct, enrollment_date |
| attendance | One row per student-course-session | attendance_date, is_present, absence_code |
| activity_events | One row per learning platform event | event_date, event_type, duration_minutes |
| assessments | One row per assessment attempt | score, max_score, assessment_date |
| student_kpis | One row per student | attendance_rate, avg_completion_pct, engagement_score, assessment_avg_pct, risk_level |
| course_kpis | One row per course | completion_rate, attendance_rate, assessment_avg_pct |

## KPI definitions
- Attendance rate = present sessions / all attendance sessions × 100.
- Course completion rate = completed enrollments / all enrollments × 100.
- Average course progress = arithmetic mean of enrollment completion_pct.
- Assessment percentage = score / max_score × 100.
- Engagement score = weighted normalized activity-event count (65%) and distinct active days (35%), capped at 100. The 95th percentile is used as the normalization denominator.
- Risk reasons = count of thresholds breached: attendance <75%, course progress <60%, engagement <35, assessment average <60%.
- High risk = 2 or more reasons; Medium = 1; Low = 0.

Thresholds are illustrative and should be validated with educators before operational use.
