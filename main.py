import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    new = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    gamer = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            new.tick(60)
            dt = new.get_time() / 1000.0  # Delta time in seconds.
        gamer.update(dt)  
        screen.fill('black')
        gamer.draw(screen) 
        pygame.display.flip()
        


if __name__ == "__main__":
    main()
