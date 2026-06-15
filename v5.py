import pygame
import random
pygame.init()
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge Game")
clock = pygame.time.Clock()
# 颜色定义
BLACK = (30, 30, 30)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 50, 50)
GRAY = (180, 180, 180)
DARK_GRAY = (80, 80, 80)
YELLOW = (255, 215, 0)
GOLD = (255, 200, 0)
GREEN = (0, 200, 80)
ORANGE = (220, 100, 0)
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 60)
title_font = pygame.font.Font(None, 90)
# 最高分就用一个变量存
best_score = 0
# 难度变量
difficulty = "medium"
# 玩家位置和大小
player_x = 370
player_y = 530
player_width = 60
player_height = 30
player_speed = 7
# 主敌人
enemy_x = 100
enemy_y = -50
enemy_width = 50
enemy_height = 50
enemy_speed = 5
# 三个额外敌人
extra_enemy_x = [250, 450, 650]
extra_enemy_y = [-150, -350, -550]
extra_enemy_total = 3
# 金币
coin_x = random.randint(20, WIDTH - 20)
coin_y = -30
coin_speed = 4
coin_radius = 15
score = 0
lives = 3
game_over = False
game_started = False
# 游戏时间，从0开始增加
game_time = 0
game_frames = 0
# 基础难度参数
base_enemy_speed = 5
def show_text(text, x, y):
    words = font.render(text, True, WHITE)
    screen.blit(words, (x, y))
def draw_player():
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))
def draw_enemy(x, y, size):
    pygame.draw.rect(screen, RED, (x, y, size, size))
def draw_coin():
    pygame.draw.circle(screen, YELLOW, (coin_x, coin_y), coin_radius)
# 检测两个方块是否碰到
def is_touching(x1, y1, w1, h1, x2, y2, w2, h2):
    box1 = pygame.Rect(x1, y1, w1, h1)
    box2 = pygame.Rect(x2, y2, w2, h2)
    if box1.colliderect(box2):
        return True
    else:
        return False
# 检测金币是否碰到玩家
def coin_hit_player():
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
    coin_rect = pygame.Rect(coin_x - coin_radius, coin_y - coin_radius, coin_radius * 2, coin_radius * 2)
    if player_rect.colliderect(coin_rect):
        return True
    else:
        return False
# 根据游戏时间计算现在的敌人速度，难度随时间递增
def get_current_enemy_speed():
    global base_enemy_speed
    # 每10秒敌人速度增加1，这样难度会一直慢慢变高
    speed_increase = game_time // 10
    current_speed = base_enemy_speed + speed_increase
    return current_speed

# 把秒数变成小时 分钟 秒
def get_time_text():
    hours = game_time // 3600
    minutes = (game_time % 3600) // 60
    seconds = game_time % 60
    if hours > 0:
        return str(hours) + "h " + str(minutes) + "m " + str(seconds) + "s"
    elif minutes > 0:
        return str(minutes) + "m " + str(seconds) + "s"
    else:
        return str(seconds) + "s"

# 重置所有东西回到开始状态
def reset_game():
    global player_x, player_y, enemy_x, enemy_y, extra_enemy_x, extra_enemy_y
    global score, lives, game_over
    global coin_x, coin_y
    global game_time, game_frames, base_enemy_speed
    global extra_enemy_total
    player_x = 370
    player_y = 530
    enemy_x = 100
    enemy_y = -50
    coin_x = random.randint(20, WIDTH - 20)
    coin_y = -30
    score = 0
    game_time = 0
    game_frames = 0
    game_over = False
    # 根据难度设置基础速度
    if difficulty == "easy":
        base_enemy_speed = 3
        lives = 5
        extra_enemy_total = 1
    elif difficulty == "medium":
        base_enemy_speed = 5
        lives = 3
        extra_enemy_total = 3
    elif difficulty == "hard":
        base_enemy_speed = 10
        lives = 1
        extra_enemy_total = 5
    extra_enemy_x = []
    extra_enemy_y = []
    for i in range(extra_enemy_total):
        extra_enemy_x.append(random.randint(0, WIDTH - 40))
        extra_enemy_y.append(-150 - i * 200)
