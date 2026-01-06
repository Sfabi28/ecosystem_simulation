import pygame
import random
import math

class Prey:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.color = (0, 255, 0)
        self.size = 5
        self.speed = 2
        self.sense = 100
        self.energy = 100
        
    def move(self, width, height, predators, food):
        
        self.energy -= 0.15

        closest_pred = None
        min_dist_pred = self.sense

        for p in predators:
            dist = math.hypot(p.x - self.x, p.y - self.y)
            
            if dist < min_dist_pred:
                min_dist_pred = dist
                closest_pred = p
        
        if closest_pred:
            dx = self.x - closest_pred.x
            dy = self.y - closest_pred.y
            dist = math.hypot(dx, dy)
            
            if dist != 0:
                self.x += (dx / dist) * self.speed * 1.5
                self.y += (dy / dist) * self.speed * 1.5
        
        else:
            closest_food = None
            min_dist_food = self.sense
            
            for f in food:
                dist = math.hypot(f[0] - self.x, f[1] - self.y)
                if dist < min_dist_food:
                    min_dist_food = dist
                    closest_food = f
            
            if closest_food:
                dx = closest_food[0] - self.x
                dy = closest_food[1] - self.y
                dist = math.hypot(dx, dy)
                
                if dist != 0:
                    self.x += (dx / dist) * self.speed
                    self.y += (dy / dist) * self.speed
            
            else:
                self.x += random.uniform(-1, 1) * self.speed
                self.y += random.uniform(-1, 1) * self.speed

        self.x = max(0, min(self.x, width))
        self.y = max(0, min(self.y, height))

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)