import sqlite3
db = sqlite3.connect('sklad.db')
for stroka in db.execute('SELECT * FROM sklad'):
    print(stroka)
db.close()
