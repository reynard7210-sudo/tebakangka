# tebak angka menggunakan 
# 1.while true
# 2. conditional
# 3. break & continue

import os,time,random

while True:
    print("tebak angka!")
    print("--Rule--")
    print("kurang! ketika angka terlalu sedikit dari target")
    print("kurang! ketika angka terlalu banyak dari target")
    print("--Rule--")
    print("1. Main")
    print("2. keluar")
    cois = int(input("= "))
    if cois == 1:
        print("Lets Play!")
        tebak = random.randint(1,10)
        while True:
            masuk = int(input("Tebak angkanya! ="))
            if masuk == tebak:
                print("yeee ketebak!")
                print("angka adalah =",tebak)
                break
            elif masuk < tebak:
                print("tambahin lagi")
            elif masuk > tebak:
                print("kurang lagi kocak")

    elif cois == 2:
        print("Papay❤️!")
        break
    else: 
        print("salah input!")
