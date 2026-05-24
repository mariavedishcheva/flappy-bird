import pygame
import random
pygame.init()
win = pygame.display.set_mode((400,600))
clock = pygame.time.Clock()

bird_x = 50
bird_y = 300
bird_radius = 20
velocity = 0
gravity = 0.1  
jump = -4      
fall_speed = 2  
 
pipes = []
gap = 200
score = 0 
font = pygame.font.SysFont(None, 36)
run = True

while run:
    clock.tick(60)
    win.fill((135,206,235))

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
    
   
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        velocity = jump 
    if keys[pygame.K_DOWN]:
        velocity = fall_speed  
    
  
    velocity += gravity
    bird_y += velocity
    
    pygame.draw.circle(win, (255,255,255), (bird_x, int(bird_y)), bird_radius)

    if not pipes or pipes[-1][0] < 200:
        h = random.randint(100,400)
        pipes.append([400,h])
    new_pipes = []
    for x, h in pipes:
        x-=3
        if x + 70 > 0:
            new_pipes.append([x,h])
        pygame.draw.rect(win, (0,200,0), ( x, 0, 70, h))
        pygame.draw.rect(win, (0,200,0), ( x, h + gap, 70,600))
        if x + 70 == bird_x:
            score+=1
    pipes = new_pipes

    for x,h in pipes:
        if bird_x + bird_radius > x and bird_x - bird_radius <x + 70:
            if bird_y - bird_radius < h or bird_y + bird_radius > h+ gap:
                run = False

    if bird_y > 600 or bird_y < 0:
        run = False
    text = font.render(f"score: {score}", True, (255,255,255))
    win.blit(text,(10,10))
    pygame.display.update()
pygame.quit()
