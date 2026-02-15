#Boas vindas, para a abertura do programa.
print("=========================================")
print("Seja bem vindo(a) ao sistema RealStaTech!")
print("=========================================")
print("Bem vindo ao sistema da R.M Imobiliárias! Deseja fazer o orçamendo de qual tipo de locação?")

import csv
import os
#Importação de duas bibliotecas. Uma para gerar o arquivo .csv e outra para usar um comando OS, para localizar o arquivo .csv gerado

def apartamento():
    v_aluguel = 700.00
    while True:
        quartos = input("O local tem 1 ou 2 quartos?: ")
        if quartos == "1":
            v_aluguel = v_aluguel
            garagem(v_aluguel)
            break
        elif quartos =="2":
            v_aluguel = v_aluguel + 200.00
            garagem(v_aluguel)
            break
        else:
            print("Comando inválido, tente de novo")

def casa():
    v_aluguel = 900.00
    while True:
        quartos = input("O local tem 1 ou 2 quartos?: ")
        if quartos == "1":
            v_aluguel = v_aluguel
            garagem_c(v_aluguel)
            break
        elif quartos =="2":
            v_aluguel = v_aluguel + 250.00
            garagem_c(v_aluguel)
            break
        else:
            print("Comando inválido, tente de novo")

def estudio():
    v_aluguel = 1200.00
    while True:
        try: vagas = int(input("Quantas vagas de garagem precisa?: "))
        except ValueError:
            print("Isso não é um número, tente de novo.")
        else:
            if vagas == 0:
                v_aluguel = v_aluguel
                contrato(v_aluguel)
                break
            elif vagas == 1 or vagas == 2:
                v_aluguel = v_aluguel + 250.00
                contrato(v_aluguel)
                break
            elif vagas > 2:
                v_aluguel = v_aluguel + 250.00 + 60 * (vagas-2)
                contrato(v_aluguel)
                break
            else:
                print("Comando inválido, tente de novo")

#Essas três primeiras funções são os três tipos de locação que a empresa oferece

def menu():
    while True:
        print("1 - Apartamento;")
        print("2 - Casa;")
        print("3 - Estúdio;")
        print("0 - Sair")
        menu = input("Selecione o tipo de moradia: ")
        if menu=="0":
            break
        elif menu=="1":
            apartamento()
            break
        elif menu=="2":
            casa()
            break
        elif menu=="3":
            estudio()
            break
        else:
            print("Valor não encontrado. Tente de novo.")

#Função para levar ao menu, após finalizar as cotações

def filho(v_aluguel):
    while True:
        filho = input("Tem filhos/as? S/N: ").lower()
        if filho == "s":
            v_aluguel = v_aluguel
            contrato(v_aluguel)
            break
        elif filho == "n":
            v_aluguel = v_aluguel * 0.95
            contrato(v_aluguel)
            break
        else:
            print("Comando inválido, tente de novo.")

def garagem(v_aluguel):
    while True:
        gar = input("Quer vaga de garagem? S/N: ").lower()
        if gar == "s":
            v_aluguel = v_aluguel + 300.00
            filho(v_aluguel)
            break
        elif gar == "n":
            v_aluguel = v_aluguel
            filho(v_aluguel)
            break
        else:
            print("Comando inválido, tente de novo.")

def garagem_c(v_aluguel):
    while True:
        gar = input("Quer vaga de garagem? S/N: ").lower()
        if gar == "s":
            v_aluguel = v_aluguel + 300.00
            contrato(v_aluguel)
            break
        elif gar == "n":
            v_aluguel = v_aluguel
            contrato(v_aluguel)
            break
        else:
            print("Comando inválido, tente de novo.")

#Funções que cotam os aditivos de garagem, e desconto para quem não tem filho no apartamento

def contrato(v_aluguel):
    while True:
        try:  parcelas = int(input("Vai parcelar o contrato em quantas parcelas? De 1 até 5: "))
        except ValueError:
            print("Isso não é um número, tente de novo.")
        else:
            if parcelas > 5 or parcelas < 0:
                print("Total inválido. Por favor, digite um valor entre 1 e 5")
            elif parcelas >= 1 and parcelas <= 5:
                v_aluguel = v_aluguel + 2000.00/parcelas
                aluguel(v_aluguel, parcelas)
                break
            else:
                print("Valor inválido. Tente novamente.")
        
#Função para calcular as parcelas do contrato de acordo com os planos oferecidos

def aluguel(v_aluguel, parcelas):
    v_posterior = v_aluguel - 2000.00/parcelas
    print(f"O valor do aluguel das {parcelas} primeiras parcelas será de {v_aluguel}, e depois será de {v_posterior}")
    while True:
        arquivo = input("Deseja emitir uma planilha de um ano de aluguel? S/N ").upper()
        if arquivo == "S":
            tabela(v_posterior, v_aluguel, parcelas)
            break
        elif arquivo == "N":
            while True:
                retornar = input ("Deseja voltar ao menu principa? S/N ").upper()
                if retornar == "N":
                    break
                elif retornar == "S":
                    menu()
                    break
                else:
                    print("Comando inválido, tente de novo.")
        else:
            print("Comando inválido, tente de novo.")

#Função que mostra os valores finais do aluguel, com e sem a parte referente ao contrato.

def tabela(v_posterior, v_aluguel, parcelas):
    with open("TABELA_DE_ALUGUEL_12_MESES.csv", "w", newline='') as tabela_aluguel:
        linha = csv.writer(tabela_aluguel)
        linha.writerow (["Mês", "Valor do Aluguel"])
        mes = 1
        while mes < 13:
            while parcelas > 0:
                with open("TABELA_DE_ALUGUEL_12_MESES.csv", "a", newline='') as tabela_adicao:
                    parcelames = csv.writer(tabela_adicao)
                    parcelames.writerow([mes, v_aluguel])
                mes = mes + 1
                parcelas = parcelas - 1
            with open("TABELA_DE_ALUGUEL_12_MESES.csv", "a", newline='') as tabela_adicao:
                parcelames = csv.writer(tabela_adicao)
                parcelames.writerow([mes, v_posterior])
            mes = mes +1
        print("Tabela gerada!")
        print(os.getcwd())
        while True:
            retornar = input ("Deseja voltar ao menu principa? S/N ").upper()
            if retornar == "N":
                break
            elif retornar == "S":
                menu()
                break
            else:
                print("Comando inválido, tente de novo.")

#Função que cria a tabela de aluguel de 12 meses, levando em consideração o 

v_aluguel = 0.00

parcelas = 1

menu()

#Esses comandos finais são para criar as variáveis globais e iniciar o programa.
