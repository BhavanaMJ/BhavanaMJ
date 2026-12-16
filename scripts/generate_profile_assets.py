#!/usr/bin/env python3
"""Generate custom animated SVG assets for BHAVANA.EXE GitHub Profile."""

from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
HEADERS = ASSETS / "headers"
PROJECTS = ASSETS / "projects"

for d in (ASSETS, HEADERS, PROJECTS):
    d.mkdir(parents=True, exist_ok=True)

FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"


def write_svg(path: Path, content: str) -> None:
    path.write_text(content.strip() + "\n", encoding="utf-8")


def gen_hero() -> None:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" width="900" height="300" role="img" aria-label="Bhavana M J — AI/ML Engineer Hero Banner">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#080B16"/>
      <stop offset="60%" stop-color="#0E1428"/>
      <stop offset="100%" stop-color="#11172A"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="50%" stop-color="#22D3EE"/>
      <stop offset="100%" stop-color="#C4B5FD"/>
    </linearGradient>
    <radialGradient id="glowViolet" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#22D3EE" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M 30 0 L 0 0 0 30" fill="none" stroke="#1E293B" stroke-width="0.6" stroke-opacity="0.45"/>
    </pattern>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .role-cycle {{ opacity: 0; animation: cycle 12s infinite; }}
      .r1 {{ animation-delay: 0s; }}
      .r2 {{ animation-delay: 3s; }}
      .r3 {{ animation-delay: 6s; }}
      .r4 {{ animation-delay: 9s; }}
      @keyframes cycle {{
        0% {{ opacity: 0; transform: translateY(4px); }}
        6% {{ opacity: 1; transform: translateY(0px); }}
        22% {{ opacity: 1; transform: translateY(0px); }}
        27% {{ opacity: 0; transform: translateY(-4px); }}
        100% {{ opacity: 0; }}
      }}
      .cursor {{ animation: blink 1s step-end infinite, cursorMove 12s infinite; }}
      @keyframes blink {{ 0%, 50% {{ opacity: 1; }} 51%, 100% {{ opacity: 0; }} }}
      @keyframes cursorMove {{
        0%, 24% {{ transform: translateX(0px); }}
        25%, 49% {{ transform: translateX(132px); }}
        50%, 74% {{ transform: translateX(44px); }}
        75%, 100% {{ transform: translateX(44px); }}
      }}
    </style>
  </defs>

  <rect width="900" height="300" rx="14" fill="url(#bgGrad)"/>
  <rect width="900" height="300" rx="14" fill="url(#grid)"/>
  <circle cx="720" cy="95" r="170" fill="url(#glowViolet)"/>
  <circle cx="200" cy="240" r="140" fill="url(#glowCyan)"/>
  <rect x="1" y="1" width="898" height="298" rx="13" fill="none" stroke="#1E293B" stroke-width="1.5"/>

  <!-- Top terminal bar -->
  <rect x="1" y="1" width="898" height="36" rx="13" fill="#0B1020" fill-opacity="0.9"/>
  <line x1="1" y1="37" x2="899" y2="37" stroke="#1E293B" stroke-width="1"/>
  <circle cx="24" cy="19" r="5" fill="#EF4444" fill-opacity="0.85"/>
  <circle cx="42" cy="19" r="5" fill="#F59E0B" fill-opacity="0.85"/>
  <circle cx="60" cy="19" r="5" fill="#10B981" fill-opacity="0.85"/>
  <text x="84" y="23" class="mono" font-size="12" fill="#94A3B8">bhavana@ai-lab:~$</text>
  <text x="218" y="23" class="mono" font-size="12" fill="#22D3EE">./launch_workspace.sh --mode=ai-systems</text>
  <circle cx="826" cy="19" r="4" fill="#22D3EE">
    <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="838" y="23" class="mono" font-size="11" fill="#C4B5FD">ONLINE</text>

  <!-- Neural network constellation (right side) -->
  <g stroke="#8B5CF6" stroke-opacity="0.35" stroke-width="1.1" fill="none">
    <line x1="650" y1="95" x2="735" y2="75"/>
    <line x1="650" y1="95" x2="735" y2="145"/>
    <line x1="650" y1="175" x2="735" y2="145"/>
    <line x1="650" y1="175" x2="735" y2="215"/>
    <line x1="735" y1="75" x2="825" y2="115"/>
    <line x1="735" y1="145" x2="825" y2="115"/>
    <line x1="735" y1="145" x2="825" y2="185"/>
    <line x1="735" y1="215" x2="825" y2="185"/>
  </g>
  <g>
    <circle cx="650" cy="95" r="4.5" fill="#22D3EE"><animate attributeName="r" values="4;6;4" dur="3.4s" repeatCount="indefinite"/></circle>
    <circle cx="650" cy="175" r="4.5" fill="#8B5CF6"><animate attributeName="r" values="4;5.5;4" dur="4s" repeatCount="indefinite"/></circle>
    <circle cx="735" cy="75" r="5" fill="#C4B5FD"/>
    <circle cx="735" cy="145" r="6" fill="#22D3EE"><animate attributeName="opacity" values="0.6;1;0.6" dur="2.6s" repeatCount="indefinite"/></circle>
    <circle cx="735" cy="215" r="4.5" fill="#8B5CF6"/>
    <circle cx="825" cy="115" r="5.5" fill="#8B5CF6"><animate attributeName="r" values="5;6.8;5" dur="3.1s" repeatCount="indefinite"/></circle>
    <circle cx="825" cy="185" r="5" fill="#22D3EE"/>
  </g>

  <!-- Main identity typography -->
  <text x="48" y="96" class="mono" font-size="13" letter-spacing="3" fill="#22D3EE">BHAVANA.EXE // DIGITAL WORKSPACE</text>
  <text x="46" y="148" class="sans" font-size="44" font-weight="800" letter-spacing="1.5" fill="#E5E7EB">BHAVANA M J</text>
  <rect x="48" y="162" width="240" height="3" rx="1.5" fill="url(#accentGrad)">
    <animate attributeName="width" values="180;260;180" dur="5s" repeatCount="indefinite"/>
  </rect>

  <!-- Cycling role -->
  <text x="48" y="198" class="mono" font-size="18" font-weight="700" fill="#C4B5FD">&gt;</text>
  <g transform="translate(68, 198)">
    <text class="mono role-cycle r1" font-size="18" font-weight="600" fill="#22D3EE">AI/ML Engineer</text>
    <text class="mono role-cycle r2" font-size="18" font-weight="600" fill="#22D3EE">Computer Vision Enthusiast</text>
    <text class="mono role-cycle r3" font-size="18" font-weight="600" fill="#22D3EE">AI Systems Builder</text>
    <text class="mono role-cycle r4" font-size="18" font-weight="600" fill="#22D3EE">Software Developer</text>
  </g>
  <rect x="228" y="182" width="9" height="19" fill="#8B5CF6" class="cursor"/>

  <text x="48" y="236" class="sans" font-size="15" fill="#94A3B8">Building intelligent systems, AI-powered applications, and practical software.</text>
  <text x="48" y="268" class="mono" font-size="12" fill="#8B5CF6">BENGALURU, INDIA  ·  FASTAPI  ·  PYTORCH  ·  COMPUTER VISION  ·  LOCAL-FIRST AI</text>
