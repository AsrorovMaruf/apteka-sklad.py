import sqlite3

db = sqlite3.connect('sklad.db')

def nayti(nazvanie):
    return db.execute('SELECT * FROM sklad WHERE nazvanie = ?', (nazvanie,)).fetchone()

def poisk_lekarstvo():
    nazvanie = input('введите название препарата').strip().lower()
    stroka = nayti(nazvanie)
    if stroka is not None:
        print(f"осталось: {stroka[1]}")
    else:
        print('нет такого препарата')

def pokazat_malo():
    for stroka in db.execute('SELECT * FROM sklad WHERE kolichestvo < 5'):
        print(f"{stroka[0]}: осталось {stroka[1]} пора заказывать")

def prihod():
    nazvanie = input('введите название препарата').strip().lower()
    while True:
        kolichestvo = input('введите количество:').strip()
        if kolichestvo.isdigit():
            break
        print('введите число цифрами')

    stroka = nayti(nazvanie)
    if stroka is None:
        db.execute('INSERT INTO sklad VALUES (?, ?)', (nazvanie, int(kolichestvo)))
    else:
        db.execute('UPDATE sklad SET kolichestvo = kolichestvo + ? where nazvanie = ?', (int(kolichestvo), nazvanie))
    db.commit()

def prodazha():
    nazvanie = input('введите название препарата').strip().lower()
    stroka = nayti(nazvanie)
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
            db.execute('UPDATE sklad SET kolichestvo = kolichestvo - ? WHERE nazvanie = ?',
                       (int(kolichestvo), nazvanie,))
    db.commit()


def pokazat_sklad():
    summa = 0
    for stroka in db.execute('SELECT * FROM sklad', ):
        print(f"{stroka[0]}: {stroka[1]}")
        summa += int(stroka[1])
    print('всего:', summa)


while True:
    komanda = input('поиск, мало, приход, продажа, склад, выход').strip().lower()
    if komanda == 'выход':
        break
    if komanda == 'мало':
        pokazat_malo()
        continue

    if komanda == 'поиск':
        poisk_lekarstvo()
        continue

    if komanda == 'приход':
        prihod()
        continue


    if komanda == 'продажа':
        prodazha()
        continue


    if komanda == 'склад':
        pokazat_sklad()
        continue
    print('нет такой команды')

db.close()
