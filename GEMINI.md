# CONTEXTO DEL PROYECTO
Este repositorio público es una biblioteca personal de aprendizaje autodidacta alojada en GitHub Pages. El objetivo es crear documentos **HTML5 autocontenidos** sobre diversas tecnologías extrayendo información e ilustraciones exclusivamente desde los libros (`.pdf` y `.epub`) ubicados en el directorio local **`D:\Mis archivos\libros`** (solo nivel raíz, sin subcarpetas).

# REGLAS OBLIGATORIAS DE EXTRACCIÓN Y PEDAGOGÍA
1. **Fuente de verdad y consulta documental estricta (`D:\Mis archivos\libros`):**
   - **Prohibido** usar cuadernos de Gemini Notebook (NotebookLM), resúmenes previos en memoria externa o fuentes web como fuente de verdad para responder sobre libros o contenidos bibliográficos.
   - La **única fuente de verdad** es el directorio local `D:\Mis archivos\libros`, considerando **exclusivamente los archivos a nivel de la raíz** (no descender a subcarpetas salvo autorización explícita del usuario).
   - Considerar **únicamente** archivos con extensión **`.pdf`** o **`.epub`**. Descartar cualquier otra extensión (`.mobi`, `.azw3`, `.txt`, `.docx`, `.fb2`, `.djvu`, `.zip`, etc.), **aun cuando correspondan al mismo libro** que ya exista en PDF o EPUB.
   - **Desambiguación de duplicados:** Si un mismo título aparece tanto en `.pdf` como en `.epub` en la raíz, prioriza el formato que mejor conserve la referencia solicitada (**PDF** para citas con número de página exacto; **EPUB** para texto fluido o estructura por capítulos), indicando explícitamente qué archivo se utilizó y aclarando la copia alternativa descartada o no priorizada.
   - **Consulta eficiente, trazabilidad y anti-alucinación:** Extrae únicamente conceptos clave, funcionalidades, sintaxis, buenas prácticas y referencias visuales respaldadas en el contenido real del `.pdf` o `.epub` consultado, citando siempre el nombre exacto del archivo y, cuando sea posible, capítulo, sección o página. Si el libro no existe en la raíz en `.pdf` o `.epub` o no puede leerse, **no completes con memoria general ni cuadernos**: detente, informa la ausencia y detalla qué archivos válidos sí se encontraron.
2. **Tono y público:** Redacta con un lenguaje respetuoso, claro, sencillo, técnico y altamente pedagógico, orientado a principiantes que aprenden la tecnología desde cero.
3. **Desglose técnico de ejemplos:** Ningún ejemplo práctico o comando debe aparecer sin explicación. Cada bloque de código debe incluir:
   - Un botón `<button class="copy-btn">Copiar ejemplo</button>` para copiar el código limpio al portapapeles.
   - Una tabla `<table class="breakdown">` explicando obligatoriamente: **Comando / Instrucción base**, **Parámetros / Opciones**, y **Argumentos y Valores utilizados**.

# ARQUITECTURA HTML5 AUTOCONTENIDA E ILUSTRACIONES
1. **Cero dependencias externas:** Todo el CSS, JavaScript y gráficos deben ir incrustados en el único archivo `.html` generado.
2. **Reutilización de plantilla:** Si existe `.agent/assets/plantilla-base.html`, clónala obligatoriamente como base para no reescribir el CSS ni el script de seguridad desde cero.
3. **Apoyo visual bibliográfico:** Siempre que expliques un concepto o funcionalidad clave, incluye una ilustración basada en los libros fuente (`.pdf`/`.epub` en `D:\Mis archivos\libros`) dentro de `<figure class="diagram-box">` con su `<figcaption>` citado (usando diagramas `<svg>` responsivos según `.agent/skills/bibliographic-svg/SKILL.md` o imágenes locales en Base64).
4. **Seguridad y control de copiado (JavaScript):**
   - Bloquea clic derecho (`contextmenu`) y atajos de inspección/código fuente (`F12`, `Ctrl+U`, `Ctrl+Shift+I`, `Ctrl+Shift+J`, `Ctrl+Shift+C`, `Ctrl+S`).
   - Desactiva por defecto la selección libre de texto (`user-select: none`) y `Ctrl+C`.
   - Habilita selección y copiado general solo con **`Alt + C`** (mostrando notificación toast) y vuelve a bloquearlos con **`Alt + N`** (mostrando notificación toast).

# FLUJO DE PUBLICACIÓN EN GITHUB PAGES (ENTORNO REMOTO)
Al finalizar cualquier guía HTML:
1. Si existe `.agent/scripts/actualizar_catalogo.py`, ejecútalo (`python3 .agent/scripts/actualizar_catalogo.py`) para actualizar `index.html` y verificar `.nojekyll`. Caso contrario, verifica manualmente que exista `.nojekyll` en la raíz.
2. Valida que todas las etiquetas HTML/SVG estén cerradas y que los caracteres `<`, `>`, `&` dentro del código de ejemplo estén escapados.
3. Ejecuta `git add .`, `git commit -m "learn: agrega guia sobre [tema]"` y `git push` para persistir los cambios en el repositorio público de GitHub.
