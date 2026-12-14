
import random

pontuacao = 0
jogar = True
fase_secreta_jogada = False  # Controla se a fase secreta já foi oferecida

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

    return pontos

# Variável para saber se o jogador aceitou ir direto para a fase secreta
ir_para_secreta = False

# MENU INICIAL
print("      ACERTE O NÚMERO")
print("1 - JOGAR")
print("2 - SAIR")
opcao = input("Escolha uma opção: ")

# VALIDAÇÃO DO MENU INICIAL
while opcao != "1" and opcao != "2":
    print("Opção inválida!")
    opcao = input("Escolha 1 ou 2: ")

while jogar:

    # SE ESCOLHER JOGAR
    if opcao == "1":

        # Se NÃO veio do convite da fase secreta, mostra o menu normal
        if ir_para_secreta == False:
            print("Vamos lá!!!")
            print("Escolha a dificuldade:")

            print("1 - Fácil - 10 pontos")
            print("Números de -10 até 10 - Para quem está começando!")
            print()

            print("2 - Médio - 20 pontos")
            print("Números de -50 até 50 - Um desafio um pouco maior!")
            print()

            print("3 - Difícil - 30 pontos")
            print("Números de -100 até 100 - Para quem gosta de desafios!")

            nivel = input("Digite sua escolha: ")

            # VALIDAÇÃO DA ESCOLHA DO NÍVEL
            while nivel != "1" and nivel != "2" and nivel != "3":
                print("Opção inválida!")
                nivel = input("Escolha 1, 2 ou 3: ")

        # Se aceitou o convite, entra diretamente na fase secreta
        else:
            print("\n=== BEM-VINDO À FASE SECRETA (MESTRE) ===")
            print("Números de -500 até 500 - Boa sorte!")
            nivel = "4"
            ir_para_secreta = False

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

        # PROTEÇÃO CONTRA LETRAS NO PRIMEIRO PALPITE
        while True:
            try:
                palpite = int(input("Digite o seu palpite: "))
                break
            except ValueError:
                print("Digite apenas números inteiros!")

        tentativas = 1
        palpites = [palpite]

        # REPETIÇÃO DAS TENTATIVAS
        while palpite != secret_num:

            if palpite < secret_num:
                print("Você errou! O número secreto é MAIOR.")
            else:
                print("Você errou! O número secreto é MENOR.")

            # PROTEÇÃO CONTRA LETRAS NAS PRÓXIMAS TENTATIVAS
            while True:
                try:
                    palpite = int(input("Tente novamente: "))
                    break
                except ValueError:
                    print("Digite apenas números inteiros!")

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
        # Só oferece a fase secreta se tiver 80 pontos ou mais
        # e se o convite ainda não tiver sido oferecido.
        if pontuacao >= 80 and fase_secreta_jogada == False:

            print("\nPARABÉNS! Você atingiu os 80 pontos!")
            print("Você desbloqueou a fase secreta!")

            quer_secreta = input(
                "Deseja jogar a fase secreta? Ela vale 60 pontos! (s/n): "
            ).lower()

            # VALIDAÇÃO: PERMITE SOMENTE S OU N
            while quer_secreta != "s" and quer_secreta != "n":
                print("Opção inválida! Digite apenas s ou n.")
                quer_secreta = input(
                    "Deseja jogar a fase secreta? (s/n): "
                ).lower()

            # Marca que o convite já foi oferecido
            fase_secreta_jogada = True

            if quer_secreta == "s":
                ir_para_secreta = True

            else:
                continuar = input(
                    "Deseja jogar novamente? (s/n): "
                ).lower()

                # VALIDAÇÃO PARA CONTINUAR JOGANDO
                while continuar != "s" and continuar != "n":
                    print("Opção inválida! Digite apenas s ou n.")
                    continuar = input(
                        "Deseja jogar novamente? (s/n): "
                    ).lower()

                if continuar == "n":
                    jogar = False

        else:
            # PERGUNTAR SE DESEJA JOGAR NOVAMENTE
            continuar = input(
                "Deseja jogar novamente? (s/n): "
            ).lower()

            # VALIDAÇÃO PARA CONTINUAR JOGANDO
            while continuar != "s" and continuar != "n":
                print("Opção inválida! Digite apenas s ou n.")
                continuar = input(
                    "Deseja jogar novamente? (s/n): "
                ).lower()

            if continuar == "n":
                jogar = False

    # SE ESCOLHER SAIR
    elif opcao == "2":
        print("Até a próxima!!!")
        jogar = False

# FINALIZAÇÃO DO JOGO
print("Pontuação final:", pontuacao)
print("Obrigado por jogar!")
