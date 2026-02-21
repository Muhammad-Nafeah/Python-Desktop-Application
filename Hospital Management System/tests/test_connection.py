from database.connection import get_connection

def main():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("Select 1")
        result = cursor.fetchone()
        print("Connection OK, got:", result[0])
    except Exception as e:
        print("Connection Failed:", e)
    finally:
        conn.close()
if __name__ == "__main__":
    main()