</svg>'''
    write_svg(ASSETS / "hero.svg", svg)


def gen_terminal() -> None:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" width="900" height="300" role="img" aria-label="Animated Terminal Introduction">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; font-size: 13.5px; }}
      .cmd {{ fill: #22D3EE; font-weight: 600; }}
      .prompt {{ fill: #8B5CF6; font-weight: 700; }}
      .out {{ fill: #E5E7EB; }}
      .muted {{ fill: #94A3B8; }}
      .line {{ opacity: 0; animation: reveal 0.45s ease-out forwards; }}
      .l1 {{ animation-delay: 0.2s; }}
      .l2 {{ animation-delay: 0.9s; }}
      .l3 {{ animation-delay: 1.6s; }}
      .l4 {{ animation-delay: 2.3s; }}
      .l5 {{ animation-delay: 3.0s; }}
      .l6 {{ animation-delay: 3.7s; }}
      .cursor {{ animation: blink 1s step-end infinite; }}
      @keyframes reveal {{ from {{ opacity: 0; transform: translateY(4px); }} to {{ opacity: 1; transform: translateY(0); }} }}
      @keyframes blink {{ 0%, 50% {{ opacity: 1; }} 51%, 100% {{ opacity: 0; }} }}
    </style>
  </defs>

  <rect width="900" height="300" rx="12" fill="#0D1224"/>
  <rect x="1" y="1" width="898" height="298" rx="11" fill="none" stroke="#1E293B" stroke-width="1.5"/>
  <rect x="1" y="1" width="898" height="34" rx="11" fill="#11172A"/>
  <line x1="1" y1="35" x2="899" y2="35" stroke="#1E293B" stroke-width="1"/>
  <circle cx="22" cy="18" r="5" fill="#EF4444" fill-opacity="0.85"/>
  <circle cx="40" cy="18" r="5" fill="#F59E0B" fill-opacity="0.85"/>
  <circle cx="58" cy="18" r="5" fill="#10B981" fill-opacity="0.85"/>
  <text x="450" y="22" text-anchor="middle" class="mono muted" font-size="12">bhavana@ai-lab: ~/workspace — zsh</text>

  <g class="mono line l1" transform="translate(28, 68)">
    <text class="prompt">bhavana@ai-lab:~$</text>
    <text x="148" class="cmd">whoami</text>
    <text y="22" class="out">Bhavana M J  —  Early-Career Software &amp; AI/ML Engineer</text>
  </g>

  <g class="mono line l2" transform="translate(28, 118)">
    <text class="prompt">bhavana@ai-lab:~$</text>
    <text x="148" class="cmd">cat role.txt</text>
    <text y="22" class="out">AI/ML Engineer  |  Software Developer  |  AI Systems Builder</text>
  </g>

  <g class="mono line l3" transform="translate(28, 168)">
    <text class="prompt">bhavana@ai-lab:~$</text>
    <text x="148" class="cmd">echo $LOCATION</text>
    <text y="22" class="out">Bengaluru, India</text>
  </g>

  <g class="mono line l4" transform="translate(28, 218)">
    <text class="prompt">bhavana@ai-lab:~$</text>
    <text x="148" class="cmd">ls interests/</text>
    <text y="22" class="out">artificial-intelligence/   computer-vision/   ai-agents/   local-first-ai/   backend-systems/</text>
  </g>

  <g class="mono line l5" transform="translate(28, 268)">
    <text class="prompt">bhavana@ai-lab:~$</text>
    <text x="148" class="cmd">./status --focus</text>
    <text x="284" class="muted" font-size="12.5">"Designing, testing, and documenting end-to-end AI-powered software."</text>
    <rect x="812" y="-12" width="8" height="16" fill="#22D3EE" class="cursor"/>
  </g>
</svg>'''
    write_svg(ASSETS / "terminal.svg", svg)


