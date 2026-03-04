nome = input("Digite o seu nome: ")

renda = float(input("Digite sua renda: "))

gasto = float(input("Digite o seu gasto mensal: "))

coragem = int(input("Digite o seu nível de coragem (1 a 10): "))

reserva_atual = float(input("Digite quanto você já tem guardado: "))


if gasto > renda:
    print("Emergência financeira!")

else:
    sobra = renda - gasto
    reserva_ideal = gasto * 6 
    falta =reserva_ideal - reserva_atual

if coragem < 4:
    print("Tesouro Direto.")

elif 4 <= coragem <= 7:
    print("Fundos imobiliarios.")

else:
    print("Ações de Tecnologia.")

print("Quantos anos você pretende investir?")