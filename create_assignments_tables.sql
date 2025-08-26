USE assignment_system;

CREATE TABLE assignments (
    assignment_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    description TEXT,
    due_date DATE,
    teacher_id INT,
    FOREIGN KEY (teacher_id) REFERENCES users(user_id)
);

CREATE TABLE submissions (
    submission_id INT AUTO_INCREMENT PRIMARY KEY,
    assignment_id INT,
    student_id INT,
    submitted_on DATETIME,
    file_path VARCHAR(255),
    grade VARCHAR(5),
    FOREIGN KEY (assignment_id) REFERENCES assignments(assignment_id),
    FOREIGN KEY (student_id) REFERENCES users(user_id)
);
SELECT * FROM users WHERE role = 'teacher';
USE assignment_system;

ALTER TABLE submissions
ADD COLUMN marks INT DEFAULT NULL;
USE assignment_system;

DROP TABLE IF EXISTS submissions;

CREATE TABLE submissions (
    submission_id INT AUTO_INCREMENT PRIMARY KEY,
    assignment_id INT,
    student_id INT,
    file_path VARCHAR(255),
    submitted_on DATETIME,
    marks INT DEFAULT NULL,
    FOREIGN KEY (assignment_id) REFERENCES assignments(assignment_id),
    FOREIGN KEY (student_id) REFERENCES users(user_id)
);
DESCRIBE submissions;
ALTER TABLE submissions CHANGE grade marks INT;
describe submissions;
ALTER TABLE users
ADD COLUMN security_question VARCHAR(255),
ADD COLUMN security_answer VARCHAR(255);
