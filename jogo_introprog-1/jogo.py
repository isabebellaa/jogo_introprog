import random

pontuacao = 0
jogar = True
fase_secreta_jogada = False  # Controla se a fase secreta já foi oferecida

# MENU INICIAL
print("      ACERTE O NÚMERO")
print("1 - JOGAR")
print("2 - SAIR")
opcao = input("Escolha uma opção: ")

# FUNÇÃO PARA MOSTRAR OS PALPITES
def mostrar_palpites(lista):
    print("Seus palpites foram:", lista)

# FUNÇÃO PARA CALCULAR OS PONTOS E O BÔNUS
def calcular_pontos(nivel, tentativas):
    if nivel == "1":
        pontos = 10
    elif nivel == "2":
        pontos = 20
    elif nivel == "3":
        pontos = 30
    elif nivel == "4":
        pontos = 60

    # BÔNUS SE ACERTAR RÁPIDO
    if tentativas == 1:
        print("Bônus! Você acertou de primeira e ganhou +20 pontos!")
        pontos = pontos + 20
    elif tentativas <= 3:
        print("Bônus! Você acertou rápido e ganhou +10 pontos!")
        pontos = pontos + 10

    return pontos  # Devolve os pontos calculados para a variável lá de baixo

# Variável para saber se o jogador aceitou ir direto para a fase secreta
ir_para_secreta = False

while jogar:

    # SE ESCOLHER JOGAR
    if opcao == "1":

        # Se ele NÃO veio do convite da fase secreta, mostra o menu normal
        if ir_para_secreta == False:
            print("Vamos lá!!!")
            print("Escolha a dificuldade:")

            print("1 - Fácil")
            print("Números de -10 até 10 - Para quem está começando!")

            print("2 - Médio")
            print("Números de -50 até 50 - Um desafio um pouco maior!")

            print("3 - Difícil")
            print("Números de -100 até 100 - Para quem gosta de desafios!")

            nivel = input("Digite sua escolha: ")

            # ESCOLHA DO NÍVEL (Voltou a ser simples, só 1, 2 ou 3!)
            while nivel != "1" and nivel != "2" and nivel != "3":
                print("Opção inválida!")
                nivel = input("Escolha 1, 2 ou 3: ")

        # Se ele aceitou o convite da fase secreta, o nível já vira "4" automaticamente
        else:
            print("\n=== BEM-VINDO À FASE SECRETA (MESTRE) ===")
            print("Números de -500 até 500 - Boa sorte!")
            nivel = "4"
            ir_para_secreta = False  # Reseta para voltar ao normal depois

        # SORTEIO DO NÚMERO SECRETO
        if nivel == "1":
            secret_num = random.randint(-10, 10)
        elif nivel == "2":
            secret_num = random.randint(-50, 50)
        elif nivel == "3":
            secret_num = random.randint(-100, 100)
        elif nivel == "4":
            secret_num = random.randint(-500, 500)

        print("--------------------------------------------")
        print("Dica: estou pensando em um número!")
        print("Ele pode ser positivo ou negativo.")
        print("--------------------------------------------")

        palpite = int(input("Digite o seu palpite: "))

        tentativas = 1
        palpites = [palpite]

        # REPETIÇÃO DAS TENTATIVAS
        while palpite != secret_num:

            if palpite < secret_num:
                print("Você errou! O número secreto é MAIOR.")
            else:
                print("Você errou! O número secreto é MENOR.")

            palpite = int(input("Tente novamente: "))
            palpites.append(palpite)
            tentativas += 1

        print("Parabéns!!! Você acertou!")
        print("--------------------------------------------")
        print("O número secreto era:", secret_num)
        print("--------------------------------------------")

        # PONTUAÇÃO POR NÍVEL
        pontos = calcular_pontos(nivel, tentativas)

        print("Você ganhou", pontos, "pontos!")

        pontuacao += pontos

        print("--------------------------------------------")

        print("Sua pontuação total é:", pontuacao)
        print("--------------------------------------------")
        print("Você acertou em", tentativas, "tentativas!")

        mostrar_palpites(palpites)

        # CONVITE PARA A FASE SECRETA QUANDO ATINGIR 80 PONTOS
        if pontuacao >= 80 and fase_secreta_jogada == False:
            print("\nPARABÉNS! Você atingiu os 80 pontos!")
            quer_secreta = input("Deseja jogar a fase secreta? (s/n): ")
            fase_secreta_jogada = True  # Marca que já fizemos o convite

            if quer_secreta == "s":
                ir_para_secreta = True  # Faz o próximo loop ir direto para a fase 4
            else:
                continuar = input("Deseja jogar novamente? (s/n): ")
                if continuar == "n":
                    jogar = False
        else:
            # PERGUNTAR SE DESEJA JOGAR NOVAMENTE (Fluxo normal)
            continuar = input("Deseja jogar novamente? (s/n): ")
            if continuar == "n":
                jogar = False

    # SE ESCOLHER SAIR
    elif opcao == "2":
        print("Até a próxima!!!")
        jogar = False

    # SE DIGITAR OUTRA OPÇÃO
    else:
        print("Opção inválida!")
        jogar = False

print("Pontuação final:", pontuacao)
print("Obrigado por jogar!")