def gen_header(filename: str, index: str, title: str, subtitle: str) -> None:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 54" width="900" height="54" role="img" aria-label="{html.escape(title)}">
  <defs>
    <linearGradient id="hgrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8B5CF6"/>
      <stop offset="50%" stop-color="#22D3EE"/>
      <stop offset="100%" stop-color="#080B16" stop-opacity="0"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>
  <rect width="900" height="54" rx="8" fill="#0E1428"/>
  <rect x="0.5" y="0.5" width="899" height="53" rx="7.5" fill="none" stroke="#1E293B"/>
  <rect x="0" y="0" width="4" height="54" rx="2" fill="#8B5CF6"/>
  <text x="20" y="23" class="mono" font-size="11" fill="#22D3EE" letter-spacing="1.5">{html.escape(index)}</text>
  <text x="20" y="42" class="sans" font-size="18" font-weight="700" fill="#E5E7EB" letter-spacing="0.8">{html.escape(title)}</text>
  <text x="880" y="33" text-anchor="end" class="mono" font-size="11" fill="#94A3B8">{html.escape(subtitle)}</text>
  <line x1="20" y1="52" x2="480" y2="52" stroke="url(#hgrad)" stroke-width="2">
    <animate attributeName="x2" values="260;620;260" dur="6s" repeatCount="indefinite"/>
  </line>
