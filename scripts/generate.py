#!/usr/bin/env python3
"""
Generator for MiniowaPM's GitHub Profile README and animated SVG assets.

Re-run this script whenever you want to update project cards, colors, tech stack,
or descriptions:
    python scripts/generate.py
"""

from __future__ import annotations

import base64
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CACHE = ROOT / "scripts" / "cache"

FONT_FAMILY = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

# Maritime / ocean color palette
PALETTE = {
    "grad_start": "#0c4a6e",
    "grad_mid": "#0284c7",
    "grad_end": "#14b8a6",
    "card_bg": "#161b22",
    "card_border": "#30363d",
    "pill_bg": "#21262d",
    "pill_border": "#30363d",
    "text_primary": "#e6edf3",
    "text_secondary": "#9da7b3",
    "text_pill": "#c9d1d9",
    "accent": "#38bdf8",
    "accent_teal": "#2dd4bf",
}


def estimate_pill_width(label: str) -> int:
    """Estimate pill width in px for 11.5px system sans-serif text."""
    narrow = sum(label.count(c) for c in "ilIjtf1.,:;/!|()[] ")
    wide = sum(label.count(c) for c in "MWmw@#%&")
    normal = len(label) - narrow - wide
    text_w = narrow * 4.1 + normal * 6.7 + wide * 9.0
    return max(34, int(round(text_w + 18)))


def build_header_svg() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="854" height="190" viewBox="0 0 854 190">
  <style>
    .title {{
      font-size: 50px;
      font-weight: 700;
      font-family: {FONT_FAMILY};
      fill: #ffffff;
    }}
    .sub {{
      font-size: 18px;
      font-weight: 500;
      font-family: {FONT_FAMILY};
      fill: #e0f2fe;
      letter-spacing: 0.4px;
    }}
  </style>
  <defs>
    <linearGradient id="ocean_grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{PALETTE['grad_start']}"/>
      <stop offset="52%" stop-color="{PALETTE['grad_mid']}"/>
      <stop offset="100%" stop-color="{PALETTE['grad_end']}"/>
    </linearGradient>
    <linearGradient id="ocean_grad_2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#2dd4bf"/>
      <stop offset="55%" stop-color="#0369a1"/>
      <stop offset="100%" stop-color="#082f49"/>
    </linearGradient>
    <filter id="txt_shadow" x="-10%" y="-20%" width="120%" height="140%">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#041524" flood-opacity="0.45"/>
    </filter>
  </defs>
  <g>
    <path fill="url(#ocean_grad_2)" opacity="0.55">
      <animate attributeName="d" dur="22s" repeatCount="indefinite"
        keyTimes="0;0.333;0.667;1" calcMode="spline"
        keySplines="0.2 0 0.2 1;0.2 0 0.2 1;0.2 0 0.2 1"
        values="M0 0L0 118Q213.5 162 427 128T854 148L854 0Z;
                M0 0L0 142Q213.5 152 427 132T854 122L854 0Z;
                M0 0L0 156Q213.5 124 427 156T854 126L854 0Z;
                M0 0L0 118Q213.5 162 427 128T854 148L854 0Z"/>
    </path>
    <path fill="url(#ocean_grad)" opacity="0.72">
      <animate attributeName="d" dur="18s" repeatCount="indefinite"
        keyTimes="0;0.333;0.667;1" calcMode="spline"
        keySplines="0.2 0 0.2 1;0.2 0 0.2 1;0.2 0 0.2 1" begin="-9s"
        values="M0 0L0 130Q213.5 174 427 140T854 152L854 0Z;
                M0 0L0 145Q213.5 112 427 116T854 134L854 0Z;
                M0 0L0 136Q213.5 118 427 146T854 158L854 0Z;
                M0 0L0 130Q213.5 174 427 140T854 152L854 0Z"/>
    </path>
    <path fill="url(#ocean_grad)" opacity="0.4">
      <animate attributeName="d" dur="14s" repeatCount="indefinite"
        keyTimes="0;0.5;1" calcMode="spline"
        keySplines="0.4 0 0.2 1;0.4 0 0.2 1" begin="-4s"
        values="M0 0L0 108Q213.5 142 427 116T854 138L854 0Z;
                M0 0L0 132Q213.5 104 427 136T854 114L854 0Z;
                M0 0L0 108Q213.5 142 427 116T854 138L854 0Z"/>
    </path>
  </g>
  <text x="50%" y="37%" text-anchor="middle" dominant-baseline="middle" class="title" style="fill:#ffffff;" filter="url(#txt_shadow)">Mikołaj Mołodecki</text>
  <text x="50%" y="59%" text-anchor="middle" dominant-baseline="middle" class="sub" style="fill:#e0f2fe;" filter="url(#txt_shadow)">Software Engineer · 3D Simulation</text>
