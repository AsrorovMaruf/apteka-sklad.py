import sqlite3

db = sqlite3.connect('sklad.db')

for stroka in db.execute('SELECT * FROM sklad WHERE kolichestvo < 5'):
    print(f"{stroka[0]}: осталось {stroka[1]} пора заказывать")

db.close()