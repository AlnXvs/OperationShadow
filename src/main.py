import pygame
import sys
import numpy as np

from player import Player
from guard import Guard
from map import desenhar


pygame.init()
pygame.mixer.init()

LARGURA = 1280
ALTURA = 720

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Operation Shadow")

clock = pygame.time.Clock()

fonte_titulo = pygame.font.SysFont("Arial", 60, bold=True)
fonte_texto = pygame.font.SysFont("Arial", 28)
fonte_hud = pygame.font.SysFont("Arial", 20, bold=True)
fonte_alerta = pygame.font.SysFont("Arial", 42, bold=True)


# =========================
# SONS
# =========================

def criar_som(frequencia, duracao, volume=0.3):

    taxa = 44100

    tempo = np.linspace(
        0,
        duracao,
        int(taxa * duracao),
        False
    )

    onda = np.sin(
        2 * np.pi * frequencia * tempo
    )

    onda *= volume

    audio = np.int16(
        onda * 32767
    )

    audio = np.column_stack((audio, audio))

    return pygame.sndarray.make_sound(audio)


som_alerta = criar_som(700, 0.15, 0.4)
som_vitoria = criar_som(900, 0.35, 0.4)
som_derrota = criar_som(180, 0.5, 0.4)


# =========================
# GUARDAS
# =========================

def criar_guardas():

    guardas = [
        Guard(),
        Guard(),
        Guard()
    ]

    guardas[0].x = 300
    guardas[0].y = 200

    guardas[1].x = 700
    guardas[1].y = 300

    guardas[2].x = 900
    guardas[2].y = 150

    guardas[1].direcao_x = -1
    guardas[2].direcao_x = 1

    return guardas


player = Player()
guardas = criar_guardas()


# =========================
# OBJETIVO / EXTRAÇÃO
# =========================

objetivo_x = 1000
objetivo_y = 100
objetivo_tamanho = 32

tempo_objetivo = 0
# =========================
# ESTADO
# =========================

estado = "menu"

tempo_alerta = 0

alerta_tocado = False
vitoria_tocada = False
derrota_tocada = False


# =========================
# ILUMINAÇÃO
# =========================

def aplicar_iluminacao(tela):

    sombra = pygame.Surface(
        (LARGURA, ALTURA),
        pygame.SRCALPHA
    )

    sombra.fill((0, 0, 0, 150))

    centro_x = int(player.x + player.largura / 2)
    centro_y = int(player.y + player.altura / 2)

    # Área principal de visão
    pygame.draw.circle(
        sombra,
        (0, 0, 0, 0),
        (centro_x, centro_y),
        190
    )

    # Área externa mais escura
    pygame.draw.circle(
        sombra,
        (0, 0, 0, 70),
        (centro_x, centro_y),
        120
    )

    tela.blit(sombra, (0, 0))


# =========================
# LOOP PRINCIPAL
# =========================

