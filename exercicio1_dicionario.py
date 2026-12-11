agenda = {}

while True:
    cpf = input("Digite o CPF (ou 0 para encerrar): ")
    if cpf == "0":
        break

    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    telefone = input("Digite o telefone: ")

    agenda[cpf] = [nome, idade, telefone]

print("\n--- AGENDA ---")
for cpf, dados in agenda.items():
    print(f"seu cpf:{cpf}: nome:{dados[0]} idade:{dados[1]} telefone:{dados[2]}")
