# MSSQL Server Database Helper
import pyodbc
from typing import List, Dict, Optional
import logging

# Database connection configuration
DB_CONFIG = {
    'server': 'localhost',  # or your SQL Server instance
    'database': 'QLNV_DB',
    'driver': 'ODBC Driver 17 for SQL Server',  # or 'SQL Server'
    'trusted_connection': 'yes',  # Use Windows Authentication
    # For SQL Server Authentication, use:
    # 'username': 'your_username',
    # 'password': 'your_password'
}

# Sample data for initialization
INIT_EMPLOYEES = [
    # id, ho_ten, loai, luong_cb, so_ng, so_sp, he_so_ql
    (101, 'Nguyen Van A', 'vp', 6000000, 22, None, None),
    (102, 'Nguyen Van B', 'bh', 7000000, None, 250, None),
    (103, 'Nguyen Van C', 'vp', 5000000, 18, None, None),
    (104, 'Nguyen Van D', 'ql', 12000000, None, None, 2.2),
    (105, 'Le Thi E', 'bh', 6500000, None, 280, None),
]

INIT_USERS = [
    ('admin', 'admin123', 'admin'),
    ('user1', 'user123', 'user'),
    ('user2', 'user456', 'user')
]

def get_connection_string():
    """Build connection string for SQL Server"""
    if 'username' in DB_CONFIG and 'password' in DB_CONFIG:
        # SQL Server Authentication
        return (
            f"DRIVER={{{DB_CONFIG['driver']}}};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
            f"UID={DB_CONFIG['username']};"
            f"PWD={DB_CONFIG['password']}"
        )
    else:
        # Windows Authentication
        return (
            f"DRIVER={{{DB_CONFIG['driver']}}};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
            f"Trusted_Connection={DB_CONFIG['trusted_connection']}"
        )

def get_conn():
    """Get database connection"""
    try:
        conn_str = get_connection_string()
        conn = pyodbc.connect(conn_str)
        return conn
    except pyodbc.Error as e:
        print(f"Error connecting to database: {e}")
        print("Make sure:")
        print("1. SQL Server is running")
        print("2. QLNV_DB database exists (run the SQL setup script)")
        print("3. pyodbc is installed: pip install pyodbc")
        raise

def init_db(force_seed: bool = False):
    """Initialize database - assumes tables already exist from SQL script"""
    try:
        conn = get_conn()
        cursor = conn.cursor()

        # Check if data already exists
        cursor.execute("SELECT COUNT(*) FROM employees")
        emp_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]

        if (emp_count == 0 or force_seed) and not force_seed:
            print("Database tables found but no data.")
            print("Sample data should be inserted via the SQL setup script.")
            print("If you need to reset data, run the SQL script again.")

        conn.close()
        print(f"Database connection successful: {DB_CONFIG['database']}")
        print(f"Employees: {emp_count}, Users: {user_count}")

    except Exception as e:
        print(f"Database initialization error: {e}")
        print("Please run the qlnv_database_setup.sql script first!")
        raise

def authenticate_user(username: str, password: str) -> Optional[Dict]:
    """Authenticate user and return user info"""
    try:
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute("EXEC AuthenticateUser ?, ?", (username, password))
        row = cursor.fetchone()

        if row:
            user = {
                'id': row[0],
                'username': row[1],
                'role': row[2]
            }
            conn.close()
            return user

        conn.close()
        return None

    except Exception as e:
        print(f"Authentication error: {e}")
        return None

def fetch_all_employees() -> List[Dict]:
    """Get all employees"""
    try:
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute("EXEC GetAllEmployees")
        rows = cursor.fetchall()

        employees = []
        for row in rows:
            emp = {
                'id': row[0],
                'ho_ten': row[1],
                'loai': row[2],
                'luong_cb': row[3],
                'so_ng': row[4],
                'so_sp': row[5],
                'he_so_ql': row[6],
                'luong_ht': row[7],
                'thuong': row[8],
                'updated_at': row[9]
            }
            employees.append(emp)

        conn.close()
        return employees

    except Exception as e:
        print(f"Error fetching employees: {e}")
        return []

def update_employee_salary(id_: int, luong_ht: int):
    """Update employee salary"""
    try:
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute("EXEC UpdateEmployeeSalary ?, ?", (id_, luong_ht))
        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Error updating salary: {e}")

def update_employee_bonus(id_: int, bonus: int):
    """Update employee bonus"""
    try:
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute("EXEC UpdateEmployeeBonus ?, ?", (id_, bonus))
        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Error updating bonus: {e}")

def reset_all_bonuses():
    """Reset all employee bonuses to 0"""
    try:
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute("EXEC ResetAllBonuses")
        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Error resetting bonuses: {e}")

def test_connection():
    """Test database connection"""
    try:
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        conn.close()
        print("Database connection successful!")
        print(f"SQL Server Version: {version}")
        return True
    except Exception as e:
        print(f"Connection test failed: {e}")
        return False

__all__ = [
    'init_db', 'authenticate_user', 'fetch_all_employees',
    'update_employee_salary', 'update_employee_bonus', 'reset_all_bonuses',
    'test_connection'
]
