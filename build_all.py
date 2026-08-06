# build_all.py - Complete compiler for all 50 templates + index.html showcase

import os
from builder_core import get_shared_head, get_shared_css, get_shared_js
from builder_data import TEMPLATES
from builder_widgets import render_widget

def generate_template_html(tpl):
    theme = tpl.get("default_theme", "dark-neon")
    font = tpl.get("default_font", "Inter")
    title = tpl.get("name")
    
    # Pre-process text to avoid backslashes inside f-string expressions
    raw_sample = tpl.get('textbox_default', '')
    safe_sample = raw_sample.replace('"', '&quot;').replace('\\', '\\\\')
    
    # Render features
    features_html = ""
    for f in tpl.get("features", []):
        features_html += f"""
        <div class="card">
          <div class="card-icon"><i class="fa-solid {f['icon']}"></i></div>
          <span style="font-size: 0.75rem; color: var(--color-primary); font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; display: inline-block; margin-bottom: 6px;">{f['tag']}</span>
          <h3>{f['title']}</h3>
          <p style="color: var(--text-muted); font-size: 0.95rem;">{f['desc']}</p>
        </div>
        """

    widget_html = render_widget(tpl.get("widget_type", "stats_metrics"), tpl)
    shared_css_code = get_shared_css()
    shared_js_code = get_shared_js()

    brand_name = tpl['name'].split('—')[0].split('&')[0].strip()
    cta_first = tpl['hero_cta_primary'].split()[0]

    html = f"""<!DOCTYPE html>
<html lang="en" data-theme="{theme}" data-font="{font.lower().replace(' ', '-')}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — Interactive HTML+JS Template</title>
  <!-- Google Fonts Preload -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;900&family=Fira+Code:wght@400;600;700&family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@300;400;600;700;800&family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Poppins:wght@300;400;600;700;800&family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
  <!-- FontAwesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <style>
{shared_css_code}
  </style>
</head>
<body>

  <!-- FLOATING INTERACTIVE CONTROLS BAR -->
  <aside class="global-controls-bar" aria-label="Template Controls">
    <div class="control-group">
      <span class="control-label"><i class="fa-solid fa-palette"></i> Theme:</span>
      <select class="control-select" id="themeSelector" onchange="changeTheme(this.value)">
        <option value="dark-neon" {"selected" if theme=="dark-neon" else ""}>Dark Neon</option>
        <option value="cyberpunk" {"selected" if theme=="cyberpunk" else ""}>Cyberpunk</option>
        <option value="glassmorphism" {"selected" if theme=="glassmorphism" else ""}>Glassmorphism</option>
        <option value="luxury-gold" {"selected" if theme=="luxury-gold" else ""}>Luxury Gold</option>
        <option value="sunset-aura" {"selected" if theme=="sunset-aura" else ""}>Sunset Aura</option>
        <option value="emerald-matrix" {"selected" if theme=="emerald-matrix" else ""}>Emerald Matrix</option>
        <option value="retro-synthwave" {"selected" if theme=="retro-synthwave" else ""}>Retro Synthwave</option>
        <option value="clean-light" {"selected" if theme=="clean-light" else ""}>Clean Light</option>
      </select>
    </div>

    <div class="control-group">
      <span class="control-label"><i class="fa-solid fa-font"></i> Font:</span>
      <select class="control-select" id="fontSelector" onchange="changeFont(this.value)">
        <option value="inter" {"selected" if font=="Inter" else ""}>Inter</option>
        <option value="space-grotesk" {"selected" if font=="Space Grotesk" else ""}>Space Grotesk</option>
        <option value="outfit" {"selected" if font=="Outfit" else ""}>Outfit</option>
        <option value="playfair-display" {"selected" if font=="Playfair Display" else ""}>Playfair Display</option>
        <option value="cinzel" {"selected" if font=="Cinzel" else ""}>Cinzel</option>
        <option value="plus-jakarta-sans" {"selected" if font=="Plus Jakarta Sans" else ""}>Plus Jakarta</option>
        <option value="fira-code" {"selected" if font=="Fira Code" else ""}>Fira Code</option>
        <option value="syne" {"selected" if font=="Syne" else ""}>Syne</option>
        <option value="poppins" {"selected" if font=="Poppins" else ""}>Poppins</option>
      </select>
    </div>

    <div class="control-group">
      <span class="control-label"><i class="fa-solid fa-wand-magic-sparkles"></i> Glow:</span>
      <select class="control-select" onchange="changeGlow(this.value)">
        <option value="high">High Glow</option>
        <option value="ultra">Ultra Neon</option>
        <option value="low">Subtle Glow</option>
        <option value="off">Glow Off</option>
      </select>
    </div>

    <a href="index.html" class="gallery-link-btn" title="Back to All 50 Templates">
      <i class="fa-solid fa-grid-2"></i> All 50 Templates
    </a>
  </aside>

  <!-- NAVBAR -->
  <header class="navbar">
    <div class="container nav-inner">
      <a href="index.html" class="brand-logo">
        <div class="brand-icon-box"><i class="fa-solid fa-cube"></i></div>
        <span>{brand_name}</span>
      </a>

      <nav>
        <ul class="nav-menu">
          <li><a href="#hero" class="nav-link active">Overview</a></li>
          <li><a href="#features" class="nav-link">Capabilities</a></li>
          <li><a href="#interactive" class="nav-link">Interactive Lab</a></li>
          <li><a href="#effects" class="nav-link">UI Showcase</a></li>
        </ul>
      </nav>

      <div class="nav-actions">
        <button class="btn btn-neon-outline" onclick="showToast('Documentation modal opened!')"><i class="fa-solid fa-book"></i> Docs</button>
        <button class="btn btn-glow-primary" onclick="showToast('Action triggered!')"><i class="fa-solid fa-bolt"></i> {cta_first}</button>
      </div>
    </div>
  </header>

  <!-- MAIN WRAPPER -->
  <main class="container">

    <!-- HERO SECTION -->
    <section class="hero-section" id="hero">
      <div class="hero-grid">
        <div class="hero-content">
          <div class="badge-pill">
            <span class="pulse-dot"></span>
            <span>{tpl['badge']}</span>
          </div>

          <h1 class="heading-glow"><span class="heading-gradient">{tpl['hero_title']}</span></h1>

          <p class="hero-description">{tpl['hero_subtitle']}</p>

          <div class="hero-btn-group">
            <button class="btn btn-glow-primary" onclick="showToast('{tpl['hero_cta_primary']} initiated!')">
              <i class="fa-solid fa-circle-play"></i> {tpl['hero_cta_primary']}
            </button>
            <button class="btn btn-glass" onclick="showToast('Interactive preview loaded!')">
              <i class="fa-solid fa-compass"></i> {tpl['hero_cta_secondary']}
            </button>
            <button class="btn btn-neon-outline" onclick="showToast('Code copied to clipboard!')">
              <i class="fa-solid fa-code"></i> Copy HTML
            </button>
          </div>
        </div>

        <!-- HERO RESIZABLE IMAGE PLACEHOLDER -->
        <div>
          <div class="resizable-image-card">
            <div class="image-card-header">
              <div style="font-weight: 700; font-size: 0.95rem; color: var(--text-main); display: flex; align-items: center; gap: 8px;">
                <i class="fa-solid fa-expand" style="color: var(--color-primary);"></i> Resizable Media Box
              </div>
              <div class="dimension-badge"><i class="fa-solid fa-ruler-combined"></i> <span>540 × 340 px</span></div>
            </div>

            <div class="image-toolbar">
              <span style="font-size: 0.75rem; color: var(--text-muted); margin-right: 4px;">Size:</span>
              <button class="tool-btn" data-preset="s">S (320)</button>
              <button class="tool-btn active" data-preset="m">M (540)</button>
              <button class="tool-btn" data-preset="l">L (820)</button>
              <button class="tool-btn" data-preset="full">Full (100%)</button>
              <span style="font-size: 0.75rem; color: var(--text-muted); margin: 0 4px 0 8px;">Ratio:</span>
              <button class="tool-btn" data-preset="16-9">16:9</button>
              <button class="tool-btn" data-preset="4-3">4:3</button>
              <button class="tool-btn" data-preset="1-1">1:1</button>
            </div>

            <div class="resizable-container" style="width: 100%; height: 340px; margin-top: 12px;">
              <img class="placeholder-img" src="{tpl['hero_image_url']}" alt="{tpl['hero_image_title']}">
              <div class="placeholder-overlay-grid"></div>
              <div class="placeholder-center-label">
                <i class="fa-solid fa-images"></i>
                <span style="font-weight: 600; font-size: 0.95rem;">{tpl['hero_image_title']}</span>
                <span style="font-size: 0.78rem; opacity: 0.8; font-family: 'Fira Code', monospace;">Drag bottom-right handle ↘ to resize</span>
              </div>
              <div class="resize-handle" title="Drag to resize width and height">
                <i class="fa-solid fa-up-right-and-down-left-from-center"></i>
              </div>
            </div>

            <div class="image-switcher-bar">
              <span style="color: var(--text-muted);"><i class="fa-solid fa-link"></i> Image URL:</span>
              <input type="text" class="image-url-input" value="{tpl['hero_image_url']}" placeholder="Paste any image URL...">
              <button class="tool-btn" onclick="this.previousElementSibling.dispatchEvent(new Event('change'))">Update</button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- INTERACTIVE DOMAIN TEXT BOX COMPONENT -->
    <section style="margin: 20px 0;">
      <div class="interactive-textbox-card">
        <div class="textbox-header">
          <div class="textbox-title">
            <i class="fa-solid fa-pen-to-square" style="color: var(--color-primary);"></i>
            <span>{tpl['textbox_label']}</span>
          </div>

          <div class="textbox-meta-bar">
            <div class="meta-item">Chars: <span class="meta-val char-count">0</span></div>
            <div class="meta-item">Words: <span class="meta-val word-count">0</span></div>
            <div class="meta-item">Est: <span class="meta-val read-time">1 min read</span></div>
          </div>
        </div>

        <div class="textbox-toolbar">
          <button class="tb-tool-btn" data-act="copy"><i class="fa-regular fa-copy"></i> Copy Text</button>
          <button class="tb-tool-btn" data-act="upper"><i class="fa-solid fa-font"></i> UPPERCASE</button>
          <button class="tb-tool-btn" data-act="lower"><i class="fa-solid fa-font-case"></i> lowercase</button>
          <button class="tb-tool-btn" data-act="sample" data-sample="{safe_sample}"><i class="fa-solid fa-rotate-left"></i> Reset Sample</button>
          <button class="tb-tool-btn" data-act="clear"><i class="fa-regular fa-trash-can"></i> Clear</button>
        </div>

        <textarea class="interactive-textarea" rows="4">{tpl['textbox_default']}</textarea>
      </div>
    </section>

    <!-- FEATURE CAPABILITIES GRID -->
    <section id="features" style="margin: 50px 0;">
      <div style="text-align: center; margin-bottom: 36px;">
        <span class="badge-pill"><i class="fa-solid fa-cubes"></i> Core Architectural Highlights</span>
        <h2>Engineered for Demanding Standards</h2>
        <p style="color: var(--text-muted); max-width: 580px; margin: 0 auto;">Designed with robust micro-interactions, responsive typography scales, and customizable theme layers.</p>
      </div>

      <div class="grid-3">
        {features_html}
      </div>
    </section>

    <!-- DOMAIN-SPECIFIC INTERACTIVE WIDGET -->
    <section id="interactive" style="margin: 60px 0;">
      {widget_html}
    </section>

    <!-- MASTER BUTTONS & EFFECTS SHOWCASE LAB -->
    <section id="effects" style="margin: 60px 0;">
      <div class="effects-lab-section">
        <div class="effects-lab-header">
          <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;">
            <div>
              <span class="badge-pill"><i class="fa-solid fa-wand-magic-sparkles"></i> Design System Elements</span>
              <h3 style="margin: 0;">Interactive Buttons, Headings & Glow Matrix</h3>
            </div>
            <span style="font-size: 0.82rem; color: var(--text-muted); font-family: 'Fira Code', monospace;">Click any button to trigger interactive ripple</span>
          </div>
        </div>

        <div style="display: flex; flex-wrap: wrap; gap: 16px; align-items: center; margin-bottom: 24px;">
          <button class="btn btn-glow-primary"><i class="fa-solid fa-bolt"></i> Primary Glow</button>
          <button class="btn btn-glow-secondary"><i class="fa-solid fa-heart"></i> Secondary Neon</button>
          <button class="btn btn-neon-outline"><i class="fa-solid fa-terminal"></i> Neon Outline</button>
          <button class="btn btn-gradient"><i class="fa-solid fa-wand-magic"></i> Gradient Shimmer</button>
          <button class="btn btn-3d"><i class="fa-solid fa-cube"></i> Tactile 3D Press</button>
          <button class="btn btn-glass"><i class="fa-solid fa-layer-group"></i> Frosted Glass</button>
          <button class="btn btn-icon" title="Share"><i class="fa-solid fa-share-nodes"></i></button>
          <button class="btn btn-icon" title="Bookmark"><i class="fa-solid fa-bookmark"></i></button>
          <button class="btn btn-icon" title="Settings"><i class="fa-solid fa-gear"></i></button>
        </div>

        <div style="background: var(--bg-surface-elevated); padding: 18px; border-radius: var(--radius-md); border: 1px solid var(--border-color);">
          <div style="font-size: 0.85rem; font-weight: 700; color: var(--text-muted); margin-bottom: 8px;">TYPOGRAPHY HIERARCHY TEST</div>
          <div style="display: flex; flex-direction: column; gap: 8px;">
            <h2 style="margin: 0;" class="heading-gradient">Heading 2 Gradient Text Treatment</h2>
            <h3 style="margin: 0;" class="heading-glow">Heading 3 with Glowing Text Shadow</h3>
            <h4 style="margin: 0; color: var(--color-accent);">Heading 4 Accent Color with High Contrast</h4>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <div class="brand-logo" style="margin-bottom: 14px;">
            <div class="brand-icon-box"><i class="fa-solid fa-cube"></i></div>
            <span>{brand_name}</span>
          </div>
          <p style="color: var(--text-muted); font-size: 0.9rem; max-width: 320px; margin-bottom: 16px;">
            Built with pure HTML, CSS variables, and vanilla JavaScript. 100% self-contained single-file template.
          </p>
          <div style="display: flex; gap: 10px;">
            <a href="#" class="btn-icon" style="width: 36px; height: 36px;"><i class="fa-brands fa-github"></i></a>
            <a href="#" class="btn-icon" style="width: 36px; height: 36px;"><i class="fa-brands fa-x-twitter"></i></a>
            <a href="#" class="btn-icon" style="width: 36px; height: 36px;"><i class="fa-brands fa-discord"></i></a>
          </div>
        </div>

        <div class="footer-col">
          <h4>Navigation</h4>
          <ul class="footer-links">
            <li><a href="#hero">Overview</a></li>
            <li><a href="#features">Features</a></li>
            <li><a href="#interactive">Interactive Lab</a></li>
            <li><a href="#effects">UI Showcase</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Templates Kit</h4>
          <ul class="footer-links">
            <li><a href="index.html">All 50 Templates</a></li>
            <li><a href="01-saas-hero-glow.html">01. SaaS AI Copilot</a></li>
            <li><a href="09-luxury-watch-boutique.html">09. Luxury Boutique</a></li>
            <li><a href="50-interactive-style-guide-system.html">50. Master Style Guide</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Newsletter Updates</h4>
          <p style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 12px;">Get notified when new templates and UI components drop.</p>
          <div style="display: flex; gap: 8px;">
            <input type="email" placeholder="Enter your email..." style="flex: 1; background: var(--bg-surface-elevated); border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 8px 12px; color: var(--text-main); font-family: inherit; font-size: 0.85rem; outline: none;">
            <button class="btn btn-glow-primary" style="padding: 8px 16px; font-size: 0.85rem;" onclick="showToast('Subscribed to newsletter!', 'fa-envelope-circle-check')">Join</button>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div>© 2026 Interactive Templates Collection. All rights reserved. Self-contained HTML+JS files.</div>
        <div style="display: flex; gap: 16px;">
          <a href="index.html" style="color: var(--color-primary);"><i class="fa-solid fa-arrow-left"></i> Back to Templates Gallery</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- STANDALONE JS ENGINE -->
  <script>
{shared_js_code}
  </script>
</body>
</html>
"""
    return html

