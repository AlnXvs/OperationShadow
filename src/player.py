import pygame
from map import eh_parede


class Player:

    def __init__(self):

        self.x = 600
        self.y = 350

        self.velocidade = 4

        self.largura = 32
        self.altura = 32

        # Carrega sprite
        self.sprite = pygame.image.load(
            "assets/images/player/player.png"
        ).convert_alpha()

        self.sprite = pygame.transform.scale(
            self.sprite,
            (48, 48)
        )


    def mover(self):

        novo_x = self.x
        novo_y = self.y

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_w]:
            novo_y -= self.velocidade

        if teclas[pygame.K_s]:
            novo_y += self.velocidade

        if teclas[pygame.K_a]:
            novo_x -= self.velocidade

        if teclas[pygame.K_d]:
            novo_x += self.velocidade

        if not eh_parede(novo_x, novo_y):

            self.x = novo_x
            self.y = novo_y


    def desenhar(self, tela):

        tela.blit(
            self.sprite,
            (
                self.x - 8,
                self.y - 8
            )
        )