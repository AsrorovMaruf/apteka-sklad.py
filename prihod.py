import sqlite3

db = sqlite3.connect('sklad.db')
nazvanie = input('введите навание препарата').strip().lower()
while True:
    kolichestvo = input('введите количество:').strip()
    if  kolichestvo.isdigit():
        break
    print('введите число цифрами')

stroka = db.execute('SELECT * FROM sklad WHERE nazvanie = ?',(nazvanie,)).fetchone()
if stroka is None:
    db.execute('INSERT INTO sklad VALUES (?, ?)', (nazvanie, int(kolichestvo)))
else:
    db.execute('UPDATE sklad SET kolichestvo = kolichestvo + ? where nazvanie = ?', (int(kolichestvo), nazvanie))
db.commit()
db.close()