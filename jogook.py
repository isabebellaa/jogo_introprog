import random

pontuacao = 0
jogar = True


# FUNÇÃO PARA MOSTRAR OS PALPITES
def mostrar_palpites(lista):
    print("Seus palpites foram:", lista)


# FUNÇÃO PARA LER E VALIDAR O PALPITE (EVITA ERRO SE DIGITAR LETRA)
def ler_palpite(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida! Por favor, digite apenas números inteiros.")


while jogar:

    # MENU INICIAL
    print("\n       ACERTE O NÚMERO")
    print("1 - JOGAR")
    print("2 - SAIR")

    opcao = input("Escolha uma opção: ")

    # SE ESCOLHER JOGAR
    if opcao == "1":

        print("\nVamos começar!!!")
        print("Escolha a dificuldade:")

        print("1 - Fácil")
        print("Números de -10 até 10 - Para quem está começando!")

        print("2 - Médio")
        print("Números de -50 até 50 - Um desafio um pouco maior!")

        print("3 - Difícil")
        print("Números de -100 até 100 - Para quem gosta de desafios!")

        nivel = input("Digite sua escolha: ")

        # ESCOLHA DO NÍVEL
        while nivel not in ["1", "2", "3"]:
            print("Opção inválida!")
            nivel = input("Escolha 1, 2 ou 3: ")

        if nivel == "1":
            secret_num = random.randint(-10, 10)
        elif nivel == "2":
            secret_num = random.randint(-50, 50)
        elif nivel == "3":
            secret_num = random.randint(-100, 100)

        print("\nDica: estou pensando em um número!")
        print("Ele pode ser positivo ou negativo.")

        # USA A NOVA FUNÇÃO SEGURA
        palpite = ler_palpite("Digite o seu palpite: ")

        tentativas = 1
        palpites = [palpite]

        # REPETIÇÃO DAS TENTATIVAS
        while palpite != secret_num:

            if palpite < secret_num:
                print("Você errou! O número secreto é MAIOR.")
            else:
                print("Você errou! O número secreto é MENOR.")

            # USA A NOVA FUNÇÃO SEGURA NOVAMENTE
            palpite = ler_palpite("Tente novamente: ")
            palpites.append(palpite)
            tentativas += 1

        print("\nParabéns!!! Você acertou!")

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

        # PERGUNTAR SE DESEJA JOGAR NOVAMENTE (ACEITA 'n' OU 'N')
        continuar = input("\nDeseja jogar novamente? (s/n): ").strip().lower()

        while continuar not in ["s", "n"]:
            continuar = input("Resposta inválida! Digite 's' para sim ou 'n' para não: ").strip().lower()

        if continuar == "n":
            jogar = False

    # SE ESCOLHER SAIR
    elif opcao == "2":
        print("Até a próxima!!!")
        jogar = False

    # SE DIGITAR OUTRA OPÇÃO
    else:
        print("Opção inválida!")

print("\nPontuação final:", pontuacao)
print("Obrigado por jogar!")