def generate_index_html():
    templates_cards = ""
    for tpl in TEMPLATES:
        t_id = tpl["id"]
        slug = tpl["slug"]
        name = tpl["name"]
        cat = tpl["category"]
        theme = tpl["default_theme"]
        font = tpl["default_font"]
        img = tpl["hero_image_url"]
        desc = tpl["hero_subtitle"]
        clean_cat = cat.lower().replace(' & ', '-').replace(' ', '-')
        theme_title = theme.replace('-', ' ').title()

        templates_cards += f"""
        <div class="tpl-card" data-cat="{clean_cat}" data-title="{name.lower()}" data-id="{t_id}">
          <div class="tpl-thumb-wrap">
            <img src="{img}" alt="{name}" class="tpl-thumb" loading="lazy">
            <div class="tpl-badge">{t_id}</div>
            <div class="tpl-theme-tag">{theme_title}</div>
            <div class="tpl-overlay-actions">
              <a href="{slug}.html" class="btn btn-glow-primary" style="font-size: 0.85rem; padding: 8px 16px;"><i class="fa-solid fa-arrow-up-right-from-square"></i> Open Live</a>
              <button class="btn btn-glass" style="font-size: 0.85rem; padding: 8px 16px;" onclick="previewModal('{slug}.html', '{name}')"><i class="fa-solid fa-eye"></i> Quick Preview</button>
            </div>
          </div>
          <div class="tpl-info">
            <span class="tpl-cat-pill">{cat}</span>
            <h3 class="tpl-title"><a href="{slug}.html">{t_id}. {name}</a></h3>
            <p class="tpl-desc">{desc}</p>
            <div class="tpl-meta-features">
              <span><i class="fa-solid fa-font"></i> {font}</span>
              <span><i class="fa-solid fa-expand"></i> Resizable Img</span>
              <span><i class="fa-solid fa-pen-to-square"></i> Live Textbox</span>
              <span><i class="fa-solid fa-wand-magic-sparkles"></i> 8 Themes</span>
            </div>
            <div class="tpl-card-footer">
              <a href="{slug}.html" class="btn btn-neon-outline" style="width: 100%; font-size: 0.85rem; padding: 8px;"><i class="fa-solid fa-play"></i> Launch Template #{t_id}</a>
            </div>
          </div>
        </div>
        """

    shared_css_code = get_shared_css()
    shared_js_code = get_shared_js()

    index_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark-neon" data-font="inter">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>50 Interactive HTML+JS Templates Suite — Master Gallery</title>
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;900&family=Fira+Code:wght@400;600;700&family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@300;400;600;700;800&family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Poppins:wght@300;400;600;700;800&family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
  <!-- FontAwesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <style>
{shared_css_code}

    /* Master Showcase Specific Styles */
    .hero-banner {{
      text-align: center;
      padding: 60px 0 30px;
      position: relative;
    }}
    .hero-banner h1 {{
      font-size: clamp(2.6rem, 5.5vw, 4.2rem);
      margin-bottom: 16px;
    }}
    .hero-banner p {{
      font-size: 1.2rem;
      color: var(--text-muted);
      max-width: 780px;
      margin: 0 auto 32px;
    }}

    .filter-bar-sticky {{
      position: sticky;
      top: 80px;
      z-index: 90;
      background: var(--bg-glass);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      padding: 14px 20px;
      margin: 24px 0 40px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.4), var(--glow-primary);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }}
    .search-box-wrap {{
      display: flex;
      align-items: center;
      gap: 10px;
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-full);
      padding: 8px 16px;
      flex: 1;
      min-width: 260px;
      max-width: 420px;
    }}
    .search-input {{
      background: transparent;
      border: none;
      color: var(--text-main);
      font-family: inherit;
      font-size: 0.9rem;
      width: 100%;
      outline: none;
    }}
    .category-pills {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .cat-btn {{
      background: var(--bg-surface-elevated);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-full);
      padding: 6px 14px;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}
    .cat-btn:hover, .cat-btn.active {{
      background: var(--color-primary);
      color: var(--text-inverse);
      border-color: var(--color-primary);
      box-shadow: var(--glow-primary);
    }}

    .tpl-gallery-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
      gap: 28px;
      margin-bottom: 60px;
    }}
    .tpl-card {{
      background: var(--bg-surface);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: var(--transition-smooth);
      position: relative;
    }}
    .tpl-card:hover {{
      transform: translateY(-6px);
      border-color: var(--color-primary);
      box-shadow: 0 20px 40px rgba(0,0,0,0.5), var(--glow-primary);
    }}
    .tpl-thumb-wrap {{
      position: relative;
      height: 200px;
      overflow: hidden;
      background: #000;
    }}
    .tpl-thumb {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.4s ease;
    }}
    .tpl-card:hover .tpl-thumb {{
      transform: scale(1.06);
    }}
    .tpl-badge {{
      position: absolute;
      top: 12px;
      left: 12px;
      background: rgba(0,0,0,0.75);
      backdrop-filter: blur(8px);
      color: var(--color-primary);
      font-family: 'Fira Code', monospace;
      font-weight: 700;
      font-size: 0.8rem;
      padding: 4px 10px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-color);
    }}
    .tpl-theme-tag {{
      position: absolute;
      top: 12px;
      right: 12px;
      background: var(--color-primary);
      color: var(--text-inverse);
      font-size: 0.72rem;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: var(--radius-full);
    }}
    .tpl-overlay-actions {{
      position: absolute;
      inset: 0;
      background: rgba(0,0,0,0.75);
      backdrop-filter: blur(4px);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 10px;
      opacity: 0;
      transition: opacity 0.3s ease;
    }}
    .tpl-card:hover .tpl-overlay-actions {{
      opacity: 1;
    }}

    .tpl-info {{
      padding: 20px;
      display: flex;
      flex-direction: column;
      flex: 1;
    }}
    .tpl-cat-pill {{
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--color-primary);
      margin-bottom: 6px;
    }}
    .tpl-title {{
      font-size: 1.15rem;
      margin-bottom: 8px;
      line-height: 1.3;
    }}
    .tpl-desc {{
      font-size: 0.88rem;
      color: var(--text-muted);
      line-height: 1.5;
      margin-bottom: 16px;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}
    .tpl-meta-features {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 0.75rem;
      color: var(--text-muted);
      margin-bottom: 18px;
      font-family: 'Fira Code', monospace;
    }}
    .tpl-meta-features span {{
      background: var(--bg-surface-elevated);
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid rgba(255,255,255,0.06);
    }}
    .tpl-card-footer {{
      margin-top: auto;
      border-top: 1px solid rgba(255,255,255,0.06);
      padding-top: 14px;
    }}

    /* Modal Preview */
    .preview-modal {{
      position: fixed;
      inset: 0;
      background: rgba(0,0,0,0.85);
      backdrop-filter: blur(12px);
      z-index: 99999;
      display: none;
      flex-direction: column;
      padding: 20px;
    }}
    .modal-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
      color: #fff;
    }}
    .modal-viewport {{
      flex: 1;
      background: #000;
      border-radius: var(--radius-md);
      overflow: hidden;
      border: 1px solid var(--border-color);
      display: flex;
      justify-content: center;
      align-items: center;
    }}
    .modal-iframe {{
      width: 100%;
      height: 100%;
      border: none;
      background: #0b0f19;
      transition: width 0.3s ease;
    }}
  </style>
