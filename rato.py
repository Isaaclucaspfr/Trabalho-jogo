import pygame
import random
import sys
import os

pygame.init()

LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("RatoxQueijo")
relogio = pygame.time.Clock()

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (128, 128, 128)

DIRETORIO_SCRIPT = os.path.dirname(os.path.abspath(__file__))

class Rato(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.angulo = 0
        self.carregar_imagem()
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocidade = 10

    def carregar_imagem(self):
        caminho_imagem = os.path.join(DIRETORIO_SCRIPT, "rato.png")
        
        if os.path.exists(caminho_imagem):
            self.image_base = pygame.image.load(caminho_imagem).convert_alpha()
            self.image_base = pygame.transform.scale(self.image_base, (60, 50))
            self.largura = 60
            self.altura = 50
        else:
            self.largura = 40
            self.altura = 30
            self.image_base = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
            self.image_base.fill((100, 100, 100, 255))
            pygame.draw.circle(self.image_base, (255, 0, 0), (self.largura - 5, self.altura // 2), 3)
            print(f"Imagem 'rato.png' não encontrada em {DIRETORIO_SCRIPT}")
        
        self.image = self.image_base.copy()

    def rotacionar(self, angulo):
        self.angulo = angulo
        self.image = pygame.transform.rotate(self.image_base, -angulo)
        old_center = self.rect.center
        self.rect = self.image.get_rect(center=old_center)

    def mover(self, teclas):
        moveu = False
        if teclas[pygame.K_UP] and self.rect.y > 0:
            self.rect.y -= self.velocidade
            self.rotacionar(180)
            moveu = True
        if teclas[pygame.K_DOWN] and self.rect.y < ALTURA - self.altura:
            self.rect.y += self.velocidade
            self.rotacionar(0)
            moveu = True
        if teclas[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.velocidade
            self.rotacionar(90)
            moveu = True
        if teclas[pygame.K_RIGHT] and self.rect.x < LARGURA - self.largura:
            self.rect.x += self.velocidade
            self.rotacionar(-90)
            moveu = True

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Queijo(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.carregar_imagem()
        self.rect = self.image.get_rect()
        self.reposicionar()

    def carregar_imagem(self):
        caminho_imagem = os.path.join(DIRETORIO_SCRIPT, "queijo.png")
        
        if os.path.exists(caminho_imagem):
            self.image = pygame.image.load(caminho_imagem).convert_alpha()
            self.image = pygame.transform.scale(self.image, (50, 50))
            self.largura = 50
            self.altura = 50
        else:
            self.largura = 30
            self.altura = 30
            self.image = pygame.Surface((self.largura, self.altura))
            self.image.fill((255, 215, 0))
            pygame.draw.circle(self.image, (200, 170, 0), (10, 10), 3)
            pygame.draw.circle(self.image, (200, 170, 0), (20, 15), 3)
            pygame.draw.circle(self.image, (200, 170, 0), (15, 25), 3)
            print(f"Imagem 'queijo.png' não encontrada em {DIRETORIO_SCRIPT}")

    def reposicionar(self):
        self.rect.x = random.randint(0, LARGURA - self.largura)
        self.rect.y = random.randint(50, ALTURA - self.altura)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


def desenhar_texto(surface, texto, x, y, tamanho=36, cor=PRETO):
    fonte = pygame.font.Font(None, tamanho)
    superficie_texto = fonte.render(texto, True, cor)
    surface.blit(superficie_texto, (x, y))


rato = Rato(LARGURA // 2, ALTURA // 2)
queijo = Queijo()

pontos = 0
vitoria = False

rodando = True
while rodando:
    relogio.tick(60)
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN and vitoria:
            if evento.key == pygame.K_RETURN:
                rato = Rato(LARGURA // 2, ALTURA // 2)
                queijo = Queijo()
                pontos = 0
                vitoria = False
            elif evento.key == pygame.K_ESCAPE:
                rodando = False

    if not vitoria:
        teclas = pygame.key.get_pressed()
        rato.mover(teclas)

        if rato.rect.colliderect(queijo.rect):
            pontos += 1
            if pontos < 50:
                queijo.reposicionar()
            else:
                vitoria = True

    tela.fill(BRANCO)
    
    rato.draw(tela)
    queijo.draw(tela)
    
    desenhar_texto(tela, f"Pontos: {pontos}/50", 10, 10)
    
    if not vitoria:
        desenhar_texto(tela, "Setas para mover", 10, 50, tamanho=20, cor=CINZA)
    else:
        overlay = pygame.Surface((LARGURA, ALTURA))
        overlay.set_alpha(200)
        overlay.fill(PRETO)
        tela.blit(overlay, (0, 0))
        
        desenhar_texto(tela, "VITÓRIA!", LARGURA // 2 - 100, ALTURA // 2 - 80, tamanho=72, cor=(255, 215, 0))
        desenhar_texto(tela, f"Você coletou {pontos} queijos!", LARGURA // 2 - 150, ALTURA // 2 + 20, tamanho=32)
        desenhar_texto(tela, "Pressione ENTER para recomeçar", LARGURA // 2 - 200, ALTURA // 2 + 80, tamanho=20, cor=(100, 255, 100))
        desenhar_texto(tela, "ou ESC para sair", LARGURA // 2 - 150, ALTURA // 2 + 120, tamanho=20, cor=(100, 255, 100))
    
    pygame.display.flip()

pygame.quit()
sys.exit()
