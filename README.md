# Bird Flight Prototype – Body Tracking

Prototipo local de un juego de vuelo controlado por movimientos del cuerpo usando la cámara del PC.

**Sistema operativo objetivo:** Linux

## Requisitos

- Python 3.9 o superior
- Webcam
- Paquetes del sistema recomendados (si faltan):

```bash
sudo apt update
sudo apt install python3-venv python3-pip libgl1 libglib2.0-0
```

## Instalación (Linux)

```bash
cd bird_flight_prototype
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Ejecutar

```bash
source venv/bin/activate   # si no está activado
python main.py
```

## Controles corporales

| Movimiento                              | Acción en el juego     |
|-----------------------------------------|------------------------|
| Brazos abiertos                         | Planear (GLIDE)        |
| Brazos abiertos + aletear               | Elevarse (ASCEND)      |
| Brazos cerrados                         | Picada (DIVE)          |
| Inclinarse a un lado (brazos abiertos)  | Girar (TURN_L / TURN_R)|

## Ajustar sensibilidad

Edita el archivo `config.py`. Los valores más importantes son:

- `OPEN_ARMS_WRIST_DISTANCE`
- `CLOSED_ARMS_WRIST_DISTANCE`
- `FLAP_MOVEMENT_THRESHOLD`
- `LEAN_SHOULDER_DIFF`

Los valores de debug se muestran en pantalla en tiempo real para que puedas calibrar fácilmente.

## Estructura del proyecto

```
bird_flight_prototype/
├── main.py
├── pose_detector.py
├── bird_controller.py
├── bird.py
├── config.py
├── requirements.txt
└── assets/
```

## Notas

- El pájaro actual es un dibujo simple. Más adelante se reemplazará por un sprite caricaturesco.
- La física es básica y se refinará después de que el tracking esté estable.
- Presiona **ESC** o cierra la ventana para salir.
