# ============================================================
# CONFIGURACIÓN DEL PROTOTIPO - BIRD FLIGHT
# Ajusta estos valores según tu cámara, iluminación y cuerpo
# ============================================================

# Cámara
CAMERA_INDEX = 0          # 0 = webcam por defecto
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# MediaPipe Pose
MIN_DETECTION_CONFIDENCE = 0.6
MIN_TRACKING_CONFIDENCE = 0.6
MODEL_COMPLEXITY = 1      # 0=ligero, 1=completo, 2=pesado

# --- Umbrales de detección de acciones ---

# Brazos abiertos (planear)
# Distancia horizontal normalizada entre muñecas (0-1 aprox)
OPEN_ARMS_WRIST_DISTANCE = 0.45

# Brazos cerrados (picada)
CLOSED_ARMS_WRIST_DISTANCE = 0.22

# Diferencia máxima de altura entre muñecas para considerar "abiertos horizontales"
MAX_WRIST_HEIGHT_DIFF = 0.12

# Inclinación del torso (giro)
# Diferencia de altura entre hombros (normalizada)
LEAN_SHOULDER_DIFF = 0.06

# Aleteo (elevarse)
# Movimiento vertical mínimo de las muñecas entre frames
FLAP_MOVEMENT_THRESHOLD = 0.035
# Cuántos frames de historial usamos para detectar aleteo
FLAP_HISTORY_SIZE = 8

# Suavizado de la detección (0.0 = sin suavizado, 1.0 = muy suave)
ACTION_SMOOTHING = 0.35

# --- Física del pájaro (valores iniciales, se ajustarán después) ---
BIRD_SPEED = 6.0
GLIDE_SPEED = 4.5
ASCEND_FORCE = 0.8
DIVE_FORCE = 1.4
TURN_SPEED = 4.5
GRAVITY = 0.25
MAX_FALL_SPEED = 12.0

# Colores (RGB)
COLOR_BG = (30, 30, 50)
COLOR_SKELETON = (0, 255, 180)
COLOR_LANDMARK = (255, 100, 100)
COLOR_TEXT = (255, 255, 255)
COLOR_ACTION = (255, 220, 50)
COLOR_BIRD = (255, 180, 50)