</head>
<body>

  <!-- FLOATING CONTROLS -->
  <aside class="global-controls-bar">
    <div class="control-group">
      <span class="control-label"><i class="fa-solid fa-palette"></i> Master Theme:</span>
      <select class="control-select" onchange="changeTheme(this.value)">
        <option value="dark-neon">Dark Neon</option>
        <option value="cyberpunk">Cyberpunk</option>
        <option value="glassmorphism">Glassmorphism</option>
        <option value="luxury-gold">Luxury Gold</option>
        <option value="sunset-aura">Sunset Aura</option>
        <option value="emerald-matrix">Emerald Matrix</option>
        <option value="retro-synthwave">Retro Synthwave</option>
        <option value="clean-light">Clean Light</option>
      </select>
    </div>
    <div class="control-group">
      <span class="control-label"><i class="fa-solid fa-wand-magic-sparkles"></i> Glow:</span>
      <select class="control-select" onchange="changeGlow(this.value)">
        <option value="high">High Glow</option>
        <option value="ultra">Ultra Neon</option>
        <option value="low">Subtle</option>
        <option value="off">Off</option>
      </select>
    </div>
    <div style="font-size: 0.85rem; font-weight: 700; color: var(--color-primary); background: rgba(var(--color-primary-rgb),0.15); padding: 4px 10px; border-radius: var(--radius-full); border: 1px solid var(--border-color);">
      ⚡ 50 Complete Templates Ready
    </div>
  </aside>

  <!-- NAVBAR -->
  <header class="navbar">
    <div class="container nav-inner">
      <div class="brand-logo">
        <div class="brand-icon-box"><i class="fa-solid fa-layer-group"></i></div>
        <span>50 Templates Suite</span>
      </div>

      <div class="nav-actions">
        <button class="btn btn-neon-outline" onclick="scrollToGallery()"><i class="fa-solid fa-grid-2"></i> Browse All 50</button>
        <a href="50-interactive-style-guide-system.html" class="btn btn-glow-primary"><i class="fa-solid fa-swatchbook"></i> Master Style Guide</a>
      </div>
    </div>
  </header>

  <!-- MAIN CONTAINER -->
  <main class="container">

    <!-- HERO INTRO -->
    <section class="hero-banner">
      <div class="badge-pill">
        <span class="pulse-dot"></span>
        <span>✨ 50 Standalone HTML + JS (All-in-One) Single-File Templates</span>
      </div>

      <h1 class="heading-glow">
        The Ultimate <span class="heading-gradient">50 Interactive Templates</span> Collection
      </h1>

      <p>
        Every template is built in a <strong>single self-contained HTML file</strong> featuring interactive buttons, typography systems, curated color palettes, <strong>8 premade themes</strong>, glow micro-effects, <strong>resizable image placeholders</strong>, and live interactive textboxes.
      </p>

      <div style="display: flex; justify-content: center; gap: 16px; flex-wrap: wrap;">
        <button class="btn btn-glow-primary" onclick="scrollToGallery()"><i class="fa-solid fa-rocket"></i> Explore 50 Templates</button>
        <a href="01-saas-hero-glow.html" class="btn btn-glass"><i class="fa-solid fa-play"></i> Open Template #01</a>
        <a href="44-component-button-library.html" class="btn btn-neon-outline"><i class="fa-solid fa-cube"></i> Button Micro-Interactions</a>
      </div>
    </section>

    <!-- KEY FEATURES OVERVIEW -->
    <section class="grid-4" style="margin: 20px 0 40px;">
      <div class="card" style="padding: 20px; text-align: center;">
        <div class="card-icon" style="margin: 0 auto 12px;"><i class="fa-solid fa-cube"></i></div>
        <h4 style="margin-bottom: 6px;">Single-File HTML+JS</h4>
        <p style="font-size: 0.85rem; color: var(--text-muted);">Zero build steps. Zero npm dependencies. Ready to run anywhere.</p>
      </div>

      <div class="card" style="padding: 20px; text-align: center;">
        <div class="card-icon" style="margin: 0 auto 12px;"><i class="fa-solid fa-palette"></i></div>
        <h4 style="margin-bottom: 6px;">8 Premade Themes</h4>
        <p style="font-size: 0.85rem; color: var(--text-muted);">Dark Neon, Cyberpunk, Glassmorphism, Luxury Gold, Sunset, Matrix & more.</p>
      </div>

      <div class="card" style="padding: 20px; text-align: center;">
        <div class="card-icon" style="margin: 0 auto 12px;"><i class="fa-solid fa-expand"></i></div>
        <h4 style="margin-bottom: 6px;">Resizable Images</h4>
        <p style="font-size: 0.85rem; color: var(--text-muted);">Interactive drag-to-resize handles, aspect ratios, and live px indicators.</p>
      </div>

      <div class="card" style="padding: 20px; text-align: center;">
        <div class="card-icon" style="margin: 0 auto 12px;"><i class="fa-solid fa-pen-to-square"></i></div>
        <h4 style="margin-bottom: 6px;">Live Textboxes</h4>
        <p style="font-size: 0.85rem; color: var(--text-muted);">Real-time word & char counters, copy-to-clipboard, and formatting tools.</p>
      </div>
    </section>

    <!-- SEARCH & FILTER TOOLBAR -->
    <section class="filter-bar-sticky" id="gallerySection">
      <div class="search-box-wrap">
        <i class="fa-solid fa-magnifying-glass" style="color: var(--color-primary);"></i>
        <input type="text" id="tplSearchInput" class="search-input" placeholder="Search 50 templates by name, keyword, tech...">
      </div>

      <div class="category-pills" id="categoryPills">
        <button class="cat-btn active" data-filter="all">All (50)</button>
        <button class="cat-btn" data-filter="saas-ai">SaaS & AI</button>
        <button class="cat-btn" data-filter="devtools-apis">DevTools & APIs</button>
        <button class="cat-btn" data-filter="fintech-web3">Fintech & Web3</button>
        <button class="cat-btn" data-filter="e-commerce">E-Commerce</button>
        <button class="cat-btn" data-filter="creative-design">Creative & Design</button>
        <button class="cat-btn" data-filter="dashboards-iot">Dashboards</button>
        <button class="cat-btn" data-filter="marketing-media">Marketing</button>
        <button class="cat-btn" data-filter="editorial-education">Editorial</button>
        <button class="cat-btn" data-filter="ui-tools-labs">UI Tools & Labs</button>
      </div>
    </section>

    <!-- 50 TEMPLATES GRID -->
    <section class="tpl-gallery-grid" id="templatesGrid">
      {templates_cards}
    </section>

  </main>

  <!-- QUICK PREVIEW MODAL -->
  <div class="preview-modal" id="previewModal">
    <div class="modal-header">
      <div style="display: flex; align-items: center; gap: 12px;">
        <span style="font-weight: 700; font-size: 1.1rem;" id="modalTitle">Template Preview</span>
        <div style="display: flex; gap: 6px;">
          <button class="tool-btn active" onclick="setDevice('100%')"><i class="fa-solid fa-desktop"></i> Desktop</button>
          <button class="tool-btn" onclick="setDevice('768px')"><i class="fa-solid fa-tablet-screen-button"></i> Tablet</button>
          <button class="tool-btn" onclick="setDevice('390px')"><i class="fa-solid fa-mobile-screen"></i> Mobile</button>
        </div>
      </div>
      <div style="display: flex; align-items: center; gap: 10px;">
        <a id="modalOpenDirect" href="#" target="_blank" class="btn btn-glow-primary" style="padding: 6px 14px; font-size: 0.8rem;"><i class="fa-solid fa-arrow-up-right-from-square"></i> Open Full Screen</a>
        <button class="btn btn-icon" onclick="closePreviewModal()"><i class="fa-solid fa-xmark"></i></button>
      </div>
    </div>
    <div class="modal-viewport">
      <iframe class="modal-iframe" id="modalIframe" src=""></iframe>
    </div>
  </div>

  <!-- FOOTER -->
  <footer class="footer">
    <div class="container footer-bottom" style="border: none; padding-top: 0;">
      <div>50 Templates Suite • Built with modern HTML5, CSS Variables, and JavaScript.</div>
      <div>Designed for developers, creators, agencies, and UI designers.</div>
    </div>
  </footer>

  <!-- GALLERY JAVASCRIPT -->
  <script>
{shared_js_code}

    function scrollToGallery() {{
      document.getElementById('gallerySection').scrollIntoView({{ behavior: 'smooth' }});
    }}

    // Search and Category Filter Logic
    const searchInput = document.getElementById('tplSearchInput');
    const catButtons = document.querySelectorAll('#categoryPills .cat-btn');
    const cards = document.querySelectorAll('.tpl-card');

    function filterTemplates() {{
      const query = searchInput.value.toLowerCase().trim();
      const activeCat = document.querySelector('#categoryPills .cat-btn.active').dataset.filter;

      let visibleCount = 0;
      cards.forEach(card => {{
        const title = card.dataset.title;
        const cat = card.dataset.cat;
        const id = card.dataset.id;

        const matchesQuery = !query || title.includes(query) || id.includes(query) || cat.includes(query);
        const matchesCat = activeCat === 'all' || cat.includes(activeCat);

        if (matchesQuery && matchesCat) {{
          card.style.display = 'flex';
          visibleCount++;
        }} else {{
          card.style.display = 'none';
        }}
      }});
    }}

    if (searchInput) {{
      searchInput.addEventListener('input', filterTemplates);
    }}

    catButtons.forEach(btn => {{
      btn.addEventListener('click', () => {{
        catButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        filterTemplates();
      }});
    }});

    // Modal Preview Logic
    function previewModal(url, title) {{
      const modal = document.getElementById('previewModal');
      const iframe = document.getElementById('modalIframe');
      const modalTitle = document.getElementById('modalTitle');
      const modalOpenDirect = document.getElementById('modalOpenDirect');

      modalTitle.textContent = title;
      iframe.src = url;
      modalOpenDirect.href = url;
      modal.style.display = 'flex';
    }}

    function closePreviewModal() {{
      const modal = document.getElementById('previewModal');
      const iframe = document.getElementById('modalIframe');
      modal.style.display = 'none';
      iframe.src = '';
    }}

    function setDevice(w) {{
      const iframe = document.getElementById('modalIframe');
      iframe.style.width = w;
      document.querySelectorAll('.preview-modal .tool-btn').forEach(b => b.classList.remove('active'));
      event.currentTarget.classList.add('active');
    }}
  </script>
</body>
</html>
"""
    return index_html

def build_all():
    print(f"Building {len(TEMPLATES)} templates...")
    for tpl in TEMPLATES:
        slug = tpl["slug"]
        filename = f"{slug}.html"
        content = generate_template_html(tpl)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  ✓ Created {filename}")

    # Build index.html
    print("Building master index.html showcase...")
    index_content = generate_index_html()
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index_content)
    print("  ✓ Created index.html")

    print(f"\nSuccessfully generated {len(TEMPLATES)} template HTML files + index.html!")

if __name__ == "__main__":
    build_all()
