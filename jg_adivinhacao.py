import random

print("============================================")
print("***** Bem vindo ao jogo de Adivinhação *****")
print("Chute um número de 0 a 50 e veja se acertou!")           #definição de limite
print("===========================================\n")

numero_secreto = random.randint(0, 50)                      #definição de limite
jogadas = 1

while(jogadas <= 5):
    print("Tentativa: ",jogadas)
    chute_str = input("Digite seu número: ")
    chute = int(chute_str)

    if(chute > 50):                                             #definição de limite
        print("Tente novamente, mas com um número menor que 50\n")
    else:
        print("Você digitou o número ", chute," será que acertou: \n\n")

        if (numero_secreto == chute):
            print("Parabéns você acertou!\n")
            jogadas = 6
        else:
            print("Você errou! tente novamente.\n")
            jogadas = jogadas + 1

print("Fim do jogo de adivinhação.")
