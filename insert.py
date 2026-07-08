import json
import mysql.connector
from connect import get_connection

# 1. JSON file se data load karna
try:
    with open("filtered_emp.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    print("❌ Error: 'worker.json' Doesn't exist ! please Check file name or location !")
    exit()

# 2. Database connection setup
try:
    con = get_connection()
    cursor = con.cursor()
    print("Connection established successfully! 👍")

    # 3. SQL Insert Query
    insert_query = """
    INSERT INTO workers (employee_id, name, department, email, salary, joining_date, new_salary, incremented_amount) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    print("Loading.............. ⏳")

    # 4. Loop chalakar safely data insert karna
    for i in data:
        employee_id = i.get("employee_id")
        name = i.get("name")
        department = i.get("department") or "Not Available"
        email = i.get("email") or "invalid email"
        
        # SUDHAR: Agar JSON me salary 'null' (None) milti hai, toh yeh automatic 0 ho jayegi
        salary = i.get("salary") or 0
        
        joining_date = i.get("joining_date") or "Date Not Available"
        
        # Fallback Logic: Agar key nahi mili ya null hai, toh runtime par calculate ho jayega (TypeError nahi aayega)
        new_salary = i.get("New salary") or i.get("new_salary") or int(salary * 1.1)
        incremented_amount = i.get("incremented Amount") or i.get("incremented_amount") or (int(new_salary) - salary)

        row_data = (
            employee_id,
            name,
            department,
            email,
            salary,
            joining_date,
            int(new_salary),          
            int(incremented_amount)   
        )
        
        # Query execute karna
        cursor.execute(insert_query, row_data)  

    
    con.commit()
    print(f"🎉 Congratulation ({len(data)}) data is uploaded on MySQL server")

except mysql.connector.Error as err:
    print(f"❌ MySQL Error aaya: {err}")

finally:
    
    if 'con' in locals() and con.is_connected():
        cursor.close()
        con.close()
        print("Database connection safely closed. 🔌")