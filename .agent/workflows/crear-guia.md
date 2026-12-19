---
description: Genera una nueva guía HTML5 autocontenida desde un cuaderno de Gemini Notebook, actualiza el catálogo y hace push a GitHub.
---

# Flujo de Creación de Guía de Aprendizaje

1. **Consulta al Cuaderno MCP:** Localiza el cuaderno indicado por el usuario en Gemini Notebook y extrae únicamente los conceptos clave, funcionalidades, comandos, parámetros, argumentos y referencias visuales bibliográficas sobre el tema solicitado.
2. **Clonación de Plantilla:** Lee el archivo `.agent/assets/plantilla-base.html` como base obligatoria para construir el nuevo documento en la ruta solicitada (ej. `tecnologia/tema.html`). No reescribas el CSS ni el JavaScript de bloqueo desde cero.
3. **Generación de Contenido e Ilustraciones:**
   - Redacta el contenido aplicando las reglas pedagógicas definidas en `GEMINI.md`.
   - Usa la skill `bibliographic-svg` para crear diagramas `<svg>` o incrustar imágenes Base64 que ilustren cada concepto o funcionalidad desde las fuentes del cuaderno.
   - Asegura que cada ejemplo práctico incluya su botón `<button class="copy-btn">Copiar ejemplo</button>` y su tabla `<table class="breakdown">` con Comando base, Parámetros y Argumentos/Valores.
4. **Actualización de Catálogo y Validación:**
   - Ejecuta en la terminal `python3 .agent/scripts/actualizar_catalogo.py` para regenerar `index.html` y verificar `.nojekyll`.
5. **Sincronización Remota:**
   - Ejecuta `git add .`, `git commit -m "learn: agrega guia sobre [tema]"` y `git push` para publicar en GitHub Pages.
