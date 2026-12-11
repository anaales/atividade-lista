import random
compradores = []
while True:
    nome = input("digite o nome do comprador ou fim para sortear: ")
    if nome.lower() == "fim":
        break
    compradores.append(nome)
if len(compradores) > 0:
    ganhador = random.choice(compradores)
    print(f"o ganhador da rifa é: {ganhador}!")
else:
    print("nenhuma rifa foi vendida.")
