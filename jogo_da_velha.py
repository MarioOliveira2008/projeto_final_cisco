#Vai Importar a função randrange, que é usada para gerar números aleatórios
# O computador vai usár essa função para fazer jogadas aleatórias
from random import randrange



# Função para mostrar o tabuleiro

def mostrar_tabuleiro(tabuleiro):
    # Vai desenhar o tabuleiro com colunas e linhas
    print("+-------" * 3, "+", sep="")  # linha superior
    for linha in range(3):  # ira percorrer as 3 linhas
        print("|       " * 3, "|", sep="")  # linha vazia
        for coluna in range(3):  # percorre-ra as 3 colunas
            # mostra o conteúdo do quadrado (número, X ou O)
            print("|   " + str(tabuleiro[linha][coluna]) + "   ", end="")
        print("|")  # fecha a linha
        print("|       " * 3, "|", sep="")  # linha inferior
        print("+-------" * 3, "+", sep="")  # separador



# Função para realizar a jogada do player

def jogada_jogador(tabuleiro):
    while True:  # Ira repetir a jogada até o jogador fazer uma jogada que não seja valida
        move = input("Digite sua jogada (1-9): ")  # pede o número
        # vai verificar se o numero que foi digitado é um número de 1 a 9
        if move not in "123456789":
            print("Entrada inválida! Digite um número de 1 a 9.")
            continue  # volta para pedir de novo

        # vai converter o número em posição no tabuleiro 0–8
        move = int(move) - 1
        linha = move // 3  # divide por 3 para achar a linha
        coluna = move % 3  # resto da divisão é a coluna

        # vera se o campo ja esta ocupado
        if tabuleiro[linha][coluna] in ['X', 'O']:
            print("Campo ocupado! Tente outro.")
        else:
            # marca o bolinha do jogador na posição escolhida
            tabuleiro[linha][coluna] = 'O'
            break  # sai do loop, a jogada foi realizada



# Função das casas livres

def campos_livres(tabuleiro):
    livres = []  # Fara uma lista para armazenar as casas que estão livres
    for linha in range(3):
        for coluna in range(3):
            # se não tiver X nem bolinha e uma casa que esta livre
            if tabuleiro[linha][coluna] not in ['X', 'O']:
                livres.append((linha, coluna))  # adiciona à lista
    return livres  # retorna-ra todas as posições disponíveis



# Função que verifica-ra a vitoria

def venceu(tabuleiro, simbolo):
    # verifica todas as colunas e linhas
    for i in range(3):
        # all() verifica se todos os 3 quadados tem simbolos iguais
        if all(tabuleiro[i][j] == simbolo for j in range(3)) or \
           all(tabuleiro[j][i] == simbolo for j in range(3)):
            return True  # Vitoria foi encontrada

    # verifica os dois simbolos das duas diagonais
    if tabuleiro[0][0] == simbolo and tabuleiro[1][1] == simbolo and tabuleiro[2][2] == simbolo:
        return True
    if tabuleiro[0][2] == simbolo and tabuleiro[1][1] == simbolo and tabuleiro[2][0] == simbolo:
        return True

    return False 





def jogada_computador(tabuleiro):
    livres = campos_livres(tabuleiro)  # Seleciona os espaços livres no tabuleiro
    if livres:  # se ainda tiver espaços livres
        # sorteia um número aleatório entre 0 e o total de casas livres
        linha, coluna = livres[randrange(len(livres))]
        # coloca o “X” do computador
        tabuleiro[linha][coluna] = 'X'



# Inicio do jogo


# Cria o tabuleiro inicial:
# Cada posição começa com o número de 1–9
tabuleiro = [[3 * j + i + 1 for i in range(3)] for j in range(3)]

# O computador começa jogando no quadrado do meio
tabuleiro[1][1] = 'X'

# Define a vez do jogador apos o computador 
turno_jogador = True



# Loop do jogo
while True:
    # atualiza o tabuleiro a cada rodada
    mostrar_tabuleiro(tabuleiro)
    
    #  vez do jogador
    if turno_jogador:
        jogada_jogador(tabuleiro)  # jogador escolhe a posição onde vai jogar
        if venceu(tabuleiro, 'O'):  # verifica se o jogador ganhou ou não
            mostrar_tabuleiro(tabuleiro)
            print("Você venceu! Parabéns!")
            break  # sai do loop principal
    
    # vez do computador
    else:
        jogada_computador(tabuleiro)  # computador faz jogada aleatória
        if venceu(tabuleiro, 'X'):  # verifica se o computador ganhou
            mostrar_tabuleiro(tabuleiro)
            print("O computador venceu!")
            break  # fim do jogo

    #verifica se o tabuleiro está cheio 
    if not campos_livres(tabuleiro):
        mostrar_tabuleiro(tabuleiro)
        print("Empate!")
        break  # ninguém venceu

    # troca de turno (jogador ↔ computador)
    turno_jogador = not turno_jogador

# Fim de jogo
print("Fim de jogo! Obrigado por jogar.")