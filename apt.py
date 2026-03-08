import random

while True:
    print("1 - Fácil")
    print("2 - Médio")
    print("3 - Difícil")
    print("4 - Sair")

    opcao = int(input("Escolha a dificuldade: "))

    if opcao == 1:
        sorteio_max = 10
        tentativas_max = 3
        print("Modo Fácil selecionado")

    elif opcao == 2:
        sorteio_max = 20
        tentativas_max = 3
        print("Modo Médio selecionado")

    elif opcao == 3:
        sorteio_max = 50
        tentativas_max = 3
        print("Modo Difícil selecionado")

    elif opcao == 4:
        print("Saindo do jogo...")
        break

    else:
        print("Opção inválida")
        continue

    numero = random.randint(0, sorteio_max)
    tentativas = 1

    while tentativas <= tentativas_max:
        chute = int(input(f"Digite seu chute (0 a {sorteio_max}): "))

        if chute == numero:
            print(" Parabéns! Você é o fodão!")
            break

        elif chute < numero:
            print("Dica: o número sorteado é MAIOR")

        else:
            print("Dica: o número sorteado é MENOR")

        tentativas += 1

    if tentativas > tentativas_max:
        print("Suas tentativas acabaram.")
        print("O número era:", numero)