</svg>
"""


def build_footer_svg() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="854" height="100" viewBox="0 0 854 100">
  <defs>
    <linearGradient id="ocean_foot" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{PALETTE['grad_start']}"/>
      <stop offset="52%" stop-color="{PALETTE['grad_mid']}"/>
      <stop offset="100%" stop-color="{PALETTE['grad_end']}"/>
    </linearGradient>
    <linearGradient id="ocean_foot_2" x1="100%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#2dd4bf"/>
      <stop offset="55%" stop-color="#0369a1"/>
      <stop offset="100%" stop-color="#082f49"/>
    </linearGradient>
  </defs>
  <g transform="rotate(180 427 50)">
    <path fill="url(#ocean_foot_2)" opacity="0.48">
      <animate attributeName="d" dur="20s" repeatCount="indefinite"
        keyTimes="0;0.333;0.667;1" calcMode="spline"
        keySplines="0.2 0 0.2 1;0.2 0 0.2 1;0.2 0 0.2 1"
        values="M0 0L0 26Q213.5 64 427 34T854 58L854 0Z;
                M0 0L0 48Q213.5 62 427 42T854 32L854 0Z;
                M0 0L0 66Q213.5 36 427 66T854 34L854 0Z;
                M0 0L0 26Q213.5 64 427 34T854 58L854 0Z"/>
    </path>
    <path fill="url(#ocean_foot)" opacity="0.58">
      <animate attributeName="d" dur="18s" repeatCount="indefinite"
        keyTimes="0;0.333;0.667;1" calcMode="spline"
        keySplines="0.2 0 0.2 1;0.2 0 0.2 1;0.2 0 0.2 1" begin="-9s"
        values="M0 0L0 38Q213.5 80 427 52T854 62L854 0Z;
                M0 0L0 52Q213.5 22 427 24T854 44L854 0Z;
                M0 0L0 46Q213.5 28 427 54T854 66L854 0Z;
                M0 0L0 38Q213.5 80 427 52T854 62L854 0Z"/>
    </path>
  </g>
</svg>
"""


def build_card_svg(
    card_id: str,
    title: str,
    line1: str,
    line2: str,
    tags: list[str],
    tile_bg: str,
    tile_style: str,
    tile_content: str,
) -> str:
    pills_svg = []
    x = 140
    for tag in tags:
        w = estimate_pill_width(tag)
        cx = x + w / 2
        pills_svg.append(
            f'<rect x="{x}" y="100" width="{w}" height="20" rx="10" fill="{PALETTE["pill_bg"]}"/>'
            f'<text x="{cx:.1f}" y="114" text-anchor="middle" fill="{PALETTE["text_pill"]}" font-size="11.5">{html.escape(tag)}</text>'
        )
        x += w + 6

    style_block = f"<style>{tile_style}</style>" if tile_style.strip() else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="136" viewBox="0 0 420 136" '
        f'font-family="{FONT_FAMILY}">'
        f"{style_block}"
        f'<rect x=".5" y=".5" width="419" height="135" rx="14" fill="{PALETTE["card_bg"]}" stroke="{PALETTE["card_border"]}"/>'
        f'<defs><clipPath id="{card_id}_tile"><rect width="104" height="104" rx="12"/></clipPath></defs>'
        f'<svg x="16" y="16" width="104" height="104" viewBox="0 0 104 104">'
        f'<g clip-path="url(#{card_id}_tile)">'
        f'<rect width="104" height="104" fill="{tile_bg}"/>'
        f"{tile_content}"
        f"</g></svg>"
        f'<text x="140" y="44" fill="{PALETTE["text_primary"]}" font-size="18" font-weight="700">{html.escape(title)}</text>'
        f'<text x="140" y="68" fill="{PALETTE["text_secondary"]}" font-size="13">{html.escape(line1)}</text>'
        f'<text x="140" y="86" fill="{PALETTE["text_secondary"]}" font-size="13">{html.escape(line2)}</text>'
        f'{"".join(pills_svg)}'
        f"</svg>\n"
    )