</svg>'''
    write_svg(HEADERS / filename, svg)


def gen_marquee() -> None:
    row1 = [
        ("Python", "#22D3EE"), ("Java", "#C4B5FD"), ("C", "#94A3B8"),
        ("TypeScript", "#22D3EE"), ("JavaScript", "#C4B5FD"), ("SQL", "#8B5CF6"),
        ("PyTorch", "#22D3EE"), ("TensorFlow", "#8B5CF6"), ("scikit-learn", "#C4B5FD"),
        ("pandas", "#22D3EE"), ("NumPy", "#8B5CF6"), ("OpenCV", "#22D3EE"), ("YOLOv8", "#C4B5FD"),
    ]
    row2 = [
        ("FastAPI", "#22D3EE"), ("Django", "#8B5CF6"), ("Node.js", "#C4B5FD"),
        ("React", "#22D3EE"), ("Next.js", "#C4B5FD"), ("Flutter", "#22D3EE"),
        ("Dart", "#8B5CF6"), ("Tauri", "#C4B5FD"), ("PostgreSQL", "#22D3EE"),
        ("SQLite", "#8B5CF6"), ("MySQL", "#C4B5FD"), ("Docker", "#22D3EE"),
        ("Git", "#8B5CF6"), ("GitHub Actions", "#C4B5FD"),
    ]

    def build_track(items, y, cls):
        pills = []
        x = 0
        for label, color in items * 2:
            w = max(84, len(label) * 9 + 34)
            pills.append(
                f'<g transform="translate({x}, {y})">'
                f'<rect width="{w}" height="34" rx="7" fill="#11172A" stroke="#1E293B" stroke-width="1.2"/>'
                f'<circle cx="14" cy="17" r="3.5" fill="{color}"/>'
                f'<text x="26" y="21" class="mono" font-size="12.5" fill="#E5E7EB">{html.escape(label)}</text>'
                f'</g>'
            )
            x += w + 12
        return "\n    ".join(pills), x // 2

    t1, w1 = build_track(row1, 56, "m1")
    t2, w2 = build_track(row2, 112, "m2")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 172" width="900" height="172" role="img" aria-label="Animated Technology Stack Marquee">
  <defs>
    <clipPath id="clipBox"><rect x="12" y="12" width="876" height="148" rx="10"/></clipPath>
    <linearGradient id="fadeL" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#080B16"/>
      <stop offset="100%" stop-color="#080B16" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fadeR" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#080B16" stop-opacity="0"/>
      <stop offset="100%" stop-color="#080B16"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .m1 {{ animation: scrollL 34s linear infinite; }}
      .m2 {{ animation: scrollR 38s linear infinite; }}
      @keyframes scrollL {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{w1}px); }} }}
      @keyframes scrollR {{ from {{ transform: translateX(-{w2}px); }} to {{ transform: translateX(0); }} }}
    </style>
  </defs>
  <rect width="900" height="172" rx="12" fill="#080B16" stroke="#1E293B" stroke-width="1.5"/>
  <text x="24" y="34" class="mono" font-size="11.5" fill="#94A3B8">CORE_LANGUAGES · AI_ML · COMPUTER_VISION · BACKEND · FRONTEND · MOBILE_DESKTOP · DATABASES · INFRA</text>
  <g clip-path="url(#clipBox)">
    <g class="m1">{t1}</g>
    <g class="m2">{t2}</g>
  </g>
  <rect x="12" y="44" width="54" height="116" fill="url(#fadeL)"/>
  <rect x="834" y="44" width="54" height="116" fill="url(#fadeR)"/>
</svg>'''
    write_svg(ASSETS / "tech-marquee.svg", svg)