while True:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:

            if estado == "menu":

                if evento.key == pygame.K_RETURN:

                    player = Player()
                    guardas = criar_guardas()

                    tempo_alerta = 0
                    alerta_tocado = False
                    vitoria_tocada = False
                    derrota_tocada = False

                    estado = "jogo"

                elif evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

            elif estado == "derrota":

                if evento.key == pygame.K_RETURN:

                    player = Player()
                    guardas = criar_guardas()

                    tempo_alerta = 0
                    alerta_tocado = False
                    derrota_tocada = False

                    estado = "menu"

                elif evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

            elif estado == "vitoria":

                if evento.key == pygame.K_RETURN:

                    player = Player()
                    guardas = criar_guardas()

                    tempo_alerta = 0
                    alerta_tocado = False
                    vitoria_tocada = False

                    estado = "menu"

                elif evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

    # =========================
    # MENU PRINCIPAL
    # =========================

    if estado == "menu":

        # Fundo
        tela.fill((6, 9, 12))

        # Faixas decorativas
        pygame.draw.rect(
            tela,
            (0, 180, 70),
            (0, 0, LARGURA, 4)
        )

        pygame.draw.rect(
            tela,
            (0, 180, 70),
            (0, ALTURA - 4, LARGURA, 4)
        )

        # Título
        titulo = fonte_titulo.render(
            "OPERATION SHADOW",
            True,
            (0, 255, 100)
        )

        tela.blit(
            titulo,
            (
                LARGURA // 2 -
                titulo.get_width() // 2,
                110
            )
        )

        # Subtítulo
        subtitulo = fonte_hud.render(
            "INFILTRACAO // OPERACAO NOTURNA",
            True,
            (130, 150, 150)
        )

        tela.blit(
            subtitulo,
            (
                LARGURA // 2 -
                subtitulo.get_width() // 2,
                180
            )
        )

        # Caixa principal
        painel = pygame.Surface(
            (600, 280),
            pygame.SRCALPHA
        )

        painel.fill(
            (15, 20, 24, 230)
        )

        pygame.draw.rect(
            painel,
            (45, 60, 65),
            painel.get_rect(),
            2
        )

        tela.blit(
            painel,
            (340, 230)
        )

        # Jogar
        jogar = fonte_texto.render(
            "[ ENTER ]  INICIAR MISSAO",
            True,
            (255, 255, 255)
        )

        tela.blit(
            jogar,
            (
                LARGURA // 2 -
                jogar.get_width() // 2,
                265
            )
        )

        # Controles
        controles = fonte_hud.render(
            "CONTROLES",
            True,
            (255, 220, 0)
        )

        tela.blit(
            controles,
            (
                LARGURA // 2 -
                controles.get_width() // 2,
                330
            )
        )

        andar = fonte_hud.render(
            "W A S D   -   MOVIMENTAR",
            True,
            (210, 210, 210)
        )

        tela.blit(
            andar,
            (
                LARGURA // 2 -
                andar.get_width() // 2,
                365
            )
        )

        objetivo_menu = fonte_hud.render(
            "ALCANCE O PONTO DE EXTRACAO",
            True,
            (210, 210, 210)
        )

        tela.blit(
            objetivo_menu,
            (
                LARGURA // 2 -
                objetivo_menu.get_width() // 2,
                400
            )
        )

        # Sair
        sair = fonte_hud.render(
            "[ ESC ]  SAIR",
            True,
            (130, 130, 130)
        )

        tela.blit(
            sair,
            (
                LARGURA // 2 -
                sair.get_width() // 2,
                455
            )
        )

        # Informação inferior
        status = fonte_hud.render(
            "STATUS: READY",
            True,
            (0, 180, 70)
        )

        tela.blit(
            status,
            (25, ALTURA - 35)
        )# =========================
    # JOGO
    # =========================

    elif estado == "jogo":

        tela.fill((40, 40, 40))

        desenhar(tela)

        # =========================
        # HUD
        # =========================

        hud = pygame.Surface(
            (LARGURA, 55),
            pygame.SRCALPHA
        )

        hud.fill((0, 0, 0, 190))

        tela.blit(hud, (0, 0))

        texto_missao = fonte_hud.render(
            "MISSAO: OPERATION SHADOW",
            True,
            (0, 255, 100)
        )

        texto_objetivo = fonte_hud.render(
            "OBJETIVO: ALCANCE A EXTRACAO",
            True,
            (255, 220, 0)
        )

        texto_controle = fonte_hud.render(
            "WASD",
            True,
            (220, 220, 220)
        )

        tela.blit(texto_missao, (25, 17))
        tela.blit(texto_objetivo, (430, 17))
        tela.blit(texto_controle, (1150, 17))

        # =========================
        # OBJETIVO / EXTRAÇÃO
        # =========================

        tempo_objetivo += 1

        # Carrega o sprite uma única vez
        if "sprite_extracao" not in globals():
            sprite_extracao = pygame.image.load(
                "assets/images/objects/extraction.png"
            ).convert_alpha()

            sprite_extracao = pygame.transform.scale(
                sprite_extracao,
                (64, 64)
            )

        # Pequeno efeito de pulsação
        escala = 64 + int(
            4 * abs(
                pygame.math.Vector2(1, 0)
                .rotate(tempo_objetivo * 3)
                .x
            )
        )

        sprite_atual = pygame.transform.scale(
            sprite_extracao,
            (escala, escala)
        )

        tela.blit(
            sprite_atual,
            (
                objetivo_x + objetivo_tamanho // 2 - escala // 2,
                objetivo_y + objetivo_tamanho // 2 - escala // 2
            )
        )

        # Texto
        texto_extracao = fonte_texto.render(
            "EXTRACAO",
            True,
            (255, 220, 0)
        )

        tela.blit(
            texto_extracao,
            (
                objetivo_x +
                objetivo_tamanho // 2 -
                texto_extracao.get_width() // 2,

                objetivo_y + 48
            )
        )
        # =========================
        # JOGADOR
        # =========================

        player.mover()


        # =========================
        # GUARDAS
        # =========================

        detectado = False

        for guard in guardas:

            guard.mover()

            if guard.detectar(player):

                detectado = True

            guard.desenhar(tela)


        # =========================
        # ILUMINAÇÃO
        # =========================

        aplicar_iluminacao(tela)


        # =========================
        # ALERTA
        # =========================

        if detectado:

            tempo_alerta += 1

            if not alerta_tocado:

                som_alerta.play()
                alerta_tocado = True

            alerta_surface = pygame.Surface(
                (LARGURA, ALTURA),
                pygame.SRCALPHA
            )

            alerta_surface.fill(
                (255, 0, 0, 35)
            )

            tela.blit(
                alerta_surface,
                (0, 0)
            )

            alerta = fonte_alerta.render(
                "! DETECTADO !",
                True,
                (255, 40, 40)
            )

            tela.blit(
                alerta,
                (
                    LARGURA // 2 - alerta.get_width() // 2,
                    70
                )
            )

            if tempo_alerta >= 30:

                if not derrota_tocada:

                    som_derrota.play()
                    derrota_tocada = True

                estado = "derrota"

        else:

            tempo_alerta = 0
            alerta_tocado = False


        # =========================
        # JOGADOR
        # =========================

        player.desenhar(tela)


        # =========================
        # VITÓRIA
        # =========================

        distancia_x = abs(
            player.x - objetivo_x
        )

        distancia_y = abs(
            player.y - objetivo_y
        )

        if distancia_x < 40 and distancia_y < 40:

            if not vitoria_tocada:

                som_vitoria.play()
                vitoria_tocada = True

            estado = "vitoria"


    # =========================
    # DERROTA
    # =========================

    elif estado == "derrota":

        tela.fill((80, 0, 0))

        titulo = fonte_titulo.render(
            "VOCE FOI DETECTADO!",
            True,
            (255, 255, 255)
        )

        mensagem = fonte_texto.render(
            "A missao falhou.",
            True,
            (255, 255, 255)
        )

        reiniciar = fonte_texto.render(
            "ENTER - Voltar ao menu",
            True,
            (255, 255, 255)
        )

        sair = fonte_texto.render(
            "ESC - Sair",
            True,
            (255, 255, 255)
        )

        tela.blit(titulo, (300, 250))
        tela.blit(mensagem, (500, 330))
        tela.blit(reiniciar, (430, 390))
        tela.blit(sair, (500, 440))


    # =========================
    # VITÓRIA
    # =========================

    elif estado == "vitoria":

        tela.fill((0, 70, 0))

        titulo = fonte_titulo.render(
            "MISSAO CONCLUIDA!",
            True,
            (255, 255, 255)
        )

        mensagem = fonte_texto.render(
            "Objetivo alcancado com sucesso!",
            True,
            (255, 255, 255)
        )

        jogar_novamente = fonte_texto.render(
            "ENTER - Jogar novamente",
            True,
            (255, 255, 255)
        )

        sair = fonte_texto.render(
            "ESC - Sair",
            True,
            (255, 255, 255)
        )

        tela.blit(titulo, (300, 230))
        tela.blit(mensagem, (420, 320))
        tela.blit(jogar_novamente, (400, 390))
        tela.blit(sair, (500, 440))


    pygame.display.flip()
