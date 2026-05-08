import pygame
import random

pygame.init()

largura_tela = 800
altura_tela = 600

tela = pygame.display.set_mode((largura_tela, altura_tela))

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
AMARELO = (255, 255, 0)
AZUL_MARINHO = (25, 25, 112)
VERMELHO_ESCURO = (139, 0, 0)
LARANJA = (255, 69, 0)
VERDE_TURQUESA = (0, 128, 128)
CINZA = (192, 192, 192)

tamanho_jogador = 50

pos_jogador_x = (largura_tela - tamanho_jogador) / 2
pos_jogador_y = (altura_tela - tamanho_jogador) - 10

velocidade_jogador = 10

jogador = pygame.Rect(pos_jogador_x, pos_jogador_y, tamanho_jogador, tamanho_jogador)

tamanho_inimigo = 75

pos_inimigo_x = random.randint(0, largura_tela - tamanho_inimigo)

pos_inimigo_y = 0

velocidade_inimigo = 20

inimigo = pygame.Rect(pos_inimigo_x, pos_inimigo_y, tamanho_inimigo, tamanho_inimigo)

pontuacao = 0

fonte = pygame.font.SysFont(None, 50)

clock = pygame.time.Clock()

rodando = True

def desenhar_tela():
    tela.fill(CINZA)

    pygame.draw.rect(tela, VERDE_TURQUESA, jogador)
    pygame.draw.rect(tela, LARANJA, inimigo)

    texto_pontuacao = fonte.render(f"Pontuacao: {pontuacao}", True, PRETO)

    tela.blit(texto_pontuacao, (10, 10))

    pygame.display.update()

while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and jogador.left > 0:
        jogador.x -= velocidade_jogador

    if keys[pygame.K_RIGHT] and jogador.right < largura_tela:
        jogador.x += velocidade_jogador

    inimigo.y += velocidade_inimigo

    if inimigo.top > altura_tela:
        inimigo.x = random.randint(0, largura_tela - tamanho_inimigo)
        inimigo.y = 0

        pontuacao += 1

        velocidade_inimigo += 1

    if jogador.colliderect(inimigo):
        rodando = False
    
    desenhar_tela()

    clock.tick(30)

pygame.quit()