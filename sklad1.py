class Lekarstvo:
    def __init__(self, nazvanie, kolichestvo):
        self.nazvanie = nazvanie
        self.kolichestvo = kolichestvo

    def malo(self):
        return self.kolichestvo < 5

    def opisanie(self):
        return f' {self.nazvanie} : осталось {self.kolichestvo }'

    def privezli(self, skolko):
        self.kolichestvo += skolko


    def prodali(self, skolko):
        if skolko > self.kolichestvo:
            print('столько нет ')
        else:
            self.kolichestvo -= skolko


try:
    with open("sklad.txt", "r", encoding="utf-8") as f:
        sklad = []
        for stroka in f:
            nazvanie, kolichestvo = stroka.strip().split(";")
            sklad.append(Lekarstvo(nazvanie, int(kolichestvo)))
except FileNotFoundError:
    sklad = [Lekarstvo("Аспирин", 3), Lekarstvo("Ибупрофен", 8)]

def nayti(nazvanie):
    for l in sklad:
        if l.nazvanie.lower() == nazvanie.lower():
            return l
    return None

def sohranit():
    with open("sklad.txt", "w", encoding="utf-8") as f:
        for l in sklad:
            f.write(f"{l.nazvanie};{l.kolichestvo}\n")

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
