import sqlite3
database = 'database.sqlite'
c = sqlite3.connect(database)
print("Opened database successfully!!!!")