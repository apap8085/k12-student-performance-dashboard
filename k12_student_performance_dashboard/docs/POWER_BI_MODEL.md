# Power BI semantic model

Recommended relationships (single direction from dimensions to facts):
- students[student_id] 1:* enrollments[student_id]
- students[student_id] 1:* attendance[student_id]
- students[student_id] 1:* activity_events[student_id]
- students[student_id] 1:* assessments[student_id]
- courses[course_id] 1:* enrollments[course_id]
- courses[course_id] 1:* attendance[course_id]
- courses[course_id] 1:* activity_events[course_id]
- courses[course_id] 1:* assessments[course_id]

Create a Date table and relate it to each fact date as needed. Avoid ambiguous bidirectional relationships. For student intervention visuals, load processed/student_kpis.csv as a one-row-per-student analytical table.