def draw_button(text, x, y, w, h, hover=False, color=None):
    if color != None:
        btn_color = color
    elif hover == True:
        btn_color = GRAY
    else:
        btn_color = DARK_GRAY
    pygame.draw.rect(screen, btn_color, (x, y, w, h), border_radius=8)
    pygame.draw.rect(screen, WHITE, (x, y, w, h), 2, border_radius=8)
    label = font.render(text, True, WHITE)
    screen.blit(label, (x + (w - label.get_width()) // 2, y + (h - label.get_height()) // 2))
def draw_start_menu():
    screen.fill(BLACK)
    title = title_font.render("DODGE", True, BLUE)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 50))
    subtitle = font.render("Avoid the falling blocks!", True, GRAY)
    screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 140))
    pygame.draw.rect(screen, RED, (130, 70, 40, 40))
    pygame.draw.rect(screen, RED, (620, 120, 50, 50))
    pygame.draw.rect(screen, RED, (680, 50, 30, 30))
    pygame.draw.rect(screen, RED, (90, 140, 35, 35))
    show_text("Use LEFT / RIGHT arrow keys to move", WIDTH // 2 - 175, 200)
    show_text("Choose difficulty:", WIDTH // 2 - 80, 250)
    mx, my = pygame.mouse.get_pos()
    # 难度按钮
    easy_hover = easy_btn.collidepoint(mx, my)
    if difficulty == "easy":
        easy_color = GREEN
    else:
        easy_color = DARK_GRAY
    draw_button("EASY", EASY_X, DIFF_Y, DIFF_W, DIFF_H, color=easy_color)
    med_hover = med_btn.collidepoint(mx, my)
    if difficulty == "medium":
        med_color = YELLOW
    else:
        med_color = DARK_GRAY
    draw_button("MEDIUM", MED_X, DIFF_Y, DIFF_W, DIFF_H, color=med_color)
    hard_hover = hard_btn.collidepoint(mx, my)
    if difficulty == "hard":
        hard_color = ORANGE
    else:
        hard_color = DARK_GRAY
    draw_button("HARD", HARD_X, DIFF_Y, DIFF_W, DIFF_H, color=hard_color)
    best_text = font.render("Best Score: " + str(best_score), True, GOLD)
    screen.blit(best_text, (WIDTH // 2 - best_text.get_width() // 2, 340))
    # 提示按任何键开始或点击按钮
    hint = font.render("Press any key to start or click button", True, GRAY)
    screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 390))
    start_hover = start_btn.collidepoint(mx, my)
    draw_button("START GAME", BTN_X, BTN_Y, BTN_W, BTN_H, start_hover)
def draw_game_over_menu():
    game_over_text = big_font.render("GAME OVER", True, WHITE)
    screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, 160))
    score_text = font.render("Final Score: " + str(score), True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 240))
    time_text = font.render("Time: " + get_time_text(), True, WHITE)
    screen.blit(time_text, (WIDTH // 2 - time_text.get_width() // 2, 275))
    if score >= best_score and score > 0:
        new_best_text = font.render("NEW BEST!", True, GOLD)
        screen.blit(new_best_text, (WIDTH // 2 - new_best_text.get_width() // 2, 315))
    else:
        best_text = font.render("Best: " + str(best_score), True, GRAY)
        screen.blit(best_text, (WIDTH // 2 - best_text.get_width() // 2, 315))
    # 提示按R或点击按钮
    hint = font.render("Press R to restart or click button", True, GRAY)
    screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 360))
    mx, my = pygame.mouse.get_pos()
    retry_hover = retry_btn.collidepoint(mx, my)
    draw_button("PLAY AGAIN", RETRY_X, RETRY_Y, RETRY_W, RETRY_H, retry_hover)
    menu_hover = menu_btn.collidepoint(mx, my)
    draw_button("MAIN MENU", MENU_X, MENU_Y, MENU_W, MENU_H, menu_hover)
# 难度按钮位置
DIFF_Y = 290
DIFF_W = 140
DIFF_H = 45
EASY_X = WIDTH // 2 - 300
MED_X = WIDTH // 2 - 70
HARD_X = WIDTH // 2 + 160
easy_btn = pygame.Rect(EASY_X, DIFF_Y, DIFF_W, DIFF_H)
med_btn = pygame.Rect(MED_X, DIFF_Y, DIFF_W, DIFF_H)
hard_btn = pygame.Rect(HARD_X, DIFF_Y, DIFF_W, DIFF_H)
# 开始按钮
BTN_X = WIDTH // 2 - 100
BTN_Y = 430
BTN_W = 200
BTN_H = 55
start_btn = pygame.Rect(BTN_X, BTN_Y, BTN_W, BTN_H)
# 游戏结束按钮
RETRY_X = WIDTH // 2 - 110
RETRY_Y = 410
RETRY_W = 220
RETRY_H = 50
retry_btn = pygame.Rect(RETRY_X, RETRY_Y, RETRY_W, RETRY_H)
MENU_X = WIDTH // 2 - 110
MENU_Y = 470
MENU_W = 220
MENU_H = 50
menu_btn = pygame.Rect(MENU_X, MENU_Y, MENU_W, MENU_H)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # 检测鼠标点击
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_started == False:
                if easy_btn.collidepoint(event.pos):
                    difficulty = "easy"
                elif med_btn.collidepoint(event.pos):
                    difficulty = "medium"
                elif hard_btn.collidepoint(event.pos):
                    difficulty = "hard"
                elif start_btn.collidepoint(event.pos):
                    game_started = True
                    reset_game()
            elif game_over == True:
                if retry_btn.collidepoint(event.pos):
                    reset_game()
                elif menu_btn.collidepoint(event.pos):
                    game_started = False
                    game_over = False
        # 检测按键
        if event.type == pygame.KEYDOWN:
            # 菜单界面按任何键开始
            if game_started == False and game_over == False:
                game_started = True
                reset_game()
            # 游戏结束按R重新开始
            if game_over == True:
                if event.key == pygame.K_r:
                    reset_game()
    if game_started == False:
        draw_start_menu()
    elif game_over == False:
        # 玩家移动 — 处理左右方向键
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x = player_x - player_speed
        if keys[pygame.K_RIGHT]:
            player_x = player_x + player_speed
        # 限制玩家不能走出屏幕
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width
        # 游戏时间计数，60帧差不多是1秒
        game_frames = game_frames + 1
        if game_frames % 60 == 0:
            game_time = game_time + 1
        # 获取当前敌人速度（难度随时间递增）
        current_speed = get_current_enemy_speed()
        # 主敌人移动 — 敌人下落，到底重新从上面出现
        enemy_y = enemy_y + int(current_speed)
        if enemy_y > HEIGHT:
            enemy_y = -50
            enemy_x = random.randint(0, WIDTH - enemy_width)
        # 三个额外敌人也要用当前速度移动
        for i in range(len(extra_enemy_y)):
            extra_enemy_y[i] = extra_enemy_y[i] + int(current_speed)
            if extra_enemy_y[i] > HEIGHT:
                extra_enemy_y[i] = random.randint(-600, -50)
                extra_enemy_x[i] = random.randint(0, WIDTH - 40)
        # 金币移动 — 金币下落，到底重新从上面出现
        coin_y = coin_y + coin_speed
        if coin_y > HEIGHT:
            coin_y = -30
            coin_x = random.randint(20, WIDTH - 20)
        # 检测碰撞 — 玩家碰到敌人扣一条命
        if is_touching(player_x, player_y, player_width, player_height,
                       enemy_x, enemy_y, enemy_width, enemy_height):
            lives = lives - 1
            enemy_y = -50
            enemy_x = random.randint(0, WIDTH - enemy_width)
        # 检测其他敌人碰撞
        for i in range(len(extra_enemy_y)):
            if is_touching(player_x, player_y, player_width, player_height,
                           extra_enemy_x[i], extra_enemy_y[i], 40, 40):
                lives = lives - 1
                extra_enemy_y[i] = random.randint(-600, -50)
                extra_enemy_x[i] = random.randint(0, WIDTH - 40)
        # 检测金币碰撞 — 玩家碰到金币加分
        if coin_hit_player() == True:
            score = score + 1
            coin_y = -30
            coin_x = random.randint(20, WIDTH - 20)
        # 检查游戏是否结束 — 命数<=0时游戏结束
        if lives <= 0:
            game_over = True
            # 游戏结束更新最高分
            if score > best_score:
                best_score = score
        # 绘制游戏画面
        screen.fill(BLACK)
        draw_player()
        draw_enemy(enemy_x, enemy_y, 50)
        for i in range(len(extra_enemy_x)):
            draw_enemy(extra_enemy_x[i], extra_enemy_y[i], 40)
        draw_coin()
        # 显示分数、命数、时间
        show_text("Score: " + str(score), 20, 20)
        show_text("Lives: " + str(lives), 650, 20)
        show_text("Time: " + get_time_text(), 650, 55)
    else:
        # 游戏结束界面
        if score > best_score:
            best_score = score
        screen.fill(BLACK)
        draw_game_over_menu()
    pygame.display.flip()
    clock.tick(60)
pygame.quit()