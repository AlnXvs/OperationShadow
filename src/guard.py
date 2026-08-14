import pygame
import math

from map import eh_parede


class Guard:

    def __init__(self):

        self.x = 300
        self.y = 200

        self.largura = 32
        self.altura = 32

        self.velocidade = 2

        self.direcao_x = 1
        self.direcao_y = 0

        self.raio_visao = 90
        self.angulo_visao = 55

        # Sprite
        self.sprite = pygame.image.load(
            "assets/images/guards/guard.png"
        ).convert_alpha()

        self.sprite = pygame.transform.scale(
            self.sprite,
            (48, 48)
        )


    def mover(self):

        novo_x = (
            self.x +
            self.direcao_x *
            self.velocidade
        )

        if eh_parede(novo_x, self.y):

            self.direcao_x *= -1

        else:

            self.x = novo_x


    def detectar(self, player):

        centro_guard_x = self.x + self.largura / 2
        centro_guard_y = self.y + self.altura / 2

        centro_player_x = player.x + player.largura / 2
        centro_player_y = player.y + player.altura / 2

        diferenca_x = centro_player_x - centro_guard_x
        diferenca_y = centro_player_y - centro_guard_y

        distancia = math.sqrt(
            diferenca_x ** 2 +
            diferenca_y ** 2
        )

        if distancia > self.raio_visao:
            return False

        if distancia == 0:
            return True

        angulo_jogador = math.degrees(
            math.atan2(
                diferenca_y,
                diferenca_x
            )
        )

        angulo_guarda = math.degrees(
            math.atan2(
                self.direcao_y,
                self.direcao_x
            )
        )

        diferenca_angulo = (
            angulo_jogador -
            angulo_guarda
        )

        while diferenca_angulo > 180:
            diferenca_angulo -= 360

        while diferenca_angulo < -180:
            diferenca_angulo += 360

        return abs(diferenca_angulo) <= (
            self.angulo_visao / 2
        )


    def desenhar(self, tela):

        centro_x = self.x + self.largura / 2
        centro_y = self.y + self.altura / 2

        # =========================
        # CONE DE VISÃO
        # =========================

        angulo_centro = math.degrees(
            math.atan2(
                self.direcao_y,
                self.direcao_x
            )
        )

        angulo_esquerda = math.radians(
            angulo_centro -
            self.angulo_visao / 2
        )

        angulo_direita = math.radians(
            angulo_centro +
            self.angulo_visao / 2
        )

        ponto_esquerda = (
            centro_x +
            math.cos(angulo_esquerda) *
            self.raio_visao,

            centro_y +
            math.sin(angulo_esquerda) *
            self.raio_visao
        )

        ponto_direita = (
            centro_x +
            math.cos(angulo_direita) *
            self.raio_visao,

            centro_y +
            math.sin(angulo_direita) *
            self.raio_visao
        )

        visao = pygame.Surface(
            tela.get_size(),
            pygame.SRCALPHA
        )

        pygame.draw.polygon(
            visao,
            (255, 45, 45, 30),
            [
                (centro_x, centro_y),
                ponto_esquerda,
                ponto_direita
            ]
        )

        pygame.draw.line(
            visao,
            (255, 70, 70, 90),
            (centro_x, centro_y),
            ponto_esquerda,
            2
        )

        pygame.draw.line(
            visao,
            (255, 70, 70, 90),
            (centro_x, centro_y),
            ponto_direita,
            2
        )

        tela.blit(visao, (0, 0))

        # =========================
        # SOMBRA
        # =========================

        sombra = pygame.Surface(
            (50, 20),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            sombra,
            (0, 0, 0, 100),
            (0, 0, 50, 20)
        )

        tela.blit(
            sombra,
            (
                int(self.x - 9),
                int(self.y + 27)
            )
        )

        # =========================
        # SPRITE
        # =========================

        tela.blit(
            self.sprite,
            (
                int(self.x - 8),
                int(self.y - 8)
            )
        )