def gen_project_cards() -> None:
    cards = [
        ("tess.svg", "TESS", "PERSONAL AI OS & AGENT LAYER",
         "FastAPI · Flutter · Tauri · Ollama · Supabase",
         '''<circle cx="345" cy="78" r="34" fill="none" stroke="#8B5CF6" stroke-width="1.5" stroke-dasharray="6 4">
              <animateTransform attributeName="transform" type="rotate" from="0 345 78" to="360 345 78" dur="14s" repeatCount="indefinite"/>
            </circle>
            <circle cx="345" cy="78" r="20" fill="#11172A" stroke="#22D3EE" stroke-width="1.8"/>
            <circle cx="345" cy="78" r="6" fill="#22D3EE"><animate attributeName="r" values="5;8;5" dur="2.5s" repeatCount="indefinite"/></circle>'''),
        ("adb.svg", "ADB", "AUTONOMOUS DATASET BUILDER",
         "FastAPI · SQLAlchemy · LLM Gateway · React/TS",
         '''<rect x="295" y="46" width="28" height="22" rx="4" fill="#11172A" stroke="#8B5CF6"/>
            <rect x="355" y="46" width="28" height="22" rx="4" fill="#11172A" stroke="#22D3EE"/>
            <rect x="325" y="88" width="28" height="22" rx="4" fill="#11172A" stroke="#C4B5FD"/>
            <path d="M323 57 L355 57 M309 68 L332 88 M369 68 L346 88" stroke="#22D3EE" stroke-width="1.4" stroke-dasharray="4 3">
              <animate attributeName="stroke-dashoffset" values="14;0" dur="1.8s" repeatCount="indefinite"/>
            </path>'''),
        ("pantograph.svg", "PANTOGRAPH WEAR", "TWO-STAGE CV DETECTION PIPELINE",
         "PyTorch · YOLOv8 · EfficientNet-B3 · Flask",
         '''<rect x="296" y="42" width="92" height="68" rx="6" fill="#0B1020" stroke="#1E293B"/>
            <rect x="312" y="54" width="60" height="44" fill="none" stroke="#22D3EE" stroke-width="1.6" stroke-dasharray="5 3"/>
            <line x1="298" y1="54" x2="386" y2="54" stroke="#8B5CF6" stroke-width="1.8">
              <animate attributeName="y1" values="46;104;46" dur="3.2s" repeatCount="indefinite"/>
              <animate attributeName="y2" values="46;104;46" dur="3.2s" repeatCount="indefinite"/>
            </line>'''),
        ("genveda.svg", "GENVEDA", "EDUCATIONAL SKIN LESION API",
         "Django DRF · TensorFlow · MobileNetV2 · OpenCV",
         '''<circle cx="344" cy="76" r="30" fill="#0B1020" stroke="#8B5CF6" stroke-width="1.6"/>
            <circle cx="344" cy="76" r="14" fill="none" stroke="#22D3EE" stroke-width="1.5" stroke-dasharray="4 3">
              <animateTransform attributeName="transform" type="rotate" from="360 344 76" to="0 344 76" dur="10s" repeatCount="indefinite"/>
            </circle>
            <line x1="344" y1="40" x2="344" y2="112" stroke="#1E293B"/>
            <line x1="308" y1="76" x2="380" y2="76" stroke="#1E293B"/>'''),
        ("launchify.svg", "LAUNCHIFY BACKEND", "AI STARTUP PLANNING ENGINE",
         "FastAPI · OpenRouter · python-pptx · JWT",
         '''<path d="M298 102 L322 86 L346 90 L378 52" fill="none" stroke="#22D3EE" stroke-width="2.2" stroke-linecap="round"/>
            <circle cx="378" cy="52" r="5" fill="#8B5CF6"><animate attributeName="r" values="4;7;4" dur="2.2s" repeatCount="indefinite"/></circle>
            <circle cx="322" cy="86" r="3.5" fill="#C4B5FD"/>
            <circle cx="346" cy="90" r="3.5" fill="#C4B5FD"/>'''),
        ("rotaract.svg", "ROTARACT PORTAL", "DISTRICT MANAGEMENT PLATFORM",
         "Next.js 16 · React 19 · TypeScript · Supabase · Clerk",
         '''<circle cx="342" cy="76" r="7" fill="#22D3EE"/>
            <circle cx="312" cy="54" r="4.5" fill="#8B5CF6"/>
            <circle cx="372" cy="54" r="4.5" fill="#8B5CF6"/>
            <circle cx="312" cy="98" r="4.5" fill="#C4B5FD"/>
            <circle cx="372" cy="98" r="4.5" fill="#C4B5FD"/>
            <g stroke="#1E293B" stroke-width="1.4">
              <line x1="342" y1="76" x2="312" y2="54"/><line x1="342" y1="76" x2="372" y2="54"/>
              <line x1="342" y1="76" x2="312" y2="98"/><line x1="342" y1="76" x2="372" y2="98"/>
            </g>'''),
    ]
    for fname, title, sub, stack, graphic in cards:
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 156" width="420" height="156" role="img" aria-label="{html.escape(title)}">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>
  <rect width="420" height="156" rx="11" fill="#0D1224"/>
  <rect x="1" y="1" width="418" height="154" rx="10" fill="none" stroke="#1E293B" stroke-width="1.4"/>
  <rect x="16" y="18" width="38" height="3" rx="1.5" fill="#22D3EE"/>
  <text x="16" y="42" class="sans" font-size="18" font-weight="700" fill="#E5E7EB">{html.escape(title)}</text>
  <text x="16" y="62" class="mono" font-size="10.5" fill="#C4B5FD" letter-spacing="0.8">{html.escape(sub)}</text>
  <text x="16" y="128" class="mono" font-size="10.5" fill="#94A3B8">{html.escape(stack)}</text>
  {graphic}
