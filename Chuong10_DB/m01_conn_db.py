import pyodbc

drive = 'SQL Server'
server = 'localhost\HP_MSSQLSERVER'
database = 'BikeStores'
username = ''
password = ''
str_sql = 'DRIVER={0};SERVER={1};DATABASE={2};UID={3};PWD={4}'.format(
    drive,
    server,
    database,
    username,
    password
)

cnxn = pyodbc.connect(str_sql)
cursor = cnxn.cursor()

query = """SELECT first_name, last_name, email, phone
           FROM sales.staffs"""
cursor.execute(query)

for row in cursor:
    print(row)

print(cnxn.fetchall())
print(cnxn.fetchall())

cnxn.close()