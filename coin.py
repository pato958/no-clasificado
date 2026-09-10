import random

list=["heads","tails"]

while True: 
    print("Welcome to coin, english version")
    computadora = random.choice(list)
    jugador = input("Choice: heads or tails? ").lower()
    wait= input("enter to flip")
    print("computer:",computadora)
    print("Player:",jugador)
    if computadora == jugador:
        print("You won!")
    else:
        print("You lost!")
    jugar_de_nuevo = input('Play again? (yes/no):').lower()
    
    if jugar_de_nuevo != 'yes':
           break
print('Goodbye')