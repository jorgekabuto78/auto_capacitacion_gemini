# Fuente de verdad y reglas de consulta documental

## 1. Reemplazo de cuadernos externos
- **Prohibido** usar cuadernos de Gemini Notebook (NotebookLM), resúmenes previos en memoria externa o fuentes web como fuente de verdad para responder sobre libros o contenidos bibliográficos.
- La **única fuente de verdad** es el directorio local:
  `D:\Mis archivos\libros`

## 2. Alcance de archivos y filtros estrictos
- Considera **exclusivamente** los archivos ubicados **a nivel de la raíz** de `D:\Mis archivos\libros` (no desciendas a subcarpetas salvo que el usuario lo autorice explícitamente en el turno).
- Considera **únicamente** libros con extensión **`.pdf`** o **`.epub`**.
- **Descarta cualquier otra extensión** (por ejemplo: `.mobi`, `.azw3`, `.txt`, `.docx`, `.fb2`, `.djvu`, `.zip`, etc.), **aun cuando correspondan al mismo libro** que ya exista en PDF o EPUB.

## 3. Desambiguación de duplicados (mismo libro en PDF y EPUB)
- Si un mismo título aparece tanto en `.pdf` como en `.epub` en la raíz:
  1. Prioriza el formato que mejor conserve la referencia solicitada (por ejemplo, **PDF** para citas con número de página exacto; **EPUB** para texto fluido o estructura por capítulos).
  2. Indica explícitamente qué archivo se utilizó y aclara que existe una copia alternativa descartada o no priorizada.

## 4. Trazabilidad y anti-alucinación
- Toda afirmación, definición, cita o síntesis debe respaldarse en el contenido real del archivo `.pdf` o `.epub` consultado.
- Incluye siempre la referencia del archivo (nombre exacto en `D:\Mis archivos\libros`) y, cuando sea posible, capítulo, sección o página.
- Si el libro no existe en la raíz con extensión `.pdf` o `.epub`, o no puede leerse/extraerse su texto, **no completes el vacío con memoria general ni con cuadernos**: informa la ausencia y detalla qué archivos válidos sí se encontraron.

## 5. Flujo de trabajo esperado
1. Listar y filtrar únicamente archivos en `D:\Mis archivos\libros` con extensión `.pdf` o `.epub`.
2. Resolver coincidencia de título/autor y aplicar la regla de duplicados.
3. Extraer y contrastar pasajes relevantes antes de redactar la respuesta.
4. Responder citando el archivo fuente utilizado.
