import pygame

pygame.init()
clock = pygame.time.Clock()

# ---------------- SCREEN ----------------
SCREEN_WIDTH, SCREEN_HEIGHT = 1600, 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Cyberpunk 2D")
pygame.display.set_icon(
    pygame.image.load("Resources/Other_pictures/Game icon.png")
)

# ---------------- BACKGROUND ----------------
bg = pygame.image.load("Resources/Other_pictures/Background.png").convert_alpha()
bg = pygame.transform.scale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
bg_x = 0

# ---------------- HERO ----------------
HERO_SIZE = (100, 167)

walk_left = [
    pygame.transform.scale(
        pygame.image.load(f"Resources/Left/walk{i}.png").convert_alpha(),
        HERO_SIZE
    )
    for i in range(1, 3)
]

walk_right = [
    pygame.transform.scale(
        pygame.image.load(f"Resources/Right/walk{i}.png").convert_alpha(),
        HERO_SIZE
    )
    for i in range(1, 6)
]

hero_direction = "right"
hero_image = walk_right[0]

hero_x = SCREEN_WIDTH // 2 - HERO_SIZE[0] // 2
hero_y = 700
hero_speed = 2
#Hit
attack = False
attack_timer = 0
attack_cooldown = 20

# ---------------- JUMP ----------------
is_jumping = False
jump_speed = -12
gravity = 1
hero_vel_y = 0
jump_vel_x = 0
floor_y = 700

# ---------------- ANIMATION ----------------
anim_index = 0
anim_delay = 120
last_anim_update = 0

# ---------------- MUSIC ----------------
bg_sound = pygame.mixer.Sound("Resources/sounds/1music.mp3")
bg_sound.set_volume(0.5)
bg_sound.play(-1)

# ---------------- GAME LOOP ----------------
running = True
while running:
    current_time = pygame.time.get_ticks()
    moving = False

    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # -------- JUMP --------
    if not is_jumping and keys[pygame.K_SPACE]:
        is_jumping = True
        hero_vel_y = jump_speed

        if keys[pygame.K_LEFT]:
            jump_vel_x = -hero_speed
        elif keys[pygame.K_RIGHT]:
            jump_vel_x = hero_speed
        else:
            jump_vel_x = 0

    # -------- MOVEMENT --------
    if keys[pygame.K_LEFT]:
        bg_x += hero_speed
        hero_direction = "left"
        moving = True

    elif keys[pygame.K_RIGHT]:
        bg_x -= hero_speed
        hero_direction = "right"
        moving = True
    keys = pygame.key.get_pressed()

    if keys[pygame.K_x] and not attack:
        attack = True
        attack_timer = attack_cooldown

    # -------- ANIMATION --------
    if moving:
        if current_time - last_anim_update > anim_delay:
            if hero_direction == "left":
                anim_index = (anim_index + 1) % len(walk_left)
            else:
                anim_index = (anim_index + 1) % len(walk_right)

            last_anim_update = current_time

        hero_image = (
            walk_left[anim_index]
            if hero_direction == "left"
            else walk_right[anim_index]
        )
    else:
        anim_index = 0
        hero_image = walk_left[0] if hero_direction == "left" else walk_right[0]

    # -------- JUMP PHYSICS --------
    if is_jumping:
        hero_y += hero_vel_y
        hero_vel_y += gravity
        bg_x -= jump_vel_x

        if hero_y >= floor_y:
            hero_y = floor_y
            is_jumping = False
            hero_vel_y = 0
            jump_vel_x = 0



    # -------- INFINITE BACKGROUND --------
    bg_x %= SCREEN_WIDTH

    # -------- RENDER --------
    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x - SCREEN_WIDTH, 0))
    screen.blit(hero_image, (hero_x, hero_y))

    hero_rect = pygame.Rect(hero_x, hero_y, HERO_SIZE[0], HERO_SIZE[1])

    if attack:
        attack_timer -= 1
        if attack_timer <= 0:
            attack = False

    if attack:
        if hero_direction == "right":
            attack_rect = pygame.Rect(
                hero_rect.right,
                hero_rect.y + 40,
                60,
                40
            )
        else:
            attack_rect = pygame.Rect(
                hero_rect.left - 60,
                hero_rect.y + 40,
                60,
                40
            )

        pygame.draw.rect(screen, (255, 0, 0), attack_rect)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
