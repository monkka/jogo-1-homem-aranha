import pygame
import sys
import asyncio

pygame.init()
screen = pygame.display.set_mode((600, 300))
pygame.display.set_caption("Homem-Aranha")
clock = pygame.time.Clock()

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
RED = (255, 0, 0)

fonte_texto = pygame.font.Font(None, 24)
fonte_titulo = pygame.font.Font(None, 40)

background = pygame.transform.scale(pygame.image.load("img/bg.png"), (600, 300))
homem_aranha_direita = pygame.transform.scale(pygame.image.load("img/homem_aranha_right.png"), (70, 70))
homem_aranha_esquerda = pygame.transform.scale(pygame.image.load("img/homem_aranha_left.png"), (70, 70))
homem_aranha_baixo = pygame.transform.scale(pygame.image.load("img/homem_aranha_down.png"), (70, 70))
duende_verde_img = pygame.transform.scale(pygame.image.load("img/duende.png"), (70, 70))
octopus_img = pygame.transform.scale(pygame.image.load("img/octopus.png"), (70, 70))
homem_aranha_cima = pygame.transform.scale(pygame.image.load("img/homem_aranha_up.png"), (70, 70))
game_over_img = pygame.transform.scale(pygame.image.load("img/game_over.png"), (600, 300))

hero_img = homem_aranha_direita
hero_rect = hero_img.get_rect(topleft=(50, 230))
duende_verde_rect = duende_verde_img.get_rect(topleft=(700, 230))
octopus_rect = octopus_img.get_rect(topleft=(1000, 170))

esta_pulando = False
velocidade_pulo = 0
gravidade = 1
count = 0  
estado_jogo = "MENU"  

# Um loop para rodar de forma assíncrona na internet (retirar para as crianças)
async def main():
    global estado_jogo, count, esta_pulando, velocidade_pulo, hero_img, hero_rect, duende_verde_rect, octopus_rect

    while True:
        clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if estado_jogo == "MENU" and event.key == pygame.K_RETURN:
                    estado_jogo = "GAME"
                elif estado_jogo == "GAME_OVER" and event.key == pygame.K_RETURN:
                    count = 0  
                    hero_rect.topleft = (50, 230)
                    duende_verde_rect.topleft = (700, 230)
                    octopus_rect.topleft = (1000, 170) 
                    hero_img = homem_aranha_direita
                    estado_jogo = "GAME"
                elif estado_jogo == "GAME":
                    if event.key == pygame.K_UP and not esta_pulando:
                        esta_pulando = True
                        velocidade_pulo = 16
                        hero_img = homem_aranha_cima

        if estado_jogo == "GAME":
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and hero_rect.x > 0:
                hero_rect.x -= 5
                if not esta_pulando: hero_img = homem_aranha_esquerda
            elif keys[pygame.K_RIGHT] and hero_rect.x < 530:
                hero_rect.x += 5
                if not esta_pulando: hero_img = homem_aranha_direita

            if keys[pygame.K_DOWN] and not esta_pulando:
                hero_img = homem_aranha_baixo
                hero_rect.y = 245
            elif not esta_pulando:
                hero_rect.y = 230

            # mantendo o conceito do pulo familiar para eles como foi trabalhado em jogos anteriores no code.org, por hora (jogo do diamante)
            if esta_pulando:
                hero_rect.y -= velocidade_pulo
                velocidade_pulo -= gravidade
                if hero_rect.y >= 230:
                    hero_rect.y = 230
                    esta_pulando = False
                    hero_img = homem_aranha_direita

            duende_verde_rect.x -= 5
            if duende_verde_rect.x < -70:
                duende_verde_rect.x = 620
                count += 1  

            octopus_rect.x -= 5
            if octopus_rect.x < -70:
                octopus_rect.x = 620
                count += 1  

            if hero_rect.colliderect(duende_verde_rect) or hero_rect.colliderect(octopus_rect):
                estado_jogo = "GAME_OVER"  

        # Renderizando
        screen.blit(background, (0, 0))

        if estado_jogo == "MENU":
            texto_titulo = fonte_titulo.render("SPIDER-MAN: CITY DEFENDER", True, BRANCO)
            texto_instrucao = fonte_texto.render("Aperte ENTER para iniciar o jogo", True, BRANCO)
            rect_titulo = texto_titulo.get_rect(center=(300, 90))
            rect_instrucao = texto_instrucao.get_rect(center=(300, 190))
            screen.blit(texto_titulo, rect_titulo)
            screen.blit(texto_instrucao, rect_instrucao)

        elif estado_jogo == "GAME":
            screen.blit(hero_img, hero_rect)
            screen.blit(duende_verde_img, duende_verde_rect)
            screen.blit(octopus_img, octopus_rect)
            texto_pontos = fonte_texto.render(f"Pontos: {count}", True, BRANCO)
            screen.blit(texto_pontos, (10, 10))

        elif estado_jogo == "GAME_OVER":
            screen.blit(game_over_img, (0, 0))
            texto_final = fonte_texto.render(f"Sua pontuação final: {count}", True, BRANCO)
            texto_reiniciar = fonte_texto.render("Aperte ENTER para tentar novamente", True, BRANCO)
            screen.blit(texto_final, (200, 200))      
            screen.blit(texto_reiniciar, (130, 240))  

        pygame.display.flip()
        
        await asyncio.sleep(0)

asyncio.run(main())