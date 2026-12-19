import re
from pathlib import Path

ROOT_DIR = Path(".")
IGNORE_DIRS = {".git", ".agent", ".github", "__pycache__"}

def extract_title(html_path: Path) -> str:
    try:
        content = html_path.read_text(encoding="utf-8")
        match = re.search(r"<h1[^>]*>(.*?)</h1>", content, re.IGNORECASE | re.DOTALL)
        if match:
            return re.sub(r"<[^>]+>", "", match.group(1)).strip()
    except Exception:
        pass
    return html_path.stem.replace("-", " ").title()

def build_catalog():
    categories = {}
    for item in sorted(ROOT_DIR.iterdir()):
        if item.is_dir() and item.name not in IGNORE_DIRS and not item.name.startswith("."):
            guides = []
            for html_file in sorted(item.glob("*.html")):
                rel_path = html_file.as_posix()
                title = extract_title(html_file)
                guides.append((title, rel_path))
            if guides:
                categories[item.name.upper()] = guides

    sections_html = ""
    if not categories:
        sections_html = "<p style='text-align:center;color:#64748b;'>Aún no hay guías generadas. ¡Crea tu primera guía temática en Antigravity App!</p>"
    else:
        for cat, guides in categories.items():
            cards = "\n".join(
                f'<li><a href="{path}"><strong>{title}</strong><span>{path}</span></a></li>'
                for title, path in guides
            )
            sections_html += f"""
            <section class="category">
                <h2>{cat}</h2>
                <ul>{cards}</ul>
            </section>
            """

    index_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Biblioteca Técnica de Aprendizaje</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #f8fafc; color: #1e293b; margin: 0; padding: 0; }}
        header {{ background: #0f172a; color: #fff; padding: 3rem 1.5rem; text-align: center; }}
        header h1 {{ margin: 0 0 0.5rem 0; }}
        header p {{ color: #94a3b8; margin: 0; }}
        main {{ max-width: 900px; margin: 2rem auto; padding: 0 1.25rem; }}
        section.category {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 1.5rem; margin-bottom: 1.5rem; }}
        section.category h2 {{ margin-top: 0; color: #2563eb; font-size: 1.2rem; border-bottom: 1px solid #e2e8f0; padding-bottom: 0.5rem; }}
        ul {{ list-style: none; padding: 0; margin: 0; display: grid; gap: 0.75rem; }}
        li a {{ display: flex; justify-content: space-between; align-items: center; padding: 0.85rem 1rem; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; text-decoration: none; color: #0f172a; transition: border-color 0.2s, transform 0.1s; }}
        li a:hover {{ border-color: #2563eb; transform: translateY(-1px); }}
        li a span {{ font-size: 0.8rem; color: #64748b; font-family: monospace; }}
    </style>
</head>
<body>
    <header>
        <h1>Biblioteca Técnica Autodidacta</h1>
        <p>Guías HTML5 autocontenidas generadas desde Gemini Notebook</p>
    </header>
    <main>{sections_html}</main>
</body>
</html>
"""
    Path("index.html").write_text(index_html, encoding="utf-8")
    Path(".nojekyll").touch(exist_ok=True)
    print("Catálogo index.html y .nojekyll actualizados correctamente.")

if __name__ == "__main__":
    build_catalog()
