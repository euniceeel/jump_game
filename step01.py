import pygame
pygame.init()

# 화면 기본 설정
screen_width, screen_height = 800, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Step 1: Dino 기본 표시")

# 색상
GREEN = (41, 41, 41)
BG = (255, 240, 219)

# Dino 클라스 (움직이지 않은)
class Dino:
    def __init__(self):
        self.rect = pygame.Rect(50, 350, 50, 50)

    def draw(self, screen):
        pygame.draw.rect(screen, GREEN, self.rect)

def main():
    dino = Dino()
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(BG)
        dino.draw(screen)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
