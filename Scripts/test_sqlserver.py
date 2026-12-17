import os
import pyodbc
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("SQL_SERVER_HOST", "192.168.88.1")
port = os.getenv("SQL_SERVER_PORT", "1433")
database = os.getenv("SQL_SERVER_DATABASE", "UPL_DWH")
user = os.getenv("SQL_SERVER_USERNAME", "upl_etl")
password = os.getenv("SQL_SERVER_PASSWORD", "")
driver = os.getenv("SQL_SERVER_DRIVER", "{ODBC Driver 18 for SQL Server}")

conn_str = (
    f"DRIVER={driver};"
    f"SERVER={host},{port};"
    f"DATABASE={database};"
    f"UID={user};"
    f"PWD={password};"
    "TrustServerCertificate=yes;"
)

if __name__ == "__main__":
    print("=== Test de connexion SQL Server via pyodbc ===")
    print(f"Serveur : {host}:{port} | Base : {database} | Utilisateur : {user}")
    with pyodbc.connect(conn_str, timeout=10) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION;")
        row = cursor.fetchone()
        print("Connexion reussie :")
        print(row[0])
