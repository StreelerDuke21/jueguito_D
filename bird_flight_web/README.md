# Bird Flight – Prototipo Web (Three.js)

Control por body tracking (MoveNet) + mundo 3D en tercera persona.

## Estructura

```
bird_flight_web/
├── index.html
├── css/style.css
├── js/
│   ├── config.js   ← física, cámara, optimización
│   ├── pose.js     ← MoveNet + gestos
│   ├── bird.js     ← halcón 3D + física
│   └── main.js     ← mundo, aros, loop
└── README.md
```

## Optimizaciones (sin reducir entidades)

- MoveNet **Lightning** + vídeo **640×480** (en PC: Thunder / 1280×720)
- Pose cada **2 frames**
- `pixelRatio` máximo **1**
- `antialias: false`, sin sombras
- Árboles/nubes como billboards; montañas 3D
- Fog para recortar detalle lejano

## Ejecutar (Linux)

```bash
cd bird_flight_web
python3 -m http.server 8080
```

Abrir: **http://localhost:8080** (no uses `0.0.0.0`).

## Controles

| Gesto | Acción |
|--------|--------|
| Brazos abiertos | Planear |
| Aletear | Subir / despegar (3 veces en suelo) |
| Brazos cerrados | Picada |
| Inclinarse | Girar (proporcional) |
| Espacio / manos en cabeza | Pausa |