import sys
import numpy as np

from player import Player
from guard import Guard
from map import desenhar


pygame.init()
pygame.mixer.init()

LARGURA = 1280
ALTURA = 720

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Operation Shadow")

clock = pygame.time.Clock()

fonte_titulo = pygame.font.SysFont("Arial", 60, bold=True)
fonte_texto = pygame.font.SysFont("Arial", 28)
fonte_hud = pygame.font.SysFont("Arial", 20, bold=True)
fonte_alerta = pygame.font.SysFont("Arial", 42, bold=True)


# =========================
# SONS
# =========================

def criar_som(frequencia, duracao, volume=0.3):

    taxa = 44100

    tempo = np.linspace(
        0,
        duracao,
        int(taxa * duracao),
        False
    )

    onda = np.sin(
        2 * np.pi * frequencia * tempo
    )

    onda *= volume

    audio = np.int16(
        onda * 32767
    )

    audio = np.column_stack((audio, audio))

    return pygame.sndarray.make_sound(audio)


som_alerta = criar_som(700, 0.15, 0.4)
som_vitoria = criar_som(900, 0.35, 0.4)
som_derrota = criar_som(180, 0.5, 0.4)


# =========================
# GUARDAS
# =========================

def criar_guardas():

    guardas = [
        Guard(),
        Guard(),
        Guard()
    ]

    guardas[0].x = 300
    guardas[0].y = 200

    guardas[1].x = 700
    guardas[1].y = 300

    guardas[2].x = 900
    guardas[2].y = 150

    guardas[1].direcao_x = -1
    guardas[2].direcao_x = 1

    return guardas


