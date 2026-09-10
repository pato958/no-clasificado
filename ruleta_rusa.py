import random

print("bienvenido a ruleta rusa")

lista = ["bala", "salvado"]
computadora = random.choice(lista)
wait=input("presiona enter para disparar")
if computadora == "bala":
    print("has muerto perdido")
if computadora == "salvado":
    print(" has sobrevivido")