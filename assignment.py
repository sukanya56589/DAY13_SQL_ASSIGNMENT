import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bharani@20",    
    database="StudentInfo"
)

cursor = conn.cursor()

print("\n========== STUDENT TABLE ==========")
cursor.execute("SELECT * FROM Student")
for row in cursor.fetchall():
    print(row)

print("\n========== GROUP BY: STUDENT COUNT ==========")
cursor.execute("""
SELECT Department, COUNT(*) AS Student_Count
FROM Student
GROUP BY Department
""")

for row in cursor.fetchall():
    print(row)

print("\n========== GROUP BY: AVERAGE MARKS ==========")
cursor.execute("""
SELECT Department, AVG(Marks) AS Average_Marks
FROM Student
GROUP BY Department
""")

for row in cursor.fetchall():
    print(row)

print("\n========== HAVING CLAUSE ==========")
cursor.execute("""
SELECT Department, AVG(Marks) AS Average_Marks
FROM Student
GROUP BY Department
HAVING AVG(Marks) > 80
""")

for row in cursor.fetchall():
    print(row)

print("\n========== COURSE TABLE ==========")
cursor.execute("SELECT * FROM Course")
for row in cursor.fetchall():
    print(row)

print("\n========== INNER JOIN ==========")
cursor.execute("""
SELECT Student.StudentName, Course.CourseName
FROM Student
INNER JOIN Course
ON Student.StudentID = Course.StudentID
""")

for row in cursor.fetchall():
    print(row)

print("\n========== LEFT JOIN ==========")
cursor.execute("""
SELECT Student.StudentName, Course.CourseName
FROM Student
LEFT JOIN Course
ON Student.StudentID = Course.StudentID
""")

for row in cursor.fetchall():
    print(row)

print("\n========== RIGHT JOIN ==========")
cursor.execute("""
SELECT Student.StudentName, Course.CourseName
FROM Student
RIGHT JOIN Course
ON Student.StudentID = Course.StudentID
""")

for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()

print("\nAssignment Completed Successfully!")