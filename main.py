import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Пінг-Понг")
clock = pygame.time.Clock()

# --- Змінні ---
ball_x, ball_y = 400, 300
ball_dx, ball_dy = 5, 4
left_paddle, right_paddle = 250, 250
score_left, score_right = 0, 0
winning_score = 5
game_over = False

# --- Фон ---
background = pygame.image.load("background.png")  # твоя картинка
background = pygame.transform.scale(background, (800, 600))

# --- Шрифт ---
font = pygame.font.Font(None, 60)

# --- Музика ---
pygame.mixer.init()
hit_sound = pygame.mixer.Sound("hit.mp3")
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.3)

# --- Основний цикл ---
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and left_paddle > 0: left_paddle -= 5
        if keys[pygame.K_s] and left_paddle < 500: left_paddle += 5
        if keys[pygame.K_UP] and right_paddle > 0: right_paddle -= 5
        if keys[pygame.K_DOWN] and right_paddle < 500: right_paddle += 5

        # рух м'яча
        ball_x += ball_dx
        ball_y += ball_dy
        if ball_y < 0 or ball_y > 600: ball_dy = -ball_dy
        hit_sound.play
        if ball_x < 50 and left_paddle <= ball_y <= left_paddle + 100: ball_dx = -ball_dx
        hit_sound.play
        if ball_x > 730 and right_paddle <= ball_y <= right_paddle + 100: ball_dx = -ball_dx
        hit_sound.play

       
        






        # голи
        if ball_x < 0:
            score_right += 1
            ball_x, ball_y = 400, 300

        if ball_x > 800:
            score_left += 1
            ball_x, ball_y = 400, 300

        if score_left >= winning_score or score_right >= winning_score:
            game_over = True

    # --- Малювання ---
    screen.blit(background, (0, 0))  # фон

    if not game_over:
        pygame.draw.rect(screen,(255,255,255),(50,left_paddle,20,100))
        pygame.draw.rect(screen,(255,255,255),(730,right_paddle,20,100))
        pygame.draw.circle(screen,(255,255,255),(ball_x,ball_y),15)

    # --- Рахунок ---
    score_text = font.render(f"{score_left} : {score_right}", True, (255,255,255))
    screen.blit(score_text, (350, 10))

    # --- Перемога ---
    if game_over:
        winner = "Лівий" if score_left >= winning_score else "Правий"
        msg = font.render(f"Переміг {winner}!", True, (255,0,0))
        screen.blit(msg, (250, 250))

    pygame.display.flip()
    clock.tick(60)
