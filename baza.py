import sqlite3

db = sqlite3.connect('sklad.db')
db.execute('CREATE TABLE IF NOT EXISTS sklad (nazvanie TEXT, kolichestvo INTEGER)')
nazvanie = input('назввание препарата').strip().lower()
while True:  # переспрашиваем только количество
    kolichestvo = input("количество препарата? ").strip()
    if kolichestvo.isdigit():
        break
    print("Введите число цифрами")
db.execute('INSERT INTO sklad VALUES (?, ?)', (nazvanie, int(kolichestvo) ))
db.commit()
db.close()