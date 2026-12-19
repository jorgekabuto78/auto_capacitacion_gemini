---
name: bibliographic-svg
description: Genera diagramas técnicos SVG responsivos e incrusta imágenes Base64 a partir de fuentes bibliográficas de Gemini Notebook para explicar conceptos y funcionalidades.
---

# Reglas para Ilustraciones Bibliográficas Autocontenidas

Cuando debas explicar un concepto clave, arquitectura, flujo de datos o funcionalidad extraída de un cuaderno de Gemini Notebook:

1. **Prioridad de Formato:**
   - Si existe una imagen binaria local extraída del cuaderno, conviértela a Base64 e insértala como `<img src="data:image/png;base64,..." alt="...">`.
   - Si la fuente bibliográfica proviene de texto extraído vía MCP, diseña un diagrama vectorial `<svg>` nativo e incrústalo directamente en el HTML.

2. **Estándares Técnicos del `<svg>`:**
   - Incluye siempre `viewBox="0 0 800 360"` (ajustando la altura según la complejidad) y `role="img"` con `<title>` descriptivo.
   - No uses dimensiones fijas en píxeles (`width`/`height`) en la etiqueta `<svg>`; deja que sea responsivo mediante CSS.
   - Define `<defs>` con marcadores de flecha (`<marker id="arrow">`) para conexiones claras entre nodos.
   - Usa la paleta coherente con la plantilla:
     - Fondo de cajas principales: `#eff6ff` con borde `#2563eb` (`rx="8"`).
     - Fondo de cajas secundarias/datos: `#f8fafc` con borde `#64748b` (`rx="6"`).
     - Texto principal: `#0f172a` (`font-family="sans-serif"`, `font-size="14"`, `font-weight="bold"`).
     - Subtítulos/etiquetas: `#475569` (`font-size="12"`).
     - Flechas de flujo: `#2563eb` (`stroke-width="2"`).

3. **Estructura Obligatoria en el HTML:**
   Envuelve cada ilustración dentro de `<figure class="diagram-box">` inmediatamente después de introducir el concepto:
   ```html
   <figure class="diagram-box">
       <svg viewBox="0 0 800 320" role="img">
           <!-- Elementos gráficos aquí -->
       </svg>
       <figcaption>Figura X: [Descripción pedagógica de lo que ilustra]. Fuente: [Título del documento/libro en el cuaderno, sección/página].</figcaption>
   </figure>
   ```
