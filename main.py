import pygame
pygame.init()

window = pygame.display.set_mode((500,500))
pygame.display.set_caption("My first game screen")
image = pygame.image.load("minecraft.png")
image = pygame.transform.scale(image,(300,300))
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.fill((58,58,58))
    window.blit(image,(100,100))
    pygame.display.update()
pygame.quit()
pygame.display.flip()