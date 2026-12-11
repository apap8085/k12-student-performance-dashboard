-- SQLite schema for K-12 Student Performance Dashboard
PRAGMA foreign_keys = ON;
-- Source tables are loaded from CSV by src/build_analytics.py.
-- Analytical views below assume those tables exist.
CREATE VIEW IF NOT EXISTS vw_attendance_by_grade AS
SELECT s.grade_level, ROUND(100.0 * AVG(a.is_present), 2) AS attendance_rate_pct,
       COUNT(*) AS attendance_records
FROM attendance a JOIN students s USING(student_id)
GROUP BY s.grade_level;

CREATE VIEW IF NOT EXISTS vw_course_completion AS
SELECT c.course_name, c.subject,
       COUNT(*) AS enrollment_count,
       ROUND(100.0 * AVG(CASE WHEN e.enrollment_status='Completed' THEN 1.0 ELSE 0.0 END),2) AS completion_rate_pct,
       ROUND(AVG(e.completion_pct),2) AS avg_progress_pct
FROM enrollments e JOIN courses c USING(course_id)
GROUP BY c.course_id, c.course_name, c.subject;

CREATE VIEW IF NOT EXISTS vw_student_kpis AS
SELECT * FROM student_kpis;

CREATE VIEW IF NOT EXISTS vw_at_risk_students AS
SELECT student_id, grade_level, school_id, attendance_rate, avg_completion_pct,
       engagement_score, assessment_avg_pct, risk_level, risk_reason_count
FROM student_kpis
WHERE risk_level IN ('High','Medium');