def build_stack_svg() -> str:
    raw_path = CACHE / "skillicons_raw.svg"
    if not raw_path.exists():
        raise FileNotFoundError(f"Missing {raw_path}. Download skillicons SVG first.")
    raw = raw_path.read_text(encoding="utf-8").strip()
    # Extract viewBox and inner SVG body
    vb_match = re.search(r'viewBox="([^"]+)"', raw)
    viewbox = vb_match.group(1) if vb_match else "0 0 3256 556"
    parts = viewbox.split()
    vb_w, vb_h = float(parts[2]), float(parts[3])
    inner = re.sub(r"^<svg[^>]*>", "", raw, count=1)
    inner = re.sub(r"</svg>\s*$", "", inner, count=1)

    max_w = 524.0
    max_h = 96.0
    scale = min(max_w / vb_w, max_h / vb_h)
    target_w = vb_w * scale
    target_h = vb_h * scale
    y = (136.0 - target_h) / 2.0
    x = (560.0 - target_w) / 2.0

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="136" viewBox="0 0 560 136" '
        f'font-family="{FONT_FAMILY}">'
        f'<rect x=".5" y=".5" width="559" height="135" rx="14" fill="{PALETTE["card_bg"]}" stroke="{PALETTE["card_border"]}"/>'
        f'<svg x="{x:.1f}" y="{y:.1f}" width="{target_w:.1f}" height="{target_h:.1f}" viewBox="{viewbox}">'
        f"{inner}"
        f"</svg></svg>\n"
    )


