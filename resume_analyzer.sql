CREATE DATABASE resume_analyzer;
USE resume_analyzer;

CREATE TABLE IF NOT EXISTS candidates (
    candidate_id INT AUTO_INCREMENT PRIMARY KEY,
    candidate_name VARCHAR(100),
    email VARCHAR(150),
    phone VARCHAR(20),
    resume_filename VARCHAR(255),
    extracted_text LONGTEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS candidate_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    candidate_id INT NOT NULL,
    skill_name VARCHAR(100) NOT NULL,
    FOREIGN KEY (candidate_id)
        REFERENCES candidates(candidate_id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS jobs (
    job_id INT AUTO_INCREMENT PRIMARY KEY,
    job_title VARCHAR(150) NOT NULL,
    company_name VARCHAR(150),
    job_description TEXT,
    required_skills TEXT,
    experience_level VARCHAR(50),
    location VARCHAR(100)
);

INSERT INTO jobs
(job_title, company_name, job_description, required_skills,
 experience_level, location)
VALUES
(
    'Python Developer',
    'Tech Solutions',
    'Develop Python applications, write SQL queries, and build APIs.',
    'Python, SQL, MySQL, Git, APIs',
    'Fresher',
    'Hyderabad'
),
(
    'Data Analyst',
    'Insight Analytics',
    'Analyze datasets, clean data, create visualizations, and report insights.',
    'Python, SQL, MySQL, Pandas, NumPy, Power BI, Statistics',
    'Fresher',
    'Hyderabad'
),
(
    'Machine Learning Engineer',
    'AI Innovations',
    'Build machine learning models and evaluate predictive performance.',
    'Python, Pandas, NumPy, Scikit-learn, Machine Learning, SQL',
    'Entry Level',
    'Bengaluru'
),
(
    'Business Intelligence Analyst',
    'DataWorks',
    'Create business reports and dashboards using SQL and BI tools.',
    'SQL, MySQL, Power BI, Excel, Data Analysis',
    'Fresher',
    'Hyderabad'
),
(
    'Junior Data Scientist',
    'Future AI Labs',
    'Perform exploratory data analysis and develop predictive models.',
    'Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Statistics',
    'Entry Level',
    'Remote'
);

SELECT * FROM jobs;
SELECT job_id, job_title, required_skills FROM jobs;
SELECT COUNT(*) AS total_jobs FROM jobs;
SELECT * FROM candidates;
SELECT * FROM candidate_skills;