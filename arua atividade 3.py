nome = input("Digite seu nome: ")

renda = input("Digite a sua renda: ")

gasto = input("Digite o seu gasto mensal: ")

coragem = input("Digite o seu nível de coragem(de 1 a 10): ")

if gasto > renda:
    print("Emergência financeira.")

else:
    gasto * 6

if coragem <= 4:
        print("Tesouro Direto.")

elif 4 <= coragem <= 7:
        print("Fundos Imobiliários.")

else:
        print("Ações Tecnológicas.")