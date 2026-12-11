def calcula_area_circulo(r):
    return r*r*3.14
def calcula_area_triangulo(b,h):
    return b*h/2
def calcula_area_retangulo(b,h):
    return b*h

print("calculo das areas de figura geometricas")
print("1-circulo")
print("2-triangulo")
print("3-retangulo")
opcao = int(input("escolha a area "))

if opcao == 1:
    raio = float(input("insira o raio"))
    print(calcula_area_circulo(raio))
elif opcao == 2:
    base = float(input("insira base"))
    altura = float(input("insira altura"))
    print(calcula_area_triangulo(base,altura))
elif opcao == 3:
    base = float(input("insira base"))
    altura = float(input("insira altura"))
    print(calcula_area_retangulo(base,altura))
else:
    print("opcao invalida")

#2
def encontrar_maior(*args):
  if not args:
    return None
  return max(args)


numeros = []

while True:
  entrada = input("Digite um número (ou 0 para sair): ")
  if entrada == "0":
    break
  numeros.append(float(entrada))

maior_numero = encontrar_maior(*numeros)

if maior_numero is not None:
  print(f"O maior número digitado foi: {maior_numero}")
else:
  print("Nenhum número foi digitado.")



numeros = []

while True:
  entrada = input("Digite um número (ou 0 para sair): ")
  if entrada == "0":
    break
  numeros.append(float(entrada))

maior_numero = encontrar_maior(*numeros)

if maior_numero is not None:
  print(f"O maior número digitado foi: {maior_numero}")
else:
  print("Nenhum número foi digitado.")

def encontrar_maior(numeros):
    while True:
        numero = input("digite numeros (ou digite 0 para sair): ")
        if numero == "0":
         break
        maior = numeros = [0]
    for numero in numeros:
        if numero > maior:
            maior = numero
    return maior
resultado = encontrar_maior
print(f"O maior número é: {resultado}")



