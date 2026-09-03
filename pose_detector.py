import mediapipe as mp
import numpy as np
from collections import deque
import config


class PoseDetector:
    """
    Detecta pose corporal con MediaPipe y traduce los landmarks
    a las 4 acciones del juego:
      - GLIDE   : brazos abiertos
      - ASCEND  : aleteo (brazos arriba/abajo)
      - DIVE    : brazos cerrados
      - TURN_L / TURN_R : inclinación del torso
    """

    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE,
            model_complexity=config.MODEL_COMPLEXITY,
            enable_segmentation=False,
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.mp_styles = mp.solutions.drawing_styles

        # Historial de posiciones de muñecas para detectar aleteo
        self.wrist_y_history = deque(maxlen=config.FLAP_HISTORY_SIZE)

        # Suavizado de la acción final
        self.current_action = "NONE"
        self.action_confidence = 0.0

    def process(self, frame_rgb):
        """
        Procesa un frame RGB y devuelve:
          - results (MediaPipe)
          - action (str)
          - debug_info (dict con valores útiles para ajustar umbrales)
        """
        results = self.pose.process(frame_rgb)

        action = "NONE"
        debug = {}

        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark

            # Índices importantes de MediaPipe Pose
            # 11: left_shoulder, 12: right_shoulder
            # 15: left_wrist, 16: right_wrist
            # 23: left_hip, 24: right_hip

            ls = landmarks[11]  # left shoulder
            rs = landmarks[12]  # right shoulder
            lw = landmarks[15]  # left wrist
            rw = landmarks[16]  # right wrist

            # Solo usamos landmarks visibles
            if (lw.visibility > 0.5 and rw.visibility > 0.5 and
                ls.visibility > 0.5 and rs.visibility > 0.5):

                # Distancia horizontal entre muñecas
                wrist_dist = abs(lw.x - rw.x)

                # Diferencia de altura entre muñecas
                wrist_height_diff = abs(lw.y - rw.y)

                # Altura media de las muñecas (para aleteo)
                avg_wrist_y = (lw.y + rw.y) / 2.0
                self.wrist_y_history.append(avg_wrist_y)

                # Diferencia de altura entre hombros (inclinación)
                shoulder_diff = ls.y - rs.y   # positivo = inclinado a la derecha

                debug = {
                    "wrist_dist": round(wrist_dist, 3),
                    "wrist_height_diff": round(wrist_height_diff, 3),
                    "shoulder_diff": round(shoulder_diff, 3),
                    "avg_wrist_y": round(avg_wrist_y, 3),
                }

                # ---- Lógica de detección ----
                is_arms_open = (
                    wrist_dist > config.OPEN_ARMS_WRIST_DISTANCE and
                    wrist_height_diff < config.MAX_WRIST_HEIGHT_DIFF
                )
                is_arms_closed = wrist_dist < config.CLOSED_ARMS_WRIST_DISTANCE

                # Aleteo: variación vertical significativa en el historial
                is_flapping = False
                if len(self.wrist_y_history) >= config.FLAP_HISTORY_SIZE:
                    y_values = list(self.wrist_y_history)
                    movement = max(y_values) - min(y_values)
                    debug["flap_movement"] = round(movement, 3)
                    if movement > config.FLAP_MOVEMENT_THRESHOLD:
                        is_flapping = True

                # Inclinación
                is_lean_left = shoulder_diff < -config.LEAN_SHOULDER_DIFF
                is_lean_right = shoulder_diff > config.LEAN_SHOULDER_DIFF

                # Prioridad de acciones (puedes cambiar el orden si quieres)
                if is_arms_closed:
                    action = "DIVE"
                elif is_flapping and is_arms_open:
                    action = "ASCEND"
                elif is_arms_open and is_lean_left:
                    action = "TURN_L"
                elif is_arms_open and is_lean_right:
                    action = "TURN_R"
                elif is_arms_open:
                    action = "GLIDE"
                else:
                    action = "NONE"

        # Suavizado simple (evita que la acción parpadee)
        if action != "NONE":
            self.current_action = action
            self.action_confidence = min(1.0, self.action_confidence + 0.15)
        else:
            self.action_confidence = max(0.0, self.action_confidence - 0.08)
            if self.action_confidence < 0.3:
                self.current_action = "NONE"

        return results, self.current_action, debug

    def draw_landmarks(self, frame, results):
        """Dibuja el esqueleto sobre el frame (BGR)."""
        if results.pose_landmarks:
            self.mp_draw.draw_landmarks(
                frame,
                results.pose_landmarks,
                self.mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=self.mp_styles.get_default_pose_landmarks_style(),
            )
        return frame

    def close(self):
        self.pose.close()
