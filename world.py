import pygame
import random
import math
from prey import Prey
from predator import Predator

WIDTH, HEIGHT = 800, 600
FPS = 60
FOOD_AMOUNT = 100


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Simulazione: Predatori vs Prede")
    clock = pygame.time.Clock()

    preys = []
    predators = []
    food = []

    for _ in range(20):
        preys.append(Prey(random.randint(0, WIDTH), random.randint(0, HEIGHT)))

    for _ in range(3):
        predators.append(Predator(random.randint(0, WIDTH), random.randint(0, HEIGHT)))

    for _ in range(FOOD_AMOUNT):
        food.append((random.randint(0, WIDTH), random.randint(0, HEIGHT)))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if len(food) < FOOD_AMOUNT:
            while (len(food) < FOOD_AMOUNT / 1.5):
                if random.random() < 0.05:
                    food.append((random.randint(0, WIDTH), random.randint(0, HEIGHT)))
        
        if random.random() < 0.05:
            food.append((random.randint(0, WIDTH), random.randint(0, HEIGHT)))

        for p in preys:
            p.move(WIDTH, HEIGHT, predators, food)

            if p.energy <= 0:
                preys.remove(p)
                continue

            for f in food[:]:
                if math.hypot(p.x - f[0], p.y - f[1]) < p.size + 3:
                    food.remove(f)
                    p.energy += 40
                    
                    if p.energy >= 150:
                        p.energy = 50 
                        preys.append(Prey(p.x, p.y))
                    break

        for pred in predators[:]:
            pred.move(WIDTH, HEIGHT, preys)

            if pred.energy <= 0:
                predators.remove(pred)
                continue

            for p in preys[:]:
                if math.hypot(pred.x - p.x, pred.y - p.y) < pred.size + p.size:
                    preys.remove(p)
                    pred.energy += 80
                    
                    if pred.energy >= 200:
                        pred.energy = 100
                        predators.append(Predator(pred.x, pred.y))
                    break

        if len(preys) == 0:
            print("predators win!")
            return

        if len(predators) == 0:
            print("preys win!")
            return

        screen.fill(BLACK)

        for f in food:
            pygame.draw.circle(screen, WHITE, f, 3)

        for p in preys:
            p.draw(screen)

        for pred in predators:
            pred.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()