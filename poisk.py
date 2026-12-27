import sqlite3

db = sqlite3.connect('sklad.db')
nazvanie = input('чего ищем').strip().lower()
stroka = db.execute('SELECT * FROM sklad WHERE nazvanie = ?',(nazvanie,)).fetchone()
if stroka is None:
    print('нет такого лекарства ')
else:
    print(stroka)

db.close()