saldo_inicial = 1000.0
checkpoint = saldo_inicial

print("Saldo inicial:", saldo_inicial)
print("Checkpoint:", checkpoint)
print("Mesma identidade?", checkpoint is saldo_inicial)

print("\n--- Validação do Auditor ---")

while True:
    nome = input("Digite o nome do auditor: ")
    
    if "*" in nome or "#" in nome:
        print("Nome inválido! Não use * ou #.")
    else:
        break

print("Auditor registrado:", nome)

print("\n--- Processamento das Transações ---")

for i in range(1, 5):
    valor = float(input(f"Digite a {i}ª transação: "))

    if valor > 500.0:
        print("Transação de alto valor!")

    if valor < 0 and saldo_inicial < abs(valor):
        print("Erro: saldo insuficiente. Transação ignorada.")
        continue  

    saldo_inicial += valor

print("\n--- Resultado Final ---")
print("Saldo final:", saldo_inicial)
print("Saldo final é o mesmo objeto que checkpoint?", saldo_inicial is checkpoint)
print("ID saldo final:", id(saldo_inicial))
print("ID checkpoint:", id(checkpoint))