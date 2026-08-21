import random

lista=["cara","cruz"]

while True: 
    print("Bienvenido a  giro de moneda")
    computadora = random.choice(lista)
    jugador = input("Elige: cara o cruz? ").lower()
    wait= input("enter para lanzar")
    print("computadora:",computadora)
    print("Jugador:",jugador)
    if computadora == jugador:
        print("has ganado!")
    else:
        print("has perdido!")
    jugar_de_nuevo = input('Jugar de nuevo? (si/no):').lower()
    
    if jugar_de_nuevo != 'si':
           break
print('adios')
    