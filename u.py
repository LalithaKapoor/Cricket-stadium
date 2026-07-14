import pygame
import sys
pygame.init()
WIDTH,HEIGTH = 600,800
screen = pygame.display.set_mode((WIDTH, HEIGTH))
GREY = (128,128,128)
GREEN = (0,255,0)
BEIGE = (245, 245, 220)
WHITE = (255,255,255)
BLUE = (0,0 ,255)
RED = (255,0,0)
clock = pygame.time.Clock()
while True:
    screen.fill(WHITE)
    
    pygame.draw.circle(screen,GREEN,(300,400),150)
    pygame.draw.rect(screen,BEIGE,(290, 375, 15, 60))
    pygame.draw.circle(screen,BLUE,(300,380), 5 )
    pygame.draw.circle(screen,BLUE,(300,430), 5 )
    pygame.draw.circle(screen,RED,(300,480), 5 )
    pygame.draw.circle(screen,RED,(195,500), 5 )
    pygame.draw.circle(screen,RED,(405,500), 5 )
    pygame.draw.circle(screen,RED,(440,370), 5 )
    pygame.draw.circle(screen,RED,(380,430), 5 )
    pygame.draw.circle(screen,RED,(345,345), 5 )
    pygame.draw.circle(screen,RED,(240,420), 5 )
    pygame.draw.circle(screen,RED,(300,370), 5 )
    pygame.draw.circle(screen,RED,(290,360), 5 )

    
    
    
    
    
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


    clock.tick(60)








    