</svg>'''
        write_svg(PROJECTS / fname, svg)


def gen_roadmap() -> None:
    items = [
        ("Machine Learning Foundations", "ACTIVE", "#22D3EE"),
        ("Python Engineering & Testing", "ACTIVE", "#22D3EE"),
        ("Mathematics for ML", "STUDYING", "#8B5CF6"),
        ("Deep Learning & Vision", "BUILDING", "#C4B5FD"),
        ("Japanese Language", "LEARNING", "#8B5CF6"),
        ("Technical Speaking & Writing", "PRACTICING", "#C4B5FD"),
    ]
    rows = []
    for idx, (label, status, color) in enumerate(items):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 432
        y = 54 + row * 48
        rows.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect width="416" height="36" rx="7" fill="#11172A" stroke="#1E293B"/>'
            f'<circle cx="16" cy="18" r="4" fill="{color}"><animate attributeName="opacity" values="1;0.35;1" dur="2.6s" repeatCount="indefinite"/></circle>'
            f'<text x="30" y="22" class="sans" font-size="13" fill="#E5E7EB">{html.escape(label)}</text>'
            f'<rect x="314" y="8" width="88" height="20" rx="4" fill="#080B16" stroke="{color}" stroke-opacity="0.6"/>'
            f'<text x="358" y="21.5" text-anchor="middle" class="mono" font-size="10" fill="{color}">{status}</text>'
            f'</g>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 212" width="900" height="212" role="img" aria-label="CURRENTLY_UPGRADING.md">
  <defs>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
    </style>
  </defs>
  <rect width="900" height="212" rx="12" fill="#0D1224" stroke="#1E293B" stroke-width="1.5"/>
  <text x="24" y="32" class="mono" font-size="12" fill="#22D3EE">$ cat CURRENTLY_UPGRADING.md</text>
  <text x="876" y="32" text-anchor="end" class="mono" font-size="11" fill="#94A3B8">CONTINUOUS LEARNING LOG</text>
  {"".join(rows)}
</svg>'''
    write_svg(ASSETS / "roadmap.svg", svg)


def gen_footer() -> None:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 116" width="900" height="116" role="img" aria-label="Bhavana M J Footer">
  <defs>
    <linearGradient id="waveGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.65"/>
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0.65"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .cursor {{ animation: blink 1s step-end infinite, cursorMove 12s infinite; }}
      @keyframes blink {{ 0%, 50% {{ opacity: 1; }} 51%, 100% {{ opacity: 0; }} }}
      @keyframes cursorMove {{
        0%, 24% {{ transform: translateX(0px); }}
        25%, 49% {{ transform: translateX(132px); }}
        50%, 74% {{ transform: translateX(44px); }}
        75%, 100% {{ transform: translateX(44px); }}
      }}
    </style>
  </defs>
  <rect width="900" height="116" rx="12" fill="#080B16"/>
  <path d="M0 32 Q 225 6, 450 32 T 900 32" fill="none" stroke="url(#waveGrad)" stroke-width="2">
    <animate attributeName="d"
      values="M0 32 Q 225 6, 450 32 T 900 32; M0 32 Q 225 56, 450 32 T 900 32; M0 32 Q 225 6, 450 32 T 900 32"
      dur="6s" repeatCount="indefinite"/>
  </path>
  <text x="440" y="72" text-anchor="middle" class="mono" font-size="15" fill="#E5E7EB">$ echo <tspan fill="#22D3EE">"Let's build something intelligent."</tspan></text>
  <rect x="642" y="58" width="8" height="16" fill="#8B5CF6" class="cursor"/>
  <text x="450" y="98" text-anchor="middle" class="mono" font-size="11" fill="#94A3B8">BHAVANA.EXE  ·  BENGALURU, INDIA  ·  GITHUB.COM/BHAVANAMJ</text>
</svg>'''
    write_svg(ASSETS / "footer.svg", svg)


if __name__ == "__main__":
    gen_hero()
    gen_terminal()
    gen_header("system-profile.svg", "01 // SYSTEM_PROFILE", "SYSTEM PROFILE", "AI/ML ENGINEER · SOFTWARE DEVELOPER")
    gen_header("about-me.svg", "02 // ARCHITECTURE", "ABOUT ME & ENGINEERING PHILOSOPHY", "LOCAL-FIRST · TESTED · MAINTAINABLE")
    gen_header("tech-stack.svg", "03 // RUNTIME_STACK", "TECHNOLOGY STACK", "VERIFIED ACROSS REPOSITORIES")
    gen_header("featured-projects.svg", "04 // DEPLOYED_SYSTEMS", "FEATURED PROJECTS", "6 CORE ENGINEERING SHOWCASES")
    gen_header("currently-building.svg", "05 // UPGRADE_QUEUE", "CURRENTLY_UPGRADING.md", "ACTIVE LEARNING & GROWTH")
    gen_header("github-activity.svg", "06 // TELEMETRY", "GITHUB ACTIVITY", "REAL DATA · AUTO-UPDATED")
    gen_header("connect.svg", "07 // HANDSHAKE", "CONNECT WITH ME", "LINKEDIN · EMAIL · GITHUB")
    gen_marquee()
    gen_project_cards()
    gen_roadmap()
    gen_footer()
    print("Generated all custom SVG assets successfully.")

