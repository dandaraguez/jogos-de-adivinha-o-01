import random

# Passo 1: Gerar número aleatório
numero_secreto = random.randint(1, 10)

# Passo 2: Explicar regras
print("Bem-vinda ao jogo: Adivinhe o Número!")
print("Você tem 3 tentativas para acertar o número entre 1 e 10.")

# Passo 3: Criar variáveis de controle
tentativas = 0
limite = 3
acertou = False

# Passo 4: Loop com limite
while tentativas < limite and not acertou:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Parabéns, você acertou em {tentativas} tentativa(s)!")
        acertou = True
    elif palpite < numero_secreto:
        print("O número é maior. Tente novamente.")
    else:
        print("O número é menor. Tente novamente.")

# Passo 5: Mensagem final se não acertar
if not acertou:
    print(f"Que pena! O número era {numero_secreto}.")
