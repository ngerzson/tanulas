import pyodbc
from datetime import datetime
import pandas as pd

current_date_str = datetime.today().strftime('%Y-%m-%d')

def get_data(factory, sqlSTR):
        global pyodbc, df, xcel_file, wrklib, asfile    
        
        if factory == 'H01':
            connection = pyodbc.connect(
                driver='{iSeries Access ODBC Driver}',
                system='AAAS02A',
                uid='',
                pwd='',
                translate=1)
            sql_query = sqlSTR
            wrkLib = 'igsmtmdat'
            asfile = 'dbast'
            df = pd.read_sql(sql_query, connection)
            connection.close()
            return df
        elif factory == 'N01':
            connection = pyodbc.connect(
                driver='{iSeries Access ODBC Driver}',
                system='AAAS02A',
                uid='',
                pwd='',
                translate=1)
            wrkLib = 'igsmtmdn1'
            asfile = 'teast'
            sql_query = sqlSTR
            df = pd.read_sql(sql_query, connection)
            connection.close()
            return df
        elif factory == 'A01':
            connection = pyodbc.connect(
                driver='{iSeries Access ODBC Driver}',
                system='AAAS01A',
                uid='',
                pwd='',
                translate=1)
            wrkLib = 'igsmtmdat'
            asfile = 'dbast'
            sql_query = sqlSTR
            df = pd.read_sql(sql_query, connection)
            connection.close()
            return df
        elif factory == 'S01':
            connection = pyodbc.connect(
                driver='{iSeries Access ODBC Driver}',
                system='AAAS01A',
                uid='',
                pwd='',
                translate=1)
            wrkLib = 'igsmtmds1'
            asfile = 'teast'
            sql_query = sqlSTR
            df = pd.read_sql(sql_query, connection)
            connection.close()
            return df
        else:
             print("Nem található ilyen rendszer!")
             return None
        
def get_params(factory, type):

    global wrklib
    global asfile
    global mdcfile
    global excel_file_path
    global ivhf_file

    wrklib = None  # Kezdeti értékek beállítása
    asfile = None  # Kezdeti értékek beállítása
    
    if factory == 'H01':
        wrklib = 'igsmtmdat'
        asfile = 'dbast'
        if type == 'Purchasing':
            mdcfile = 'a1kmdc02'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Purchasing\ISI\Item Supplier Information - H01- {current_date_str}.xlsx"
        elif type == 'Analytics':
            mdcfile = 'a1kmdc01'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Analytics\ISI\AP Item Supplier Information - H01 - {current_date_str}.xlsx"
        else:
            mdcfile = 'a1kmdc02'
        ivhf_file = 'ivh01.ivhf01'
        #excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\AP Item Supplier Information - H01.xlsx"
        #excel_file_path = fr"Item Supplier Information - H01.xlsx"
        return {"wrklib": wrklib, "asfile": asfile, "mdcfile": mdcfile, "excel_file_path": excel_file_path, "ivhf_file": ivhf_file}
    elif factory == 'N01':
        wrklib = 'igsmtmdn1'
        asfile = 'teast'
        if type == 'Purchasing':
            mdcfile = 'a1nmdc02'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Purchasing\ISI\Item Supplier Information - N01- {current_date_str}.xlsx"
        elif type == 'Analytics':
            mdcfile = 'a1nmdc01'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Analytics\ISI\AP Item Supplier Information - N01 - {current_date_str}.xlsx"
        else:
            mdcfile = 'a1nmdc02'
        ivhf_file = 'ivn01.ivhf01'
        #excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\AP Item Supplier Information - N01.xlsx"
        #excel_file_path = fr"Item Supplier Information - N01.xlsx"
        return {"wrklib": wrklib, "asfile": asfile, "mdcfile": mdcfile, "excel_file_path": excel_file_path, "ivhf_file": ivhf_file}
    elif factory == 'A01':
        wrklib = 'igsmtmdat'
        asfile = 'dbast'
        if type == 'Purchasing':
            mdcfile = 'a1amdc02'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Purchasing\ISI\Item Supplier Information - A01- {current_date_str}.xlsx"
        elif type == 'Analytics':
            mdcfile = 'a1amdc01'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Analytics\ISI\AP Item Supplier Information - A01 - {current_date_str}.xlsx"
        else:
            mdcfile = 'a1amdc02'
        ivhf_file = 'iva01.ivhf01'
        #excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\AP Item Supplier Information - A01.xlsx"
        #excel_file_path = fr"Item Supplier Information - A01.xlsx"
        return {"wrklib": wrklib, "asfile": asfile, "mdcfile": mdcfile, "excel_file_path": excel_file_path, "ivhf_file": ivhf_file}    
    elif factory == 'S01':
        wrklib = 'igsmtmds1'
        asfile = 'teast'
        if type == 'Purchasing':
            mdcfile = 'a1smdc02'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Purchasing\ISI\Item Supplier Information - S01- {current_date_str}.xlsx"
        elif type == 'Analytics':
            mdcfile = 'a1smdc01'
            excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\Core files\Unified\Analytics\ISI\AP Item Supplier Information - S01 - {current_date_str}.xlsx"
        else:
            mdcfile = 'a1smdc02'
        ivhf_file = 'ivs01.ivhf01'
        #excel_file_path = fr"\\ada\daten\OfficeKoermend\EINKAUF\Miszori Dóra\AP Item Supplier Information - S01.xlsx"
        #excel_file_path = fr"Item Supplier Information - S01.xlsx"
        return {"wrklib": wrklib, "asfile": asfile, "mdcfile": mdcfile, "excel_file_path": excel_file_path, "ivhf_file": ivhf_file}
    else:
        print("Nem található ilyen rendszer!")
        return None
    
