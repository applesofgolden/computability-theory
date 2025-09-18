import re
from pathlib import Path
from typing import List, Optional

from app.config import CONTENT_DIR, MODULE_PATTERN
from app.models.schemas import ModuleMeta, ModuleDetail


def _extract_order_and_slug(filename: str) -> tuple[int, str]:
    stem = Path(filename).stem
    m = re.match(r"module-(\d+)-(.+)", stem)
    if m:
        order = int(m.group(1))
        slug = stem  # use full stem (e.g., module-2-turing-machines)
    else:
        order = 0
        slug = stem
    return order, slug


def _extract_title_from_markdown(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return "Untitled"


def list_modules() -> List[ModuleMeta]:
    modules: List[ModuleMeta] = []
    for p in sorted(CONTENT_DIR.glob(MODULE_PATTERN)):
        if not p.is_file():
            continue
        order, slug = _extract_order_and_slug(p.name)
        content = p.read_text(encoding="utf-8", errors="ignore")
        title = _extract_title_from_markdown(content)
        modules.append(ModuleMeta(slug=slug, title=title, order=order, filename=p.name))
    modules.sort(key=lambda m: (m.order, m.slug))
    return modules


def get_module(slug: str) -> Optional[ModuleDetail]:
    path = CONTENT_DIR / f"{slug}.md"
    if not path.exists():
        return None
    content = path.read_text(encoding="utf-8", errors="ignore")
    order, _ = _extract_order_and_slug(path.name)
    title = _extract_title_from_markdown(content)
    meta = ModuleMeta(slug=slug, title=title, order=order, filename=path.name)
    return ModuleDetail(meta=meta, content=content)

