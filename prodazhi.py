import sqlite3

db = sqlite3.connect('sklad.db')
nazvanie = input('чего ищем').strip().lower()
stroka = db.execute('SELECT * FROM sklad WHERE nazvanie = ?',(nazvanie,)).fetchone()
if stroka is None:
    print('нет такого лекарства ')
else:
    print('осталось:', stroka[1])

    while True:
        kolichestvo = input('введите количество препарата').strip()
        if kolichestvo.isdigit():
            break
        else:
            print('введите количество цифрами')

    if int(kolichestvo) > stroka[1]:
        print('столько нету ')
    else:
        db.execute('UPDATE sklad SET kolichestvo = kolichestvo - ? WHERE nazvanie = ?',(int(kolichestvo), nazvanie,))

db.commit()
db.close()