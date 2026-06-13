# Student Information Management Using SQL and Python

## Description

This project is designed to demonstrate advanced SQL query operations on a Student Information database. It integrates Python with MySQL to execute and display query results directly from a Python program.

## Objectives

* Manage student and course records
* Perform data analysis using SQL queries
* Demonstrate database connectivity through Python

## Key Concepts Covered

### SQL Concepts

* GROUP BY
* COUNT()
* AVG()
* HAVING
* INNER JOIN
* LEFT JOIN
* RIGHT JOIN

### Python Concepts

* MySQL Database Connection
* Query Execution
* Fetching and Displaying Records

## Database Schema

### Student Table

Stores student details such as:

* Student ID
* Student Name
* Department
* Marks

### Course Table

Stores course information assigned to students.

## Output Generated

* Student records
* Department-wise student count
* Department-wise average marks
* Filtered results using HAVING clause
* Course records
* INNER JOIN results
* LEFT JOIN results
* RIGHT JOIN results

## Tools and Technologies

* Python 3
* MySQL Server
* MySQL Workbench
* mysql-connector-python
* VS Code

## Execution Steps

1. Create the database using `assignment.sql`.
2. Install required package:

   ```bash
   pip install mysql-connector-python
   ```
3. Configure MySQL credentials in `assignment.py`.
4. Execute:

   ```bash
   python assignment.py
   ```

## Project Files

```text
assignment.sql
assignment.py
README.md
```

## Conclusion

This project provides practical experience in performing advanced SQL operations and integrating MySQL databases with Python applications for efficient data retrieval and analysis.

