import pygame

TAMANHO = 40

mapa = [
    "################################",
    "#..............................#",
    "#..............................#",
    "#....######....................#",
    "#..............................#",
    "#.................######.......#",
    "#..............................#",
    "#..............................#",
    "#......######..................#",
    "#..............................#",
    "#..............................#",
    "################################"
]


# =========================
# DESENHAR MAPA
# =========================

def desenhar(tela):

    # Fundo
    tela.fill((8, 11, 14))

    # Piso
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):

            x = coluna * TAMANHO
            y = linha * TAMANHO

            if mapa[linha][coluna] == ".":

                # Piso principal
                pygame.draw.rect(
                    tela,
                    (14, 18, 21),
                    (
                        x,
                        y,
                        TAMANHO,
                        TAMANHO
                    )
                )

                # Pequenas linhas do piso
                pygame.draw.line(
                    tela,
                    (18, 23, 27),
                    (x, y),
                    (x + TAMANHO, y)
                )

                pygame.draw.line(
                    tela,
                    (18, 23, 27),
                    (x, y),
                    (x, y + TAMANHO)
                )

            else:

                # =========================
                # PAREDE
                # =========================

                pygame.draw.rect(
                    tela,
                    (35, 40, 44),
                    (
                        x,
                        y,
                        TAMANHO,
                        TAMANHO
                    )
                )

                # Parte interna
                pygame.draw.rect(
                    tela,
                    (24, 28, 32),
                    (
                        x + 3,
                        y + 3,
                        TAMANHO - 6,
                        TAMANHO - 6
                    )
                )

                # Borda superior
                pygame.draw.line(
                    tela,
                    (55, 62, 67),
                    (x + 2, y + 2),
                    (x + TAMANHO - 2, y + 2),
                    2
                )

                # Borda esquerda
                pygame.draw.line(
                    tela,
                    (48, 55, 60),
                    (x + 2, y + 2),
                    (x + 2, y + TAMANHO - 2),
                    2
                )


# =========================
# COLISÃO COM PAREDES
# =========================

def eh_parede(x, y):

    coluna = int(x // TAMANHO)
    linha = int(y // TAMANHO)

    if linha < 0 or linha >= len(mapa):
        return True

    if coluna < 0 or coluna >= len(mapa[0]):
        return True

    return mapa[linha][coluna] == "#"