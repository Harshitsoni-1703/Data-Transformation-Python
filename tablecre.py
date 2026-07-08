from connect import get_connection
conn=get_connection()
cursor=conn.cursor()
sql='''
CREATE TABLE IF NOT EXISTS workers (
    employee_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100) DEFAULT 'Not Available',
    email VARCHAR(150) NOT NULL,
    salary INT NOT NULL,
    joining_date VARCHAR(50) DEFAULT 'Date Not Available',
    new_salary INT NOT NULL,
    incremented_amount INT NOT NULL
);
 








'''
cursor.execute(sql)
conn.commit()