import random
import turtle

def drawSquare():
    MAX_SIZE = 400
    size = random.randint(1, MAX_SIZE)
    turtle.setx(random.random(0, MAX_SIZE))
    turtle.sety(random.random(0, MAX_SIZE))

def drawTriangle():
    MAX_SIZE = 400
    size = random.randint(1, MAX_SIZE)
    turtle.setx(random.random(0, MAX_SIZE))
    turtle.sety(random.random(0, MAX_SIZE))

def drawCircle():
    MAX_SIZE = 400
    size = random.randint(1, MAX_SIZE)
    turtle.setx(random.random(0, MAX_SIZE))
    turtle.sety(random.random(0, MAX_SIZE))

n = 0

while n < 0 and n > 9:
    print("[+] Saisir un nombre entier entre 0 - 9: ")
    if n < 0 and n > 9:
        print(f"[!] {n} est invalide [!]")

for i in n:
    form = random.randint(0, 2)

    if form == 0:
        drawCircle()
    elif form == 1:
        drawSquare()
    else:
        drawTriangle()
