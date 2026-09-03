import pygame
import config


class Bird:
    """
    Pájaro simple (por ahora un círculo + triángulo de alas).
    Más adelante se reemplazará por un sprite caricaturesco.
    """

    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vx = 0.0
        self.vy = 0.0
        self.angle = 0.0          # grados (0 = mirando a la derecha)
        self.state = "GLIDE"       # GLIDE, ASCEND, DIVE, TURN_L, TURN_R, NONE
        self.size = 28

    def update(self, action, dt=1.0):
        self.state = action

        # --- Fuerzas según acción ---
        if action == "ASCEND":
            self.vy -= config.ASCEND_FORCE * dt
            self.vx *= 0.98
        elif action == "DIVE":
            self.vy += config.DIVE_FORCE * dt
            self.vx *= 0.97
        elif action == "GLIDE":
            # Planeo: se mantiene más o menos la altura y avanza
            self.vy *= 0.92
            self.vx = config.GLIDE_SPEED
        elif action == "TURN_L":
            self.angle -= config.TURN_SPEED * dt
            self.vx = config.GLIDE_SPEED * 0.85
            self.vy *= 0.95
        elif action == "TURN_R":
            self.angle += config.TURN_SPEED * dt
            self.vx = config.GLIDE_SPEED * 0.85
            self.vy *= 0.95
        else:
            # Sin acción clara → cae suavemente
            self.vy += config.GRAVITY * 0.6 * dt
            self.vx *= 0.96

        # Gravedad constante
        self.vy += config.GRAVITY * dt

        # Limitar velocidad de caída
        if self.vy > config.MAX_FALL_SPEED:
            self.vy = config.MAX_FALL_SPEED

        # Aplicar velocidad
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Mantener dentro de la pantalla (rebote suave)
        # Estos límites se ajustarán cuando haya niveles
        if self.y < 40:
            self.y = 40
            self.vy = 0
        if self.y > config.FRAME_HEIGHT - 60:
            self.y = config.FRAME_HEIGHT - 60
            self.vy = 0

        # Ángulo se mantiene entre -45 y 45 para el prototipo
        self.angle = max(-45, min(45, self.angle))

    def draw(self, surface):
        """Dibuja un pájaro caricaturesco muy simple."""
        # Cuerpo (círculo)
        color = config.COLOR_BIRD
        if self.state == "ASCEND":
            color = (100, 255, 150)
        elif self.state == "DIVE":
            color = (255, 100, 100)
        elif self.state in ("TURN_L", "TURN_R"):
            color = (100, 180, 255)

        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.size)

        # Pico
        beak_points = [
            (self.x + self.size * 0.9, self.y),
            (self.x + self.size * 1.5, self.y - 6),
            (self.x + self.size * 1.5, self.y + 6),
        ]
        pygame.draw.polygon(surface, (255, 200, 50), beak_points)

        # Alas (triángulos según estado)
        wing_spread = 1.4 if self.state in ("GLIDE", "ASCEND", "TURN_L", "TURN_R") else 0.6
        left_wing = [
            (self.x - 5, self.y),
            (self.x - self.size * wing_spread, self.y - self.size * 0.8),
            (self.x - self.size * 0.3, self.y + 5),
        ]
        right_wing = [
            (self.x + 5, self.y),
            (self.x + self.size * wing_spread, self.y - self.size * 0.8),
            (self.x + self.size * 0.3, self.y + 5),
        ]
        pygame.draw.polygon(surface, (color[0]//2, color[1]//2, color[2]//2), left_wing)
        pygame.draw.polygon(surface, (color[0]//2, color[1]//2, color[2]//2), right_wing)

        # Ojo
        pygame.draw.circle(surface, (255, 255, 255), (int(self.x + 8), int(self.y - 8)), 7)
        pygame.draw.circle(surface, (20, 20, 20), (int(self.x + 10), int(self.y - 8)), 3)
