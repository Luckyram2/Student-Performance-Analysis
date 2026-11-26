CREATE DATABASE IF NOT EXISTS student_performance;
USE student_performance;
CREATE TABLE students (
 student_id INT PRIMARY KEY AUTO_INCREMENT,
 student_name VARCHAR(100) NOT NULL,
 class_name VARCHAR(30) NOT NULL
);
CREATE TABLE marks (
 mark_id INT PRIMARY KEY AUTO_INCREMENT,
 student_id INT NOT NULL,
 subject VARCHAR(50) NOT NULL,
 marks_obtained DECIMAL(5,2) NOT NULL,
 max_marks DECIMAL(5,2) NOT NULL DEFAULT 100,
 FOREIGN KEY (student_id) REFERENCES students(student_id)
);
INSERT INTO students (student_name,class_name) VALUES
('Asha','BSc CS'),('Rahul','BSc CS'),('Priya','BSc CS'),('Kiran','BSc CS'),('Meena','BSc CS');
INSERT INTO marks (student_id,subject,marks_obtained,max_marks) VALUES
(1,'Python',88,100),(1,'SQL',91,100),(1,'Statistics',84,100),
(2,'Python',76,100),(2,'SQL',82,100),(2,'Statistics',79,100),
(3,'Python',95,100),(3,'SQL',89,100),(3,'Statistics',93,100),
(4,'Python',55,100),(4,'SQL',61,100),(4,'Statistics',58,100),
(5,'Python',67,100),(5,'SQL',72,100),(5,'Statistics',70,100);
