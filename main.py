import pygame

print(pygame.version.ver)

pygame.init()

# -------------------------
# GAME SETUP
# -------------------------

WINDOW_WIDTH = 300
WINDOW_HEIGHT = 300
FPS = 60

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()


# -------------------------
# TIMER
# -------------------------

class Timer:
    def __init__(self, duration):
        self.duration = duration
        self.start_time = 0
        self.active = False

    def activate(self):
        if not self.active:
            self.active = True
            self.start_time = pygame.time.get_ticks()

    def deactivate(self):
        self.active = False
        self.start_time = 0

    def update(self):
        if self.active:
            current_time = pygame.time.get_ticks()

            if current_time - self.start_time >= self.duration:
                self.deactivate()


# -------------------------
# PLAYER
# -------------------------

class Player:
    def __init__(self):
        self.rect = pygame.Rect(0, 0, 20, 20)
        self.rect.center = window.get_rect().center

        self.current_energy = 75
        self.maximum_energy = 100

        self.energy_bar_length = 100

    def update(self):
        pass

    def lose_energy(self, amount):
        self.current_energy -= amount

        if self.current_energy < 0:
            self.current_energy = 0

    def gain_energy(self, amount):
        self.current_energy += amount

        if self.current_energy > self.maximum_energy:
            self.current_energy = self.maximum_energy


# -------------------------
# PLAYER
# -------------------------

player = Player()

velocity = 2


# -------------------------
# BED
# -------------------------

bed = pygame.image.load("bed.png")
bed = pygame.transform.scale(bed, (80, 50))

bed_rect = bed.get_rect()
bed_rect.topleft = (50, 50)


# -------------------------
# SLEEP
# -------------------------

sleeping = False
sleep_timer = Timer(1000)

unconscious = False

#--------------------------
# ENERGY
#--------------------------

energy_timer = Timer(5000)
energy_timer.activate()


# -------------------------
# GAME LOOP
# -------------------------

run = True

while run:

    # -------------------------
    # EVENTS
    # -------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                if player.rect.colliderect(bed_rect):
                    
                    if player.current_energy < player.maximum_energy:
                        sleeping = True
                        sleep_timer.activate()
                    else:
                        print("I'm already fully rested!")

    # -------------------------
    # INPUT
    # -------------------------

    keys = pygame.key.get_pressed()

    player.rect.x += (
        keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
    ) * velocity

    player.rect.y += (
        keys[pygame.K_DOWN] - keys[pygame.K_UP]
    ) * velocity


    # -------------------------
    # SCREEN WRAPPING
    # -------------------------

    player.rect.centerx %= window.get_width()
    player.rect.centery %= window.get_height()


    # -------------------------
    # TIMER UPDATE
    # -------------------------

    if sleeping:
        sleep_timer.update()
    else:
        energy_timer.update()
        
    if not sleeping and not energy_timer.active:
        player.lose_energy(1)
        print(f"Energy: {player.current_energy}")
        energy_timer.activate()
    if player.current_energy == 0 and not unconscious:
        unconscious = True
        sleeping = False
        print("Oh no I passed out!")


    # -------------------------
    # SLEEPING
    # -------------------------

    if sleeping:
        
        if not player.rect.colliderect(bed_rect):
            sleeping = False
            print("Well will you look at that I got out of bed!")
            
        elif not sleep_timer.active:
            
            if player.current_energy < player.maximum_energy:
                player.gain_energy(1)
                print(f"Energy: {player.current_energy}")
            
                sleep_timer.activate()
            
            else:
                sleeping = False
                print("I've been restored!")


    # -------------------------
    # DRAW
    # -------------------------

    window.fill(0)

    window.blit(bed, bed_rect)

    pygame.draw.rect(
        window,
        (255, 0, 0),
        player.rect
    )

    pygame.display.flip()

    clock.tick(FPS)


pygame.quit()