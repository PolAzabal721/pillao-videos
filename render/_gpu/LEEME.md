# Vídeos 3D en gráfica Nvidia: Kaggle, Lightning y Colab

El vídeo se divide en trozos y cada máquina renderiza los suyos. Todos usan la misma voz, los mismos ajustes y la misma
versión de Blender, porque salen del paso «preparar».

## Una sola vez
1. **Kaggle:** crea la cuenta, verifica el teléfono (sin eso no hay GPU ni internet) y crea una clave de API en los ajustes de la cuenta.
2. En GitHub, Settings → Secrets and variables → Actions, crea `KAGGLE_USERNAME` y, según lo que te dé Kaggle,
   `KAGGLE_KEY` o `KAGGLE_API_TOKEN`. **Nunca pegues la clave en un chat ni en un archivo: el repo es público.**
3. **Lightning:** crea la cuenta en lightning.ai y un Studio. En su terminal:
   ```sh
   git clone --filter=blob:none --no-checkout --depth 1 https://github.com/PolAzabal721/pillao-videos.git pillao
   cd pillao && git sparse-checkout set --no-cone "/render/" && git checkout
   ```
4. **Colab:** abre `render/_gpu/pillao_colab.ipynb` desde colab.research.google.com (Archivo → Abrir cuaderno → GitHub).

Los flujos solo aparecen en Actions cuando esta rama está fusionada en `main`. El cuaderno y los pasos de Lightning también la necesitan en `main`.

## Todo en Kaggle (lo más fácil)
Actions → «Vídeo 3D en gráfica» → Run workflow: proyecto `cyberpunk3d`, paso `todo`, total `1`, partes_kaggle `1`.

## Repartido entre los tres
1. **Preparar:** paso `preparar`, total `3`.
2. **Lightning** (Studio con GPU T4):
   ```sh
   cd pillao && git pull && bash render/_gpu/render_gpu.sh cyberpunk3d 2
   ```
   Descarga el zip de `salida-gpu/` y **apaga la GPU del Studio al acabar** para no gastar créditos.
3. **Colab:** en el cuaderno, trozo `3`.
4. **Sube los dos zips** en GitHub → Releases → `gpu-cyberpunk3d` → editar → adjuntar → guardar.
5. **Montar:** paso `montar`, partes_kaggle `1`. El vídeo queda en `render/cyberpunk3d/salida/`.

Si falta un trozo, el flujo dice cuál. Si no tienes un servicio a mano, pon sus trozos en partes_kaggle (ej. `1,3`).

## Bueno saber
- Kaggle: unas 30 horas de GPU por semana. Lightning: créditos gratis limitados.
- Colab sin pagar prohíbe SSH, control remoto y usarlo como trabajador de cálculo distribuido. Por eso va a mano. Aun así
  un trozo de un render repartido podría entrar en esa norma: si no quieres arriesgar, deja Colab fuera.
- La publicación `gpu-<proyecto>` es pública (como el repo). Cada «preparar» la borra y la crea de nuevo.
- Los efectos y la música salen si el proyecto tiene `sonido.mjs` (igual que en «Hacer vídeo 3D (Blender)»).
- Se renderiza con Cycles. `MOTOR=EEVEE` no se ha preparado para estas máquinas.
