CREATE DATABASE StudentInfo;
USE StudentInfo;

CREATE TABLE Student (
    StudentID INT PRIMARY KEY,
    StudentName VARCHAR(50),
    Department VARCHAR(30),
    Marks INT
);

INSERT INTO Student VALUES
(101,'Akhil','CSE',85),
(102,'Meghana','ECE',78),
(103,'Rohit','CSE',90),
(104,'Pooja','EEE',72),
(105,'Harish','ECE',80),
(106,'Nikhil','CSE',88);

CREATE TABLE Course (
    CourseID INT PRIMARY KEY,
    StudentID INT,
    CourseName VARCHAR(50)
);

INSERT INTO Course VALUES
(1,101,'Python'),
(2,102,'Java'),
(3,103,'SQL'),
(4,106,'Machine Learning');