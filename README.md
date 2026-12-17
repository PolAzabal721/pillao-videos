# Pillao · vídeos

> **Bitácoras (léelas antes de trabajar):** lo de vídeos y redes se apunta en `BITACORA-VIDEOS.md` y lo de la web en `BITACORA.md`, las dos en el repo GameCheaper (raíz). Lee las dos y apunta en la que toque.

Vídeos de [Pillao](https://pillaojuegos.com) para TikTok e Instagram, hechos con código.

- `render/<proyecto>/`: cada vídeo (guion, escenas, `render.sh`). Lo que se genera queda en `render/<proyecto>/salida/`.
- `render/_comun/`, `render/_gpu/`: piezas compartidas (sonidos, render con GPU en Kaggle).
- Tareas (pestaña Actions): «Hacer vídeo con herramientas» (`render.yml`), voz (`video-voz*.yml`), 3D (`video-3d.yml`), GPU (`video-gpu.yml`) y sonidos (`sonidos-lote.yml`).

Secretos que usan las tareas: `ELEVENLABS_API_KEY` (voces y sonidos) y, para la GPU, `KAGGLE_USERNAME`, `KAGGLE_KEY` y `KAGGLE_API_TOKEN`.
