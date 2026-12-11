-- 1. Attendance by grade
SELECT grade_level, ROUND(100.0*AVG(is_present),1) attendance_pct
FROM attendance JOIN students USING(student_id)
GROUP BY grade_level ORDER BY grade_level;

-- 2. Course completion by subject
SELECT c.subject, ROUND(100.0*AVG(e.enrollment_status='Completed'),1) completion_pct
FROM enrollments e JOIN courses c USING(course_id)
GROUP BY c.subject ORDER BY completion_pct DESC;

-- 3. Engagement event mix
SELECT event_type, COUNT(*) event_count,
       ROUND(AVG(duration_minutes),1) avg_duration_minutes
FROM activity_events GROUP BY event_type ORDER BY event_count DESC;

-- 4. Students requiring review
SELECT student_id, grade_level, attendance_rate, avg_completion_pct,
       engagement_score, assessment_avg_pct, risk_level
FROM student_kpis WHERE risk_level <> 'Low'
ORDER BY risk_reason_count DESC, attendance_rate ASC;

-- 5. Assessment performance by subject
SELECT c.subject, ROUND(AVG(100.0*a.score/a.max_score),1) avg_score_pct
FROM assessments a JOIN courses c USING(course_id)
GROUP BY c.subject ORDER BY avg_score_pct DESC;
