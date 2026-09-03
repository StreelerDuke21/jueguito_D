"""
Capa intermedia entre la detección de pose y el pájaro.
Aquí se pueden añadir reglas extra, cooldowns, combos, etc.
Por ahora es un passthrough limpio.
"""

class BirdController:
    def __init__(self):
        self.last_action = "NONE"
        self.frames_same_action = 0

    def update(self, detected_action: str) -> str:
        """
        Recibe la acción cruda del PoseDetector y devuelve
        la acción final que usará el pájaro.
        """
        if detected_action == self.last_action:
            self.frames_same_action += 1
        else:
            self.frames_same_action = 0
            self.last_action = detected_action

        # Ejemplo de filtro: exigir al menos 3 frames seguidos
        # para aceptar un cambio de acción (reduce ruido)
        if self.frames_same_action >= 2 or detected_action == "NONE":
            return detected_action

        return self.last_action
