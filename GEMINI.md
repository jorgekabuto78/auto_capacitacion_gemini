# CONTEXTO DEL PROYECTO
Este repositorio público es una biblioteca personal de aprendizaje autodidacta alojada en GitHub Pages. El objetivo es crear documentos **HTML5 autocontenidos** sobre diversas tecnologías extrayendo información e ilustraciones desde mis cuadernos de **Gemini Notebook** (vía MCP).

# REGLAS OBLIGATORIAS DE EXTRACCIÓN Y PEDAGOGÍA
1. **Consulta eficiente (ahorro de tokens):** Localiza el cuaderno solicitado por su título exacto y extrae únicamente conceptos clave, funcionalidades, sintaxis, buenas prácticas y referencias visuales de sus fuentes bibliográficas. Si el cuaderno no existe, detente e infórmalo.
2. **Tono y público:** Redacta con un lenguaje respetuoso, claro, sencillo, técnico y altamente pedagógico, orientado a principiantes que aprenden la tecnología desde cero.
3. **Desglose técnico de ejemplos:** Ningún ejemplo práctico o comando debe aparecer sin explicación. Cada bloque de código debe incluir:
   - Un botón `<button class="copy-btn">Copiar ejemplo</button>` para copiar el código limpio al portapapeles.
   - Una tabla `<table class="breakdown">` explicando obligatoriamente: **Comando / Instrucción base**, **Parámetros / Opciones**, y **Argumentos y Valores utilizados**.

# ARQUITECTURA HTML5 AUTOCONTENIDA E ILUSTRACIONES
1. **Cero dependencias externas:** Todo el CSS, JavaScript y gráficos deben ir incrustados en el único archivo `.html` generado.
2. **Reutilización de plantilla:** Si existe `.agent/assets/plantilla-base.html`, clónala obligatoriamente como base para no reescribir el CSS ni el script de seguridad desde cero.
3. **Apoyo visual bibliográfico:** Siempre que expliques un concepto o funcionalidad clave, incluye una ilustración basada en las fuentes del cuaderno dentro de `<figure class="diagram-box">` con su `<figcaption>` citado (usando diagramas `<svg>` responsivos según `.agent/skills/bibliographic-svg/SKILL.md` o imágenes locales en Base64).
4. **Seguridad y control de copiado (JavaScript):**
   - Bloquea clic derecho (`contextmenu`) y atajos de inspección/código fuente (`F12`, `Ctrl+U`, `Ctrl+Shift+I`, `Ctrl+Shift+J`, `Ctrl+Shift+C`, `Ctrl+S`).
   - Desactiva por defecto la selección libre de texto (`user-select: none`) y `Ctrl+C`.
   - Habilita selección y copiado general solo con **`Alt + C`** (mostrando notificación toast) y vuelve a bloquearlos con **`Alt + N`** (mostrando notificación toast).

# FLUJO DE PUBLICACIÓN EN GITHUB PAGES (ENTORNO REMOTO)
Al finalizar cualquier guía HTML:
1. Si existe `.agent/scripts/actualizar_catalogo.py`, ejecútalo (`python3 .agent/scripts/actualizar_catalogo.py`) para actualizar `index.html` y verificar `.nojekyll`. Caso contrario, verifica manualmente que exista `.nojekyll` en la raíz.
2. Valida que todas las etiquetas HTML/SVG estén cerradas y que los caracteres `<`, `>`, `&` dentro del código de ejemplo estén escapados.
3. Ejecuta `git add .`, `git commit -m "learn: agrega guia sobre [tema]"` y `git push` para persistir los cambios en el repositorio público de GitHub.
