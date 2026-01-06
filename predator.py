import pygame
import random
import math

class Predator:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.color = (255, 0, 0)
        self.size = 8
        self.speed = 3
        self.sense = 150
        self.energy = 100
        
    def move(self, width, height, preys):

        self.energy -= 0.3

        closest_prey = None
        min_dist_prey = self.sense

        for p in preys:
            dist = math.hypot(p.x - self.x, p.y - self.y)
            
            if dist < min_dist_prey:
                min_dist_prey = dist
                closest_prey = p

        if closest_prey:
            dx = closest_prey.x - self.x
            dy = closest_prey.y - self.y
            dist = math.hypot(dx, dy)
            
            if dist != 0:
                self.x += (dx / dist) * self.speed * 1.5
                self.y += (dy / dist) * self.speed * 1.5
        
        else:
            self.x += random.choice([-1, 0, 1]) * self.speed
            self.y += random.choice([-1, 0, 1]) * self.speed

        self.x = max(0, min(self.x, width))
        self.y = max(0, min(self.y, height))

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)