player = Player()
guardas = criar_guardas()


# =========================
# OBJETIVO / EXTRAÇÃO
# =========================

objetivo_x = 1000
objetivo_y = 100
objetivo_tamanho = 32

tempo_objetivo = 0
# =========================
# ESTADO
# =========================

estado = "menu"

tempo_alerta = 0

alerta_tocado = False
vitoria_tocada = False
derrota_tocada = False


# =========================
# ILUMINAÇÃO
# =========================

def aplicar_iluminacao(tela):

    sombra = pygame.Surface(
        (LARGURA, ALTURA),
        pygame.SRCALPHA
    )

    sombra.fill((0, 0, 0, 150))

    centro_x = int(player.x + player.largura / 2)
    centro_y = int(player.y + player.altura / 2)

    # Área principal de visão
    pygame.draw.circle(
        sombra,
        (0, 0, 0, 0),
        (centro_x, centro_y),
        190
    )

    # Área externa mais escura
    pygame.draw.circle(
        sombra,
        (0, 0, 0, 70),
        (centro_x, centro_y),
        120
    )

    tela.blit(sombra, (0, 0))


# =========================
# LOOP PRINCIPAL
# =========================

while True:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:

            if estado == "menu":

                if evento.key == pygame.K_RETURN:

                    player = Player()
                    guardas = criar_guardas()

                    tempo_alerta = 0
                    alerta_tocado = False
                    vitoria_tocada = False
                    derrota_tocada = False

                    estado = "jogo"

                elif evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

            elif estado == "derrota":

                if evento.key == pygame.K_RETURN:

                    player = Player()
                    guardas = criar_guardas()

                    tempo_alerta = 0
                    alerta_tocado = False
                    derrota_tocada = False

                    estado = "menu"

                elif evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

            elif estado == "vitoria":

                if evento.key == pygame.K_RETURN:

                    player = Player()
                    guardas = criar_guardas()

                    tempo_alerta = 0
                    alerta_tocado = False
                    vitoria_tocada = False

                    estado = "menu"

                elif evento.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

    # =========================
    # MENU PRINCIPAL
    # =========================

    if estado == "menu":

        # Fundo
        tela.fill((6, 9, 12))

        # Faixas decorativas
        pygame.draw.rect(
            tela,
            (0, 180, 70),
            (0, 0, LARGURA, 4)
        )

        pygame.draw.rect(
            tela,
            (0, 180, 70),
            (0, ALTURA - 4, LARGURA, 4)
        )

        # Título
        titulo = fonte_titulo.render(
            "OPERATION SHADOW",
            True,
            (0, 255, 100)
        )

        tela.blit(
            titulo,
            (
                LARGURA // 2 -
                titulo.get_width() // 2,
                110
            )
        )

        # Subtítulo
        subtitulo = fonte_hud.render(
            "INFILTRACAO // OPERACAO NOTURNA",
            True,
            (130, 150, 150)
        )

        tela.blit(
            subtitulo,
            (
                LARGURA // 2 -
                subtitulo.get_width() // 2,
                180
            )
        )

        # Caixa principal
        painel = pygame.Surface(
            (600, 280),
            pygame.SRCALPHA
        )

        painel.fill(
            (15, 20, 24, 230)
        )

        pygame.draw.rect(
            painel,
            (45, 60, 65),
            painel.get_rect(),
            2
        )

        tela.blit(
            painel,
            (340, 230)
        )

        # Jogar
        jogar = fonte_texto.render(
            "[ ENTER ]  INICIAR MISSAO",
            True,
            (255, 255, 255)
        )

        tela.blit(
            jogar,
            (
                LARGURA // 2 -
                jogar.get_width() // 2,
                265
            )
        )

        # Controles
        controles = fonte_hud.render(
            "CONTROLES",
            True,
            (255, 220, 0)
        )

        tela.blit(
            controles,
            (
                LARGURA // 2 -
                controles.get_width() // 2,
                330
            )
        )

        andar = fonte_hud.render(
            "W A S D   -   MOVIMENTAR",
            True,
            (210, 210, 210)
        )

        tela.blit(
            andar,
            (
                LARGURA // 2 -
                andar.get_width() // 2,
                365
            )
        )

        objetivo_menu = fonte_hud.render(
            "ALCANCE O PONTO DE EXTRACAO",
            True,
            (210, 210, 210)
        )

        tela.blit(
            objetivo_menu,
            (
                LARGURA // 2 -
                objetivo_menu.get_width() // 2,
                400
            )
        )

        # Sair
        sair = fonte_hud.render(
            "[ ESC ]  SAIR",
            True,
            (130, 130, 130)
        )

        tela.blit(
            sair,
            (
                LARGURA // 2 -
                sair.get_width() // 2,
                455
            )
        )

        # Informação inferior
        status = fonte_hud.render(
            "STATUS: READY",
            True,
            (0, 180, 70)
        )

        tela.blit(
            status,
            (25, ALTURA - 35)
        )# =========================
    # JOGO
    # =========================

    elif estado == "jogo":

        tela.fill((40, 40, 40))

        desenhar(tela)

        # =========================
        # HUD
        # =========================

        hud = pygame.Surface(
            (LARGURA, 55),
            pygame.SRCALPHA
        )

        hud.fill((0, 0, 0, 190))

        tela.blit(hud, (0, 0))

        texto_missao = fonte_hud.render(
            "MISSAO: OPERATION SHADOW",
            True,
            (0, 255, 100)
        )

        texto_objetivo = fonte_hud.render(
            "OBJETIVO: ALCANCE A EXTRACAO",
            True,
            (255, 220, 0)
        )

        texto_controle = fonte_hud.render(
            "WASD",
            True,
            (220, 220, 220)
        )

        tela.blit(texto_missao, (25, 17))
        tela.blit(texto_objetivo, (430, 17))
        tela.blit(texto_controle, (1150, 17))

        # =========================
        # OBJETIVO / EXTRAÇÃO
        # =========================

        tempo_objetivo += 1

        # Carrega o sprite uma única vez
        if "sprite_extracao" not in globals():
            sprite_extracao = pygame.image.load(
                "assets/images/objects/extraction.png"
            ).convert_alpha()

            sprite_extracao = pygame.transform.scale(
                sprite_extracao,
                (64, 64)
            )

        # Pequeno efeito de pulsação
        escala = 64 + int(
            4 * abs(
                pygame.math.Vector2(1, 0)
                .rotate(tempo_objetivo * 3)
                .x
            )
        )

        sprite_atual = pygame.transform.scale(
            sprite_extracao,
            (escala, escala)
        )

        tela.blit(
            sprite_atual,
            (
                objetivo_x + objetivo_tamanho // 2 - escala // 2,
                objetivo_y + objetivo_tamanho // 2 - escala // 2
            )
        )

        # Texto
        texto_extracao = fonte_texto.render(
            "EXTRACAO",
            True,
            (255, 220, 0)
        )

        tela.blit(
            texto_extracao,
            (
                objetivo_x +
                objetivo_tamanho // 2 -
                texto_extracao.get_width() // 2,

                objetivo_y + 48
            )
        )
        # =========================
        # JOGADOR
        # =========================

        player.mover()


        # =========================
        # GUARDAS
        # =========================

        detectado = False

        for guard in guardas:

            guard.mover()

            if guard.detectar(player):

                detectado = True

            guard.desenhar(tela)


        # =========================
        # ILUMINAÇÃO
        # =========================

        aplicar_iluminacao(tela)


        # =========================
        # ALERTA
        # =========================

        if detectado:

            tempo_alerta += 1

            if not alerta_tocado:

                som_alerta.play()
                alerta_tocado = True

            alerta_surface = pygame.Surface(
                (LARGURA, ALTURA),
                pygame.SRCALPHA
            )

            alerta_surface.fill(
                (255, 0, 0, 35)
            )

            tela.blit(
                alerta_surface,
                (0, 0)
            )

            alerta = fonte_alerta.render(
                "! DETECTADO !",
                True,
                (255, 40, 40)
            )

            tela.blit(
                alerta,
                (
                    LARGURA // 2 - alerta.get_width() // 2,
                    70
                )
            )

            if tempo_alerta >= 30:

                if not derrota_tocada:

                    som_derrota.play()
                    derrota_tocada = True

                estado = "derrota"

        else:

            tempo_alerta = 0
            alerta_tocado = False


        # =========================
        # JOGADOR
        # =========================

        player.desenhar(tela)


        # =========================
        # VITÓRIA
        # =========================

        distancia_x = abs(
            player.x - objetivo_x
        )

        distancia_y = abs(
            player.y - objetivo_y
        )

        if distancia_x < 40 and distancia_y < 40:

            if not vitoria_tocada:

                som_vitoria.play()
                vitoria_tocada = True

            estado = "vitoria"


    # =========================
    # DERROTA
    # =========================

    elif estado == "derrota":

        tela.fill((80, 0, 0))

        titulo = fonte_titulo.render(
            "VOCE FOI DETECTADO!",
            True,
            (255, 255, 255)
        )

        mensagem = fonte_texto.render(
            "A missao falhou.",
            True,
            (255, 255, 255)
        )

        reiniciar = fonte_texto.render(
            "ENTER - Voltar ao menu",
            True,
            (255, 255, 255)
        )

        sair = fonte_texto.render(
            "ESC - Sair",
            True,
            (255, 255, 255)
        )

        tela.blit(titulo, (300, 250))
        tela.blit(mensagem, (500, 330))
        tela.blit(reiniciar, (430, 390))
        tela.blit(sair, (500, 440))


    # =========================
    # VITÓRIA
    # =========================

    elif estado == "vitoria":

        tela.fill((0, 70, 0))

        titulo = fonte_titulo.render(
            "MISSAO CONCLUIDA!",
            True,
            (255, 255, 255)
        )

        mensagem = fonte_texto.render(
            "Objetivo alcancado com sucesso!",
            True,
            (255, 255, 255)
        )

        jogar_novamente = fonte_texto.render(
            "ENTER - Jogar novamente",
            True,
            (255, 255, 255)
        )

        sair = fonte_texto.render(
            "ESC - Sair",
            True,
            (255, 255, 255)
        )

        tela.blit(titulo, (300, 230))
        tela.blit(mensagem, (420, 320))
        tela.blit(jogar_novamente, (400, 390))
        tela.blit(sair, (500, 440))

    pygame.display.flip()
    clock.tick(60)