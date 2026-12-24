"""Auditor ético de Sitemaps XML e metadados SEO (compatível com Apify Actor ou CLI)."""

from __future__ import annotations

import html as html_lib
import re
import xml.etree.ElementTree as ET


def parse_sitemap_urls(xml_content: str) -> list[str]:
    """Extrai URLs de um sitemap.xml padrão respeitando estrutura válida."""
    root = ET.fromstring(xml_content)
    return [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text and el.text.strip()]


def audit_html_meta(html_text: str) -> dict[str, str | int | bool]:
    """Audita título, meta description e presença de H1 em HTML público."""
    title_m = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.I | re.S)
    desc_m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']', html_text, re.I | re.S)
    h1_cnt = len(re.findall(r"<h1\b", html_text, re.I))
    title = html_lib.unescape(title_m.group(1).strip()) if title_m else ""
    desc = html_lib.unescape(desc_m.group(1).strip()) if desc_m else ""
    return {
        "has_title": bool(title),
        "title_length": len(title),
        "has_description": bool(desc),
        "description_length": len(desc),
        "h1_count": h1_cnt,
        "seo_healthy": bool(title) and len(title) <= 70 and h1_cnt == 1,
    }
