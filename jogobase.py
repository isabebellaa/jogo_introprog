import random

pontuacao = 0
jogar = True

# FUNÇÃO PARA MOSTRAR OS PALPITES
def mostrar_palpites(lista):
    print("Seus palpites foram:", lista)


while jogar:

    # MENU INICIAL
    print("       ACERTE O NÚMERO")
    print("1 - JOGAR")
    print("2 - SAIR")

    opcao = input("Escolha uma opção: ")

    # SE ESCOLHER JOGAR
    if opcao == "1":

        print("Vamos começar!!!")
        print("Escolha a dificuldade:")

        print("1 - Fácil")
        print("Números de -10 até 10 - Para quem está começando!")

        print("2 - Médio")
        print("Números de -50 até 50 - Um desafio um pouco maior!")

        print("3 - Difícil")
        print("Números de -100 até 100 - Para quem gosta de desafios!")

        nivel = input("Digite sua escolha: ")

        # ESCOLHA DO NÍVEL
        while nivel != "1" and nivel != "2" and nivel != "3":
            print("Opção inválida!")
            nivel = input("Escolha 1, 2 ou 3: ")

        if nivel == "1":
            secret_num = random.randint(-10, 10)

        elif nivel == "2":
            secret_num = random.randint(-50, 50)

        elif nivel == "3":
            secret_num = random.randint(-100, 100)

        print("Dica: estou pensando em um número!")
        print("Ele pode ser positivo ou negativo.")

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

        # PONTUAÇÃO POR NÍVEL
        if nivel == "1":
            pontos = 10

        elif nivel == "2":
            pontos = 20

        elif nivel == "3":
            pontos = 30

        print("Você ganhou", pontos, "pontos!")

        pontuacao += pontos

        print("Sua pontuação total é:", pontuacao)
        print("Você acertou em", tentativas, "tentativas!")

        mostrar_palpites(palpites)

        # PERGUNTAR SE DESEJA JOGAR NOVAMENTE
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

print("Pontuação final:", pontuacao)
print("Obrigado por jogar!")
