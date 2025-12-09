import pyodbc
import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.worksheet.table import Table, TableStyleInfo

try:
    connection_string = (
        "DRIVER={IBM i Access ODBC Driver};"
        "SYSTEM=IDE_IRD_BE;"  # Replace with your AS/400 system name or IP
        "UID=IDE_IRD_BE;"      # Replace with your AS/400 username
        "PWD=IDE_IRD_BE;"         # Replace with your AS/400 password
        "DATABASE=IGSMTMDS1;"  # Replace with the database name if needed
    )
    connection = pyodbc.connect(connection_string)
    print("Connection successful!")

    # SQL lekérdezés végrehajtása
    query = "SELECT dasanr, dasab1, dasab2 FROM igsmtmds1.TEAST WHERE dasanr LIKE 'EK%'"
    cursor = connection.execute(query)
    
    # Eredmények lekérdezése
    rows = cursor.fetchall()
    
    # Oszlopnevek lekérdezése
    columns = [desc[0] for desc in cursor.description]
    
    # DataFrame létrehozása
    df = pd.DataFrame.from_records(rows, columns=columns)
    
    # Excel fájl létrehozása
    wb = Workbook()
    ws = wb.active
    ws.title = "Query Results"
    
    # DataFrame beillesztése az Excel munkalapra
    for r in dataframe_to_rows(df, index=False, header=True):
        ws.append(r)
    
    # Táblázat létrehozása
    tab = Table(displayName="Table1", ref=f"A1:{chr(65+len(columns)-1)}{len(df)+1}")
    
    # Stílus beállítása a táblázathoz
    style = TableStyleInfo(
        name="TableStyleMedium9", 
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=True
    )
    tab.tableStyleInfo = style
    ws.add_table(tab)
    
    # Excel fájl mentése
    wb.save("formatted_table.xlsx")
    print("Data exported to Excel as a table successfully!")

    # Kapcsolat bezárása
    connection.close()

except pyodbc.Error as e:
    print("Error:", e)