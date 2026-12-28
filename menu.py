import sqlite3

db = sqlite3.connect('sklad.db')
while True:
    poisk = input('поиск, мало, приход, продажа, склад, выход').strip().lower()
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

    if poisk == 'приход':
        nazvanie = input('введите название препарата').strip().lower()
        while True:
            kolichestvo = input('введите количество:').strip()
            if kolichestvo.isdigit():
                break
            print('введите число цифрами')

        stroka = db.execute('SELECT * FROM sklad WHERE nazvanie = ?', (nazvanie,)).fetchone()
        if stroka is None:
            db.execute('INSERT INTO sklad VALUES (?, ?)', (nazvanie, int(kolichestvo)))
        else:
            db.execute('UPDATE sklad SET kolichestvo = kolichestvo + ? where nazvanie = ?', (int(kolichestvo), nazvanie))
        db.commit()
        continue


    if poisk == 'продажа':
        nazvanie = input('введите название препарата').strip().lower()
        stroka = db.execute('SELECT * FROM sklad WHERE nazvanie = ?', (nazvanie,)).fetchone()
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
        continue


    if poisk == 'склад':
        summa = 0
        for stroka in db.execute('SELECT * FROM sklad',):
            print(f"{stroka[0]}: {stroka[1]}")
            summa += int(stroka[1])
        print('всего:', summa)
        continue
    print('нет такой команды')

db.close()
