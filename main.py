import cv2
import pygame
import numpy as np
import sys

import config
from pose_detector import PoseDetector
from bird import Bird
from bird_controller import BirdController


def main():
    # --- Inicialización ---
    pygame.init()
    screen = pygame.display.set_mode((config.FRAME_WIDTH, config.FRAME_HEIGHT))
    pygame.display.set_caption("Bird Flight Prototype - Body Tracking")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 28)
    font_small = pygame.font.SysFont("consolas", 20)

    # Cámara
    cap = cv2.VideoCapture(config.CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    if not cap.isOpened():
        print("ERROR: No se pudo abrir la cámara.")
        print("Prueba cambiar CAMERA_INDEX en config.py (0, 1, 2...)")
        sys.exit(1)

    detector = PoseDetector()
    controller = BirdController()
    bird = Bird(config.FRAME_WIDTH // 3, config.FRAME_HEIGHT // 2)

    print("=== Bird Flight Prototype ===")
    print("Controles corporales:")
    print("  - Brazos abiertos          → PLANEAR")
    print("  - Brazos abiertos + aleteo → ELEVARSE")
    print("  - Brazos cerrados          → PICADA")
    print("  - Inclinarse izquierda/derecha con brazos abiertos → GIRAR")
    print("Presiona ESC o cierra la ventana para salir.")
    print("----------------------------------------")

    running = True
    while running:
        # --- Eventos Pygame ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # --- Captura de cámara ---
        ret, frame = cap.read()
        if not ret:
            print("No se pudo leer frame de la cámara.")
            break

        # Espejo horizontal (más natural para el usuario)
        frame = cv2.flip(frame, 1)
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # --- Detección de pose ---
        results, action, debug = detector.process(frame_rgb)

        # --- Control del pájaro ---
        final_action = controller.update(action)
        bird.update(final_action)

        # --- Dibujo ---
        # 1. Cámara + esqueleto
        frame_bgr = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)
        frame_bgr = detector.draw_landmarks(frame_bgr, results)

        # Convertir a superficie Pygame
        frame_rgb_final = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        frame_surface = pygame.surfarray.make_surface(
            np.transpose(frame_rgb_final, (1, 0, 2))
        )
        screen.blit(frame_surface, (0, 0))

        # 2. Pájaro
        bird.draw(screen)

        # 3. HUD - Acción actual
        action_text = font.render(f"ACCIÓN: {final_action}", True, config.COLOR_ACTION)
        screen.blit(action_text, (20, 20))

        # 4. Valores de debug (para ajustar umbrales)
        y_offset = 60
        for key, value in debug.items():
            txt = font_small.render(f"{key}: {value}", True, (200, 200, 200))
            screen.blit(txt, (20, y_offset))
            y_offset += 24

        # Instrucciones rápidas
        help_lines = [
            "Brazos abiertos = Planear",
            "Aletear con brazos abiertos = Subir",
            "Brazos cerrados = Picada",
            "Inclinarse = Girar",
        ]
        for i, line in enumerate(help_lines):
            txt = font_small.render(line, True, (180, 180, 180))
            screen.blit(txt, (config.FRAME_WIDTH - 340, 20 + i * 26))

        pygame.display.flip()
        clock.tick(30)  # 30 FPS es suficiente para el prototipo

    # --- Limpieza ---
    detector.close()
    cap.release()
    pygame.quit()
    print("Prototipo cerrado.")


if __name__ == "__main__":
    main()
