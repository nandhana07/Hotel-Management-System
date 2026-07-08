import pyodbc

def get_connection():
    return pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=HYSAN11;"
        "DATABASE=BookingDB;"
        "Trusted_Connection=yes;"
    )