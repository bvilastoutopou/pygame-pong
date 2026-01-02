
import pygame

pygame.init()
pygame.font.init()

score_font = pygame.font.SysFont("score", 20)
winner_font = pygame.font.SysFont("winner", 100)

WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

FPS = 60
player_vel = 5
ball_vell = 3
ball_w = 7
ball_h = 7
player_w = 5
player_h = 50


def draw_window(ball, player_1, player_2, score_1, score_2):
    WIN.fill((0, 0, 0))
    score_1_text = score_font.render("score: " + str(score_1), 1, (255, 255, 255))
    score_2_text = score_font.render("score: " + str(score_2), 1, (255, 255, 255))
    WIN.blit(score_1_text, (10, 10))
    WIN.blit(score_2_text, (WIDTH - score_2_text.get_width() - 10, 10))
    pygame.draw.rect(WIN, (255, 255, 255), ball)
    pygame.draw.rect(WIN, (255, 255, 255), player_1)
    pygame.draw.rect(WIN, (255, 255, 255), player_2)
    pygame.display.update()


def player_1_movement(keys_pressed, player_1):
    if keys_pressed[pygame.K_w] and player_1.y > 0:
        player_1.y -= player_vel
    if keys_pressed[pygame.K_s] and player_1.y + player_h < HEIGHT:
        player_1.y += player_vel


def player_2_movement(keys_pressed, player_2):
    if keys_pressed[pygame.K_UP] and player_2.y > 0:
        player_2.y -= player_vel
    if keys_pressed[pygame.K_DOWN] and player_2.y + player_h < HEIGHT:
        player_2.y += player_vel


def draw_winner(text):
    WIN.fill((0, 0, 0))
    draw_text = winner_font.render(text, 1, (255, 255, 255))
    WIN.blit(draw_text, (WIDTH // 2 - draw_text.get_width() / 2, HEIGHT // 2 - draw_text.get_height() // 2))
    pygame.display.update()
    pygame.time.delay(5000)
    pygame.display.update()


def main():
    run = True
    clock = pygame.time.Clock()
    ball = pygame.Rect(WIDTH // 2, HEIGHT // 2 - ball_h, ball_w, ball_h)
    player_1 = pygame.Rect(0, HEIGHT // 2 - player_h + 10, player_w, player_h)
    player_2 = pygame.Rect(WIDTH - 5, HEIGHT // 2 - player_h + 10, player_w, player_h)
    y = "up"
    x = "right"
    score_1 = 0
    score_2 = 0
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
        text = ""
        if score_1 >= 10:
            text = "Player 1 Wins!"
        if score_2 >= 10:
            text = "Player 2 Wins!"
        if text != "":
            draw_winner(text)
            break
        keys_pressed = pygame.key.get_pressed()
        player_1_movement(keys_pressed, player_1)
        player_2_movement(keys_pressed, player_2)
        if ball.x > WIDTH:
            score_1 += 1
            ball.x = WIDTH // 2
            ball.y = HEIGHT // 2 - ball_h
        if ball.x < 0:
            score_2 += 1
            ball.x = WIDTH // 2
            ball.y = HEIGHT // 2 - ball_h
        if ball.y == 0:
            y = "down"
        if ball.y == HEIGHT + ball_h:
            y = "up"
        if ball.colliderect(player_2):
            x = "left"
        if ball.colliderect(player_1):
            x = "right"
        if y == "up":
            ball.y -= ball_vell
        if y == "down":
            ball.y += ball_vell
        if x == "right":
            ball.x += ball_vell
        if x == "left":
            ball.x -= ball_vell
        draw_window(ball, player_1, player_2, score_1, score_2)

    main()


if __name__ == "__main__":
    main()
