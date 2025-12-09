import pyodbc
import pandas as pd

try:
    connection_string = (
        "DRIVER={IBM i Access ODBC Driver};"
        "SYSTEM=IDE_IRD_BE;"  # Replace with your AS/400 system name or IP
        "UID=IDE_IRD_BE;"      # Replace with your AS/400 username
        "PWD=IDE_IRD_BE;"         # Replace with your AS/400 password
        "DATABASE=SAL_ARB;"  # Replace with the database name if needed
    )
    connection = pyodbc.connect(connection_string)
    print("Connection successful!")

    # SQL lekérdezés végrehajtása
    query = "SELECT * FROM sal_arb.LIEF"
    cursor = connection.execute(query)
    
    # Eredmények lekérdezése
    rows = cursor.fetchall()
    
    # Oszlopnevek lekérdezése
    columns = [desc[0] for desc in cursor.description]           
    
    # DataFrame létrehozása
    df = pd.DataFrame.from_records(rows, columns=columns)
    
    # Eredmények mentése Excel fájlba
    df.to_excel("exported_data.xlsx", index=False)      
    print("Data exported to Excel successfully!")

    # Kapcsolat bezárása
    connection.close()

except pyodbc.Error as e:
    print("Error:", e)