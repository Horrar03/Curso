import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((1280, 720))

pygame.display.set_caption("Juego de Snake")
icon = pygame.image.load(r"./snake/snake-icon.svg")
pygame.display.set_icon(icon)

clock = pygame.time.Clock()
running = True

game_state = "MENU"

move_interval = 150
last_move_time = 0

GRID_SIZE = 20
speed = GRID_SIZE

puntos = 0

head = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
segment2 = pygame.Vector2(head.x - GRID_SIZE, head.y)
segment3 = pygame.Vector2(head.x - (GRID_SIZE * 2), head.y)
snake = [head, segment2, segment3]

direction = pygame.Vector2(speed, 0)

food_list = []

max_grid_x = screen.get_width() // GRID_SIZE
max_grid_y = screen.get_height() // GRID_SIZE

rand_x = random.randint(2, max_grid_x - 3)
rand_y = random.randint(2, max_grid_y - 3)
primera_fruta = pygame.Vector2(rand_x * GRID_SIZE, rand_y * GRID_SIZE)
food_list.append(primera_fruta)

font = pygame.font.SysFont("monospace", 24, True)
title_font = pygame.font.SysFont("monospace", 72, True)
instruction_font = pygame.font.SysFont("monospace", 36, True)
option_font = pygame.font.SysFont("monospace", 24, True)

def reset_game():
    global snake, direction, puntos, food_list, move_interval, game_state
    
    puntos = 0
    move_interval = 150
    direction = pygame.Vector2(speed, 0)

    head = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
    segment2 = pygame.Vector2(head.x - GRID_SIZE, head.y)
    segment3 = pygame.Vector2(head.x - (GRID_SIZE * 2), head.y)
    snake = [head, segment2, segment3]

    food_list = []
    rand_x = random.randint(2, max_grid_x - 3)
    rand_y = random.randint(2, max_grid_y - 3)
    primera_fruta = pygame.Vector2(rand_x * GRID_SIZE, rand_y * GRID_SIZE)
    food_list.append(primera_fruta)

    game_state = "PLAYING"

puntos = 0

while running:
    
    screen.fill("gray")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == "MENU":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_state = "PLAYING"
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break

        if game_state == "DEAD":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_game()
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break

        elif game_state == "PLAYING":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    game_state = "DEAD"
                if (event.key == pygame.K_w or event.key == pygame.K_UP) and direction.y == 0:
                    direction.x = 0
                    direction.y = -speed

                if (event.key == pygame.K_s or event.key == pygame.K_DOWN) and direction.y == 0:
                    direction.x = 0
                    direction.y = speed

                if (event.key == pygame.K_a or event.key == pygame.K_LEFT) and direction.x == 0:
                    direction.y = 0
                    direction.x= -speed

                if (event.key == pygame.K_d or event.key == pygame.K_RIGHT) and direction.x == 0:
                    direction.y = 0
                    direction.x = speed
                
    if game_state == "MENU":
        title_text = title_font.render("SNAKE", 1, (0, 0, 0))
        instruction_text = instruction_font.render("Presiona ESPACIO para empezar", 1, (0, 0, 0))
        exit_text = option_font.render("Presiona ESCAPE para salir", 1, (0,0,0))
        
        title_rect = title_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 - 50))
        instruction_rect = instruction_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 + 50))
        exit_rect = exit_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 + 100))

        screen.blit(title_text, title_rect)
        screen.blit(instruction_text, instruction_rect)
        screen.blit(exit_text, exit_rect)

    elif game_state == "DEAD":
        title_text = title_font.render("Has Muerto", 1, (0,0,0))
        instruction_text = instruction_font.render("Has conseguido una puntuacion de: " + str(puntos), 1, (0,0,0))
        try_again_text = option_font.render("Presiona R para volver a jugar ", 1, (0,0,0))

        title_rect = title_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 - 50))
        instruction_rect = instruction_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 + 50))
        option_rect = exit_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 + 100))
        try_again_rect = try_again_text.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 + 150))

        screen.blit(title_text, title_rect)
        screen.blit(instruction_text, instruction_rect)
        screen.blit(try_again_text, try_again_rect)
        screen.blit(exit_text, exit_rect)

    elif game_state == "PLAYING":

        current_time = pygame.time.get_ticks()

        if current_time - last_move_time > move_interval:

            current_head = snake[0]
            new_head = current_head + direction
            snake.insert(0, new_head)

            if running:   
                if (new_head.x < 0 or new_head.x >= screen.get_width() or
                    new_head.y < 0 or new_head.y >= screen.get_height()):
                    game_state = "DEAD"

            if running:
                for segment in snake[1:]:
                    if new_head == segment:
                        game_state = "DEAD"
            
            ate_food = False

            if running:
                for food in list(food_list): 

                    if snake[0] == food:

                        ate_food = True
                        puntos += 1
                        if move_interval >= 50:
                            move_interval -= 2

                        food_list.remove(food)
                        new_rand_x = random.randint(2, max_grid_x - 3)
                        new_rand_y = random.randint(2, max_grid_y - 3)
                        food_list.append(pygame.Vector2(new_rand_x * GRID_SIZE, new_rand_y * GRID_SIZE))

                        if puntos % 5 == 0:
                            new_rand_x_extra = random.randint(2, max_grid_x - 3)
                            new_rand_y_extra = random.randint(2, max_grid_y - 3)
                            food_list.append(pygame.Vector2(new_rand_x_extra * GRID_SIZE, new_rand_y_extra * GRID_SIZE))

                        break

                if not ate_food:
                    snake.pop() 

            last_move_time = current_time

        score = font.render("Puntos: " + str(puntos), 1, (0,0,0))
        screen.blit(score, (10, 10))
        for segment in snake:
            pygame.draw.circle(screen, "green", segment, 10)

        for food in food_list:
            pygame.draw.circle(screen, "red", food, 5)

    clock.tick(60)
    pygame.display.flip()

pygame.quit()
sys.exit()