def build_site_svg() -> str:
    avatar_path = CACHE / "avatar.png"
    if not avatar_path.exists():
        raise FileNotFoundError(f"Missing {avatar_path}. Download avatar first.")
    b64 = base64.b64encode(avatar_path.read_bytes()).decode("ascii")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="280" height="136" viewBox="0 0 280 136" font-family="{FONT_FAMILY}">
  <style>
    .ring {{
      stroke-dasharray: 205;
      animation: spin 14s linear infinite;
      transform-origin: 50px 68px;
    }}
    @keyframes spin {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
  </style>
  <rect x=".5" y=".5" width="279" height="135" rx="14" fill="{PALETTE['card_bg']}" stroke="{PALETTE['card_border']}"/>
  <defs>
    <clipPath id="site_av"><circle cx="50" cy="68" r="29"/></clipPath>
    <linearGradient id="site_ring" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#14b8a6"/>
    </linearGradient>
  </defs>
  <circle class="ring" cx="50" cy="68" r="32.5" fill="none" stroke="url(#site_ring)" stroke-width="2" stroke-linecap="round"/>
  <image href="data:image/png;base64,{b64}" x="21" y="39" width="58" height="58" clip-path="url(#site_av)"/>
  <text x="95" y="63" fill="{PALETTE['text_primary']}" font-size="14.5" font-weight="700">mikolajmolodecki.eu</text>
  <text x="95" y="83" fill="{PALETTE['text_secondary']}" font-size="12">more projects <tspan fill="#38bdf8">↗</tspan></text>
</svg>
"""


PROJECTS = [
    {
        "id": "planpm",
        "file": "planpm.svg",
        "url": "https://github.com/KNI-PM-Szczecin/plan_pm",
        "title": "PlanPM",
        "line1": "Production mobile app (1,000+ users)",
        "line2": "with offline sync, scrapers & CI/CD.",
        "tags": ["Flutter", "Supabase", "Python"],
        "tile_bg": "#081721",
        "tile_style": """
          .b{animation:slide 4.5s ease-in-out infinite}.b2{animation-delay:.25s}.b3{animation-delay:.5s}
          @keyframes slide{0%{opacity:0;transform:translateX(-14px)}12%,82%{opacity:1;transform:none}94%,100%{opacity:0}}
        """,
        "tile_content": """
          <defs>
            <linearGradient id="pm_g1"><stop offset="0" stop-color="#0284c7"/><stop offset="1" stop-color="#38bdf8"/></linearGradient>
            <linearGradient id="pm_g2"><stop offset="0" stop-color="#0d9488"/><stop offset="1" stop-color="#2dd4bf"/></linearGradient>
            <linearGradient id="pm_g3"><stop offset="0" stop-color="#6366f1"/><stop offset="1" stop-color="#38bdf8"/></linearGradient>
          </defs>
          <rect x="14" y="13" width="16" height="5" rx="2.5" fill="#1e3a52"/>
          <rect x="35" y="13" width="16" height="5" rx="2.5" fill="#1e3a52"/>
          <rect x="56" y="13" width="16" height="5" rx="2.5" fill="#38bdf8" opacity="0.8"/>
          <rect class="b" x="14" y="27" width="76" height="16" rx="5" fill="url(#pm_g1)"/>
          <rect class="b b2" x="14" y="49" width="76" height="16" rx="5" fill="url(#pm_g2)"/>
          <rect class="b b3" x="14" y="71" width="76" height="16" rx="5" fill="url(#pm_g3)"/>
        """,
    },
    {
        "id": "ocean",
        "file": "ocean.svg",
        "url": "https://www.mikolajmolodecki.eu/projects/ocean-simulation",
        "title": "Ocean Simulation",
        "line1": "Real-time ocean simulation featuring",
        "line2": "Gerstner wave & FFT HLSL shaders.",
        "tags": ["Unity", "HLSL", "C#"],
        "tile_bg": "#061826",
        "tile_style": """
          .hull{transform-origin:52px 52px;animation:bob 3.6s ease-in-out infinite}
          @keyframes bob{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-5px) rotate(4deg)}}
        """,
        "tile_content": """
          <defs>
            <radialGradient id="ocean_moon" cx="76%" cy="22%" r="36%">
              <stop offset="0%" stop-color="#7dd3fc" stop-opacity="0.7"/>
              <stop offset="100%" stop-color="#061826" stop-opacity="0"/>
            </radialGradient>
            <linearGradient id="ocean_w1" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#0284c7"/><stop offset="100%" stop-color="#0c4a6e"/>
            </linearGradient>
            <linearGradient id="ocean_w2" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stop-color="#0ea5e9"/><stop offset="100%" stop-color="#14b8a6"/>
            </linearGradient>
          </defs>
          <rect width="104" height="104" fill="url(#ocean_moon)"/>
          <circle cx="78" cy="22" r="8" fill="#bae6fd" opacity="0.85"/>
          <path fill="url(#ocean_w1)" opacity="0.85">
            <animate attributeName="d" dur="4.4s" repeatCount="indefinite"
              values="M0 58 Q26 46 52 58 T104 58 L104 104 L0 104 Z;
                      M0 54 Q26 66 52 54 T104 54 L104 104 L0 104 Z;
                      M0 58 Q26 46 52 58 T104 58 L104 104 L0 104 Z"/>
          </path>
          <g class="hull">
            <path d="M32 54 L72 54 L66 63 L38 63 Z" fill="#e0f2fe"/>
            <path d="M44 54 L44 43 L60 43 L62 54 Z" fill="#7dd3fc"/>
            <rect x="49" y="37" width="4" height="6" rx="1" fill="#38bdf8"/>
          </g>
          <path fill="url(#ocean_w2)" opacity="0.9">
            <animate attributeName="d" dur="3.6s" repeatCount="indefinite"
              values="M0 68 Q26 78 52 68 T104 68 L104 104 L0 104 Z;
                      M0 72 Q26 60 52 72 T104 72 L104 104 L0 104 Z;
                      M0 68 Q26 78 52 68 T104 68 L104 104 Z"/>
          </path>
          <path fill="none" stroke="#99f6e4" stroke-width="1.5" opacity="0.75">
            <animate attributeName="d" dur="3.6s" repeatCount="indefinite"
              values="M0 68 Q26 78 52 68 T104 68;
                      M0 72 Q26 60 52 72 T104 72;
                      M0 68 Q26 78 52 68 T104 68"/>
          </path>
        """,
    },
    {
        "id": "kaucjusz",
        "file": "kaucjusz.svg",
        "url": "https://github.com/Schoji/kaucjusz-go",
        "title": "Kaucjusz Go",
        "line1": "Geolocation REST API & Flutter app",
        "line2": "with PostGIS spatial queries & JWT.",
        "tags": ["Spring Boot", "PostGIS", "Flutter"],
        "tile_bg": "#081c1a",
        "tile_style": """
          .pr{transform-origin:52px 62px;animation:pulse 2.6s ease-out infinite}
          .pr2{animation-delay:1.3s}
          @keyframes pulse{0%{opacity:.85;transform:scale(.4)}100%{opacity:0;transform:scale(1.35)}}
          .pin{animation:hop 2.6s ease-in-out infinite}
          @keyframes hop{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
        """,
        "tile_content": """
          <g stroke="#163c36" stroke-width="1">
            <path d="M0 28 H104 M0 56 H104 M0 84 H104 M26 0 V104 M52 0 V104 M78 0 V104"/>
          </g>
          <ellipse class="pr" cx="52" cy="68" rx="26" ry="12" fill="none" stroke="#2dd4bf" stroke-width="2"/>
          <ellipse class="pr pr2" cx="52" cy="68" rx="26" ry="12" fill="none" stroke="#34d399" stroke-width="1.5"/>
          <g class="pin">
            <path d="M52 20 C39 20 30 30 30 42 C30 57 52 72 52 72 C52 72 74 57 74 42 C74 30 65 20 52 20 Z" fill="#10b981"/>
            <rect x="47" y="34" width="10" height="16" rx="3" fill="#ecfdf5"/>
            <rect x="49.5" y="30" width="5" height="4" rx="1" fill="#ecfdf5"/>
            <circle cx="52" cy="43" r="2.2" fill="#10b981"/>
          </g>
        """,
    },
    {
        "id": "boids",
        "file": "boids.svg",
        "url": "https://github.com/MiniowaPM/Boids",
        "title": "BoidsGPU",
        "line1": "GPU flocking simulation in C++17",
        "line2": "with OpenGL 4.3 compute & SSBOs.",
        "tags": ["C++17", "OpenGL", "GLSL"],
        "tile_bg": "#071624",
        "tile_style": """
          .b1{animation:sw 4.2s ease-in-out infinite}
          .b2{animation:sw 4.2s ease-in-out -0.6s infinite}
          .b3{animation:sw 4.2s ease-in-out -1.3s infinite}
          .b4{animation:sw 4.2s ease-in-out -2.1s infinite}
          @keyframes sw{0%,100%{transform:translate(0,0)}50%{transform:translate(4px,-4px)}}
        """,
        "tile_content": """
          <defs>
            <path id="boid_p1" d="M12 78 C24 38, 62 18, 92 26"/>
            <path id="boid_p2" d="M8 62 C32 28, 64 26, 96 42"/>
            <path id="boid_p3" d="M16 90 C40 58, 68 42, 94 58"/>
          </defs>
          <g fill="none" stroke="#14b8a6" stroke-width="1" opacity="0.22" stroke-dasharray="3 3">
            <use href="#boid_p1"/><use href="#boid_p2"/><use href="#boid_p3"/>
          </g>
          <g class="b1">
            <polygon points="7,0 -4,-3.8 -2,0 -4,3.8" fill="#38bdf8">
              <animateMotion dur="3.6s" repeatCount="indefinite" rotate="auto" keyPoints="0;1" keyTimes="0;1" begin="-0.4s">
                <mpath href="#boid_p1"/>
              </animateMotion>
            </polygon>
            <polygon points="6.5,0 -3.5,-3.2 -1.8,0 -3.5,3.2" fill="#2dd4bf">
              <animateMotion dur="3.6s" repeatCount="indefinite" rotate="auto" keyPoints="0;1" keyTimes="0;1" begin="-1.6s">
                <mpath href="#boid_p1"/>
              </animateMotion>
            </polygon>
          </g>
          <g class="b2">
            <polygon points="7.5,0 -4.2,-4 -2,0 -4.2,4" fill="#7dd3fc">
              <animateMotion dur="3.2s" repeatCount="indefinite" rotate="auto" keyPoints="0;1" keyTimes="0;1" begin="-0.9s">
                <mpath href="#boid_p2"/>
              </animateMotion>
            </polygon>
            <polygon points="6,0 -3.4,-3 -1.6,0 -3.4,3" fill="#0ea5e9">
              <animateMotion dur="3.2s" repeatCount="indefinite" rotate="auto" keyPoints="0;1" keyTimes="0;1" begin="-2.2s">
                <mpath href="#boid_p2"/>
              </animateMotion>
            </polygon>
          </g>
          <g class="b3">
            <polygon points="6.5,0 -3.6,-3.4 -1.8,0 -3.6,3.4" fill="#2dd4bf">
              <animateMotion dur="4.0s" repeatCount="indefinite" rotate="auto" keyPoints="0;1" keyTimes="0;1" begin="-1.1s">
                <mpath href="#boid_p3"/>
              </animateMotion>
            </polygon>
            <polygon points="5.5,0 -3,-2.8 -1.5,0 -3,2.8" fill="#38bdf8" opacity="0.85">
              <animateMotion dur="4.0s" repeatCount="indefinite" rotate="auto" keyPoints="0;1" keyTimes="0;1" begin="-2.8s">
                <mpath href="#boid_p3"/>
              </animateMotion>
            </polygon>
          </g>
          <g class="b4" opacity="0.9">
            <polygon points="36,52 26,48 29,53 26,57" fill="#38bdf8"/>
            <polygon points="58,36 48,33 51,38 48,42" fill="#2dd4bf"/>
            <polygon points="72,48 63,45 66,49 63,53" fill="#7dd3fc"/>
            <polygon points="50,62 41,59 44,63 41,67" fill="#0ea5e9"/>
          </g>
        """,
    },
    {
        "id": "hubmi",
        "file": "hubmi.svg",
        "url": "https://github.com/MasterSun8/hubmi.pl",
        "title": "hubmi.pl",
        "line1": "Full-stack AI civic platform with",
        "line2": "semantic search & HackYeah 7.35/10.",
        "tags": ["Next.js", "PostgreSQL", "OpenAI"],
        "tile_bg": "#0b1629",
        "tile_style": """
          .n{animation:glow 3s ease-in-out infinite}.n2{animation-delay:.6s}.n3{animation-delay:1.2s}.n4{animation-delay:1.8s}
          @keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}
          .ln{stroke-dasharray:6 4;animation:flow 2.5s linear infinite}
          @keyframes flow{to{stroke-dashoffset:-20}}
        """,
        "tile_content": """
          <g class="ln" stroke="#38bdf8" stroke-width="1.8" opacity="0.65">
            <line x1="52" y1="52" x2="26" y2="28"/>
            <line x1="52" y1="52" x2="80" y2="30"/>
            <line x1="52" y1="52" x2="24" y2="74"/>
            <line x1="52" y1="52" x2="78" y2="76"/>
            <line x1="26" y1="28" x2="80" y2="30"/>
          </g>
          <circle class="n" cx="26" cy="28" r="7" fill="#0ea5e9"/>
          <circle class="n n2" cx="80" cy="30" r="7" fill="#2dd4bf"/>
          <circle class="n n3" cx="24" cy="74" r="7" fill="#38bdf8"/>
          <circle class="n n4" cx="78" cy="76" r="7" fill="#f59e0b"/>
          <circle cx="52" cy="52" r="12" fill="#0284c7" stroke="#bae6fd" stroke-width="2"/>
          <path d="M52 45 L54 50 L59 52 L54 54 L52 59 L50 54 L45 52 L50 50 Z" fill="#ffffff"/>
        """,
    },
    {
        "id": "drones",
        "file": "drones.svg",
        "url": "https://www.mikolajmolodecki.eu/projects/world-of-drones",
        "title": "World of Drones",
        "line1": "GlobalLogic IoT drone platform with",
        "line2": "edge CV pipelines & automated CI/CD.",
        "tags": ["IoT", "Edge AI", "CI/CD"],
        "tile_bg": "#091826",
        "tile_style": """
          .rot{animation:spin .9s linear infinite}
          .r1{transform-origin:28px 28px}.r2{transform-origin:76px 28px}
          .r3{transform-origin:28px 76px}.r4{transform-origin:76px 76px}
          @keyframes spin{to{transform:rotate(360deg)}}
          .scan{animation:sc 2.8s ease-in-out infinite}
          @keyframes sc{0%,100%{opacity:.3}50%{opacity:1}}
        """,
        "tile_content": """
          <g class="scan" stroke="#38bdf8" stroke-width="1.5" fill="none">
            <path d="M12 22 V12 H22 M82 12 H92 V22 M92 82 V92 H82 M22 92 H12 V82"/>
          </g>
          <path d="M28 28 L76 76 M76 28 L28 76" stroke="#64748b" stroke-width="4" stroke-linecap="round"/>
          <circle class="rot r1" cx="28" cy="28" r="13" fill="none" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="14 7"/>
          <circle class="rot r2" cx="76" cy="28" r="13" fill="none" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="14 7"/>
          <circle class="rot r3" cx="28" cy="76" r="13" fill="none" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="14 7"/>
          <circle class="rot r4" cx="76" cy="76" r="13" fill="none" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="14 7"/>
          <circle cx="28" cy="28" r="3" fill="#e0f2fe"/><circle cx="76" cy="28" r="3" fill="#e0f2fe"/>
          <circle cx="28" cy="76" r="3" fill="#e0f2fe"/><circle cx="76" cy="76" r="3" fill="#e0f2fe"/>
          <rect x="42" y="42" width="20" height="20" rx="6" fill="#0284c7" stroke="#7dd3fc" stroke-width="1.5"/>
          <circle cx="52" cy="52" r="4" fill="#e0f2fe"/>
        """,
    },
    {
        "id": "aleksy",
        "file": "aleksy.svg",
        "url": "https://github.com/MiniowaPM/voice-assistant",
        "title": "ALEKSY — Unit 01",
        "line1": "Fully offline Polish voice pipeline",
        "line2": "with local LLM & Whisper on Jetson.",
        "tags": ["Python", "Ollama", "Jetson"],
        "tile_bg": "#08161a",
        "tile_style": """
          .bar{transform-box:fill-box;transform-origin:center;animation:eq 1.5s ease-in-out infinite}
          .bar2{animation-delay:.2s}.bar3{animation-delay:.4s}.bar4{animation-delay:.15s}.bar5{animation-delay:.35s}
          @keyframes eq{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}
          .ring{transform-origin:52px 52px;animation:rp 2.8s ease-out infinite}
          @keyframes rp{0%{opacity:.7;transform:scale(.65)}100%{opacity:0;transform:scale(1.18)}}
        """,
        "tile_content": """
          <circle class="ring" cx="52" cy="52" r="36" fill="none" stroke="#2dd4bf" stroke-width="1.5"/>
          <circle cx="52" cy="52" r="32" fill="#0d252c" stroke="#14b8a6" stroke-width="1.5" opacity="0.9"/>
          <rect class="bar" x="30" y="38" width="6" height="28" rx="3" fill="#38bdf8"/>
          <rect class="bar bar2" x="40" y="31" width="6" height="42" rx="3" fill="#2dd4bf"/>
          <rect class="bar bar3" x="50" y="26" width="6" height="52" rx="3" fill="#7dd3fc"/>
          <rect class="bar bar4" x="60" y="31" width="6" height="42" rx="3" fill="#2dd4bf"/>
          <rect class="bar bar5" x="70" y="38" width="6" height="28" rx="3" fill="#38bdf8"/>
          <circle cx="88" cy="16" r="3.5" fill="#76b900"/>
        """,
    },
    {
        "id": "navigatorpm",
        "file": "navigatorpm.svg",
        "url": "https://github.com/KNI-PM-Szczecin/NavigatorPM",
        "title": "NavigatorPM",
        "line1": "Zero-latency indoor navigation with",
        "line2": "client-side graph pathfinding & QR.",
        "tags": ["Next.js", "TypeScript", "Algorithms"],
        "tile_bg": "#0c1929",
        "tile_style": """
          .rt{stroke-dasharray:125;stroke-dashoffset:125;animation:draw 4s ease-in-out infinite}
          @keyframes draw{0%{stroke-dashoffset:125}60%,88%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
        """,
        "tile_content": """
          <g fill="none" stroke="#2c4969" stroke-width="2.4">
            <rect x="12" y="12" width="80" height="80" rx="4"/>
            <path d="M12 44 H40 M60 44 H92 M40 12 V30 M60 60 V92 M12 70 H34"/>
          </g>
          <path class="rt" d="M22 82 V58 H50 V26 H78" fill="none" stroke="#2dd4bf" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="22" cy="82" r="5" fill="#38bdf8"/>
          <path d="M78 14 a8 8 0 0 1 8 8 c0 6 -8 14 -8 14 s-8 -8 -8 -14 a8 8 0 0 1 8 -8z" fill="#f43f5e"/>
          <circle cx="78" cy="22" r="3" fill="#0c1929"/>
        """,
    },
    {
        "id": "matrixcalc",
        "file": "matrixcalc.svg",
        "url": "https://github.com/MiniowaPM/MatrixCalc",
        "title": "MatrixCalc",
        "line1": "Native C++ linear algebra engine",
        "line2": "with custom memory management.",
        "tags": ["C++", "wxWidgets", "Algorithms"],
        "tile_bg": "#0a1626",
        "tile_style": """
          .d1{animation:hi 3s infinite}.d2{animation:hi 3s .4s infinite}.d3{animation:hi 3s .8s infinite}
          @keyframes hi{0%,100%{fill:#17324d}35%,60%{fill:#2dd4bf}}
        """,
        "tile_content": """
          <path d="M22 20 H15 V84 H22 M82 20 H89 V84 H82" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linecap="round"/>
          <rect class="d1" x="26" y="26" width="14" height="14" rx="3" fill="#17324d"/>
          <rect x="45" y="26" width="14" height="14" rx="3" fill="#17324d"/>
          <rect x="64" y="26" width="14" height="14" rx="3" fill="#17324d"/>
          <rect x="26" y="45" width="14" height="14" rx="3" fill="#17324d"/>
          <rect class="d2" x="45" y="45" width="14" height="14" rx="3" fill="#17324d"/>
          <rect x="64" y="45" width="14" height="14" rx="3" fill="#17324d"/>
          <rect x="26" y="64" width="14" height="14" rx="3" fill="#17324d"/>
          <rect x="45" y="64" width="14" height="14" rx="3" fill="#17324d"/>
          <rect class="d3" x="64" y="64" width="14" height="14" rx="3" fill="#17324d"/>
        """,
    },
    {
        "id": "ticketmaster",
        "file": "ticketmaster.svg",
        "url": "https://github.com/MiniowaPM/TicketMaster",
        "title": "TicketMaster",
        "line1": "Headless browser queue monitor with",
        "line2": "real-time scraping & instant alerts.",
        "tags": ["Python", "Playwright", "Automation"],
        "tile_bg": "#0c1726",
        "tile_style": """
          .dot{animation:ping 1.8s ease-in-out infinite}
          @keyframes ping{0%,100%{opacity:1;r:4}50%{opacity:.4;r:6}}
          .chk{stroke-dasharray:30;stroke-dashoffset:30;animation:ok 3.4s ease-in-out infinite}
          @keyframes ok{0%,15%{stroke-dashoffset:30}45%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:30}}
        """,
        "tile_content": """
          <path d="M16 32 H88 V45 A7 7 0 0 0 88 59 V72 H16 V59 A7 7 0 0 0 16 45 Z"
                fill="#112840" stroke="#38bdf8" stroke-width="2"/>
          <line x1="64" y1="34" x2="64" y2="70" stroke="#2c4e70" stroke-width="1.8" stroke-dasharray="4 3"/>
          <rect x="24" y="42" width="30" height="5" rx="2.5" fill="#38bdf8" opacity="0.8"/>
          <rect x="24" y="52" width="22" height="4" rx="2" fill="#64748b"/>
          <rect x="24" y="60" width="26" height="4" rx="2" fill="#475569"/>
          <path class="chk" d="M71 52 L75 56 L83 47" fill="none" stroke="#2dd4bf" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
          <circle class="dot" cx="84" cy="20" r="4" fill="#2dd4bf"/>
        """,
    },
]


def build_readme() -> str:
    rows = []
    for i in range(0, len(PROJECTS), 2):
        pair = PROJECTS[i : i + 2]
        links = "\n".join(
            f'  <a href="{p["url"]}"><img src="assets/{p["file"]}" width="49.3%" alt="{p["title"]}" /></a>'
            for p in pair
        )
        rows.append(f"<p>\n{links}\n</p>")

    cards_html = "\n".join(rows)
    stack_alt = "C++, C#, Java, Python, TypeScript, Unity, Flutter, React, Next.js, Spring, FastAPI, Django, PostgreSQL, Supabase, Firebase, Docker, CMake, Linux"
    return f"""<p align="center">
  <img width="100%" src="assets/header.svg" alt="Mikołaj Mołodecki — Software Engineer · 3D Simulation" />
</p>

<p align="center">
  <img src="assets/typing.svg" width="640" alt="Building production apps, backend systems &amp; 3D simulations." />
</p>

{cards_html}
<p>
  <a href="https://skillicons.dev"><img src="assets/stack.svg" width="65.7%" alt="{stack_alt}" /></a>
  <a href="https://www.mikolajmolodecki.eu"><img src="assets/site.svg" width="32.9%" alt="mikolajmolodecki.eu" /></a>
</p>

<img width="100%" src="assets/footer.svg" alt="" />
"""


def build_preview_html(readme_html: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>MiniowaPM — GitHub Profile README Preview</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 32px 16px;
      background: #0d1117;
      color: #e6edf3;
      font-family: {FONT_FAMILY};
      display: flex;
      justify-content: center;
    }}
    .gh-readme {{
      width: 100%;
      max-width: 896px;
      background: #0d1117;
      border: 1px solid #30363d;
      border-radius: 8px;
      padding: 24px 32px;
    }}
    .gh-header {{
      font-size: 12px;
      color: #8b949e;
      margin-bottom: 16px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }}
    .gh-readme p {{
      margin: 0 0 8px 0;
      line-height: 0;
    }}
    .gh-readme a {{
      text-decoration: none;
    }}
    .gh-readme img {{
      max-width: 100%;
      vertical-align: middle;
    }}
  </style>
</head>
<body>
  <main class="gh-readme">
    <div class="gh-header">MiniowaPM / README.md</div>
    {readme_html}
  </main>
</body>
</html>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    (ASSETS / "header.svg").write_text(build_header_svg(), encoding="utf-8")
    (ASSETS / "footer.svg").write_text(build_footer_svg(), encoding="utf-8")

    for p in PROJECTS:
        svg = build_card_svg(
            card_id=p["id"],
            title=p["title"],
            line1=p["line1"],
            line2=p["line2"],
            tags=p["tags"],
            tile_bg=p["tile_bg"],
            tile_style=p["tile_style"],
            tile_content=p["tile_content"],
        )
        (ASSETS / p["file"]).write_text(svg, encoding="utf-8")

    (ASSETS / "stack.svg").write_text(build_stack_svg(), encoding="utf-8")
    (ASSETS / "site.svg").write_text(build_site_svg(), encoding="utf-8")

    readme = build_readme()
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    (ROOT / "preview.html").write_text(build_preview_html(readme), encoding="utf-8")

    print(f"Generated {len(PROJECTS)} project cards + header, footer, stack, site, README.md, preview.html in {ROOT}")


if __name__ == "__main__":
    main()
