import sqlite3
import pandas as p
database = 'database.sqlite'
c = sqlite3.connect(database)
print("Opened database successfully!!!!")
tables = p.read_sql("""select * from sqlite_master where type = 'table'""", c)
print(tables)