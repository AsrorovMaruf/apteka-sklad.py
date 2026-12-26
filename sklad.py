from lekarstvo import Lekarstvo

try:
    with open("sklad.txt", "r", encoding="utf-8") as f:
        sklad = []
        for stroka in f:
            nazvanie, kolichestvo = stroka.strip().split(";")
            sklad.append(Lekarstvo(nazvanie, int(kolichestvo)))
except FileNotFoundError:
    sklad = [Lekarstvo("Аспирин", 3), Lekarstvo("Ибупрофен", 8)]

def vsego():
    summa = 0
    for l in sklad:
        summa += l.kolichestvo
    return summa

def nayti(nazvanie):
    for l in sklad:
        if l.nazvanie.lower() == nazvanie.lower():
            return l
    return None

def sohranit():
    with open("sklad.txt", "w", encoding="utf-8") as f:
        for l in sklad:
            f.write(f"{l.nazvanie};{l.kolichestvo}\n")

def chitat_zakazy():
    zakazy = []
    try:
        with open('zakaz.txt', 'r', encoding='utf-8') as f:
            for stroka in f:
                zakazy.append(stroka.strip().split(';'))
    except FileNotFoundError:
        pass  # заказов ещё не было
    return zakazy

def sohranit_zakazy(zakazy):
    with open('zakaz.txt', 'w', encoding='utf-8') as f:
        for z in zakazy:
            f.write(';'.join(z) + '\n')

while True:
    nazvanie= input('какое лекарство ищем или выход').strip()
    if nazvanie.lower() == 'выход':
        break

    if nazvanie.lower() == 'мало':
        for l in sklad:
             if l.malo():
                 print(l.opisanie(), 'пора заказывать')
        continue


    if nazvanie.lower() == "приход":
        tovar = input("Что привезли? ").strip()
        x = nayti(tovar)
        kolichestvo = input("Сколько упаковок? ").strip()

        if not kolichestvo.isdigit():
            print("Введите число цифрами")
        elif x is None:
            sklad.append(Lekarstvo(tovar, int(kolichestvo)))
            print("Добавлено новое лекарство")
        else:
            x.privezli(int(kolichestvo))
            print(x.opisanie())
        sohranit()
        continue
    if nazvanie.lower() == 'склад':
        for l in sklad:
            metka = ' - мало!' if l.malo() else ''
            print(l.opisanie() + metka)
        print('всего упаковок:', vsego())

        while True:
            tovar = input('что заказать? ( Enter - ничего )').strip()
            if tovar == '':
                break

            skolko = input('Сколько упаковок ? ').strip()
            if not skolko.isdigit():
                print('введите число цифрами')
                continue

            with open("zakaz.txt", "a", encoding="utf-8") as f:
                f.write(f'{tovar};{skolko}\n')
            print('добавлено в заказ')
        continue

    if nazvanie.lower() == 'принять':
        zakazy = chitat_zakazy()

        for nomer, z in enumerate(zakazy, 1):
            if len(z) == 2:
                print(nomer, z[0], z[1], 'шт.')

        vybor = input('Номер заказа (Enter - отмена): ').strip()

        if vybor.isdigit() and 1 <= int(vybor) <= len(zakazy):
            z = zakazy[int(vybor) - 1]  # vybor: КАКОЙ заказ

            if len(z) != 2:
                print('Этот заказ уже принят')
            else:
                x = nayti(z[0])

                if x is None:
                    sklad.append(Lekarstvo(z[0], int(z[1])))
                else:
                    x.privezli(int(z[1]))

                sohranit()
                z.append('принято')
                sohranit_zakazy(zakazy)
                print('Товар принят на склад')
        continue
    x = nayti(nazvanie)

    if x is None:
        otvet = input("Такого нет. Добавить? (да/нет) ").strip()
        if otvet.lower() == 'да':
            kolichestvo = input("Сколько упаковок? ").strip()
            if kolichestvo.isdigit():
                sklad.append(Lekarstvo(nazvanie, int(kolichestvo)))
                print("Добавлено")
                sohranit()
            else:
                print("Введите число цифрами")
    else:
        while True:  # переспрашиваем только количество
            otvet = input("Сколько продать? ").strip()
            if otvet.isdigit():
                break
            print("Введите число цифрами")

        x.prodali(int(otvet))
        print(x.opisanie())
        sohranit()

sohranit()
print("Пока!")


