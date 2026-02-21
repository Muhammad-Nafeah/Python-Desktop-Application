import pyodbc


def get_connection():
    return pyodbc.connect(
        "Driver={ODBC Driver 17 for SQL Server};"
        "Server=DESKTOP-GLLJDAK\\MSSQLSERVER01;"
        "Database=HospitalDB;"
        "Trusted_Connection=yes;"
    );

def get_cursor():

    conn = get_connection()
    return conn , conn.cursor()