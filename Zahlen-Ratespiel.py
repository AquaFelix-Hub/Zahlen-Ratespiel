import random

zahl = random.randint(1, 100)

print("Ich denke mir eine Zahl zwischen 1 und 100.")

while True:
    tipp = int(input("Rate die Zahl: "))

    if tipp < zahl:
        print("Zu niedrig!")
    elif tipp > zahl:
        print("Zu hoch!")
    else:
        print("Richtig! Du hast gewonnen!")
        break
    
