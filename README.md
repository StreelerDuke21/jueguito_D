# jueguito_D – Bird Flight

Juego de vuelo controlado por **body tracking** (cámara).

## Versión actual (recomendada): Web

Carpeta: [`bird_flight_web/`](bird_flight_web/)

- TensorFlow.js **MoveNet** (pose)
- **Three.js** (mundo 3D, tercera persona)
- Controles: planear, aletear, picada, giro por inclinación
- Objetivo: atravesar aros dorados; récord en localStorage
- Optimizado (billboards, instancing, sin sombras, pose desacoplada)

### Cómo ejecutar (Linux)

```bash
cd bird_flight_web
python3 -m http.server 8080
```

Abre en el navegador: **http://localhost:8080**  
(Usa `localhost`, no `0.0.0.0`, para que la cámara funcione.)

### Controles

| Gesto / tecla | Acción |
|---------------|--------|
| Brazos abiertos | Planear |
| Aletear | Subir / despegar (3 aleteos en suelo) |
| Brazos cerrados | Picada |
| Inclinarse | Girar (proporcional) |
| Espacio o manos en la cabeza | Pausa |

## Prototipo anterior (Python)

Archivos en la raíz (`main.py`, `bird.py`, etc.) – prototipo local con MediaPipe.  
La versión mantenida y optimizada es la **web**.
