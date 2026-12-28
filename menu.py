import sqlite3

db = sqlite3.connect('sklad.db')
while True:
    poisk = input('поиск, мало, выход').strip().lower()
    if poisk == 'выход':
        break
    if poisk == 'мало':
        for stroka in db.execute('SELECT * FROM sklad WHERE kolichestvo < 5'):
            print(f"{stroka[0]}: осталось {stroka[1]} пора заказывать")
        continue

    if poisk == 'поиск':
        nazvanie = input('введите название препарата').strip().lower()
        stroka = db.execute('SELECT * FROM sklad WHERE nazvanie = ?', (nazvanie,)).fetchone()
        if stroka is not None:
            print(f"осталось: {stroka[1]}")
        else:
            print('нет такого препарата')
        continue

    print('нет такой комнады')
db.close()
