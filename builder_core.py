# builder_core.py - Core styles, scripts, and layout framework

def get_shared_head(title, default_font="Inter"):
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark-neon" data-font="{default_font.lower().replace(' ', '-')}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — Interactive HTML+JS Template</title>
  <!-- Google Fonts Preload -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;900&family=Fira+Code:wght@400;600;700&family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@300;400;600;700;800&family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Poppins:wght@300;400;600;700;800&family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
  <!-- FontAwesome for crisp icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <style>
"""

def get_shared_css():
    return """
    /* ==========================================================================
       1. CSS VARIABLES & PREMADE THEMES
       ========================================================================== */
    :root {
      /* Base Theme: Dark Neon (Default) */
      --bg-base: #0b0f19;
      --bg-surface: #111827;
      --bg-surface-elevated: #1f2937;
      --bg-glass: rgba(17, 24, 39, 0.75);
      --border-color: rgba(99, 102, 241, 0.25);
      --border-focus: #6366f1;
      --text-main: #f9fafb;
      --text-muted: #9ca3af;
      --text-inverse: #0b0f19;
      
      --color-primary: #6366f1;
      --color-primary-rgb: 99, 102, 241;
      --color-secondary: #ec4899;
      --color-secondary-rgb: 236, 72, 153;
      --color-accent: #06b6d4;
      --color-accent-rgb: 6, 182, 212;
      --color-success: #10b981;
      --color-warning: #f59e0b;
      
      --glow-primary: 0 0 25px rgba(99, 102, 241, 0.6);
      --glow-secondary: 0 0 25px rgba(236, 72, 153, 0.6);
      --glow-accent: 0 0 25px rgba(6, 182, 212, 0.6);
      --glow-text: 0 0 16px rgba(99, 102, 241, 0.8);
      --glow-spread: 25px;
      --glow-opacity: 0.6;
      
      --radius-sm: 8px;
      --radius-md: 14px;
      --radius-lg: 22px;
      --radius-full: 9999px;
      
      --transition-smooth: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      --font-active: 'Inter', sans-serif;
    }

    /* Cyberpunk Theme */
    [data-theme="cyberpunk"] {
      --bg-base: #060814;
      --bg-surface: #0e1126;
      --bg-surface-elevated: #161b3d;
      --bg-glass: rgba(14, 17, 38, 0.82);
      --border-color: rgba(0, 240, 255, 0.3);
      --border-focus: #00f0ff;
      --text-main: #ffffff;
      --text-muted: #8b9bb4;
      --text-inverse: #060814;
      --color-primary: #00f0ff;
      --color-primary-rgb: 0, 240, 255;
      --color-secondary: #ff007f;
      --color-secondary-rgb: 255, 0, 127;
      --color-accent: #ffe600;
      --color-accent-rgb: 255, 230, 0;
      --glow-primary: 0 0 30px rgba(0, 240, 255, 0.7);
      --glow-secondary: 0 0 30px rgba(255, 0, 127, 0.7);
      --glow-accent: 0 0 30px rgba(255, 230, 0, 0.7);
      --glow-text: 0 0 18px rgba(0, 240, 255, 0.85);
    }

    /* Glassmorphism Frost Theme */
    [data-theme="glassmorphism"] {
      --bg-base: #0f172a;
      --bg-surface: rgba(30, 41, 59, 0.65);
      --bg-surface-elevated: rgba(51, 65, 85, 0.75);
      --bg-glass: rgba(30, 41, 59, 0.5);
      --border-color: rgba(255, 255, 255, 0.18);
      --border-focus: #38bdf8;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --text-inverse: #0f172a;
      --color-primary: #38bdf8;
      --color-primary-rgb: 56, 189, 248;
      --color-secondary: #818cf8;
      --color-secondary-rgb: 129, 140, 248;
      --color-accent: #34d399;
      --color-accent-rgb: 52, 211, 153;
      --glow-primary: 0 0 25px rgba(56, 189, 248, 0.5);
      --glow-secondary: 0 0 25px rgba(129, 140, 248, 0.5);
      --glow-accent: 0 0 25px rgba(52, 211, 153, 0.5);
      --glow-text: 0 0 14px rgba(56, 189, 248, 0.7);
    }

    /* Luxury Gold Theme */
    [data-theme="luxury-gold"] {
      --bg-base: #0a0a0c;
      --bg-surface: #141418;
      --bg-surface-elevated: #22222a;
      --bg-glass: rgba(20, 20, 24, 0.85);
      --border-color: rgba(212, 175, 55, 0.28);
      --border-focus: #d4af37;
      --text-main: #fefcf5;
      --text-muted: #a69f8c;
      --text-inverse: #0a0a0c;
      --color-primary: #d4af37;
      --color-primary-rgb: 212, 175, 55;
      --color-secondary: #f3e5ab;
      --color-secondary-rgb: 243, 229, 171;
      --color-accent: #e5c158;
      --color-accent-rgb: 229, 193, 88;
      --glow-primary: 0 0 28px rgba(212, 175, 55, 0.6);
      --glow-secondary: 0 0 28px rgba(243, 229, 171, 0.5);
      --glow-accent: 0 0 28px rgba(229, 193, 88, 0.5);
      --glow-text: 0 0 16px rgba(212, 175, 55, 0.8);
    }

    /* Sunset Aura Theme */
    [data-theme="sunset-aura"] {
      --bg-base: #140d1e;
      --bg-surface: #221533;
      --bg-surface-elevated: #35214e;
      --bg-glass: rgba(34, 21, 51, 0.8);
      --border-color: rgba(255, 107, 107, 0.3);
      --border-focus: #ff6b6b;
      --text-main: #fff5f5;
      --text-muted: #bda8be;
      --text-inverse: #140d1e;
      --color-primary: #ff6b6b;
      --color-primary-rgb: 255, 107, 107;
      --color-secondary: #feca57;
      --color-secondary-rgb: 254, 202, 87;
      --color-accent: #ff9ff3;
      --color-accent-rgb: 255, 159, 243;
      --glow-primary: 0 0 28px rgba(255, 107, 107, 0.65);
      --glow-secondary: 0 0 28px rgba(254, 202, 87, 0.6);
      --glow-accent: 0 0 28px rgba(255, 159, 243, 0.6);
      --glow-text: 0 0 16px rgba(255, 107, 107, 0.8);
    }

    /* Emerald Matrix Theme */
    [data-theme="emerald-matrix"] {
      --bg-base: #03140c;
      --bg-surface: #092317;
      --bg-surface-elevated: #113826;
      --bg-glass: rgba(9, 35, 23, 0.82);
      --border-color: rgba(16, 185, 129, 0.3);
      --border-focus: #10b981;
      --text-main: #ecfdf5;
      --text-muted: #86b99f;
      --text-inverse: #03140c;
      --color-primary: #10b981;
      --color-primary-rgb: 16, 185, 129;
      --color-secondary: #06b6d4;
      --color-secondary-rgb: 6, 182, 212;
      --color-accent: #a7f3d0;
      --color-accent-rgb: 167, 243, 208;
      --glow-primary: 0 0 28px rgba(16, 185, 129, 0.65);
      --glow-secondary: 0 0 28px rgba(6, 182, 212, 0.6);
      --glow-accent: 0 0 28px rgba(167, 243, 208, 0.5);
      --glow-text: 0 0 16px rgba(16, 185, 129, 0.8);
    }

    /* Retro Synthwave Theme */
    [data-theme="retro-synthwave"] {
      --bg-base: #11052c;
      --bg-surface: #1e0b4a;
      --bg-surface-elevated: #2f126f;
      --bg-glass: rgba(30, 11, 74, 0.82);
      --border-color: rgba(244, 63, 94, 0.35);
      --border-focus: #f43f5e;
      --text-main: #fff0f5;
      --text-muted: #b9a4c8;
      --text-inverse: #11052c;
      --color-primary: #f43f5e;
      --color-primary-rgb: 244, 63, 94;
      --color-secondary: #8b5cf6;
      --color-secondary-rgb: 139, 92, 246;
      --color-accent: #00f0ff;
      --color-accent-rgb: 0, 240, 255;
      --glow-primary: 0 0 30px rgba(244, 63, 94, 0.7);
      --glow-secondary: 0 0 30px rgba(139, 92, 246, 0.65);
      --glow-accent: 0 0 30px rgba(0, 240, 255, 0.65);
      --glow-text: 0 0 18px rgba(244, 63, 94, 0.85);
    }

    /* Clean Minimal Light Theme */
    [data-theme="clean-light"] {
      --bg-base: #f8fafc;
      --bg-surface: #ffffff;
      --bg-surface-elevated: #f1f5f9;
      --bg-glass: rgba(255, 255, 255, 0.85);
      --border-color: rgba(203, 213, 225, 0.8);
      --border-focus: #2563eb;
      --text-main: #0f172a;
      --text-muted: #64748b;
      --text-inverse: #ffffff;
      --color-primary: #2563eb;
      --color-primary-rgb: 37, 99, 235;
      --color-secondary: #7c3aed;
      --color-secondary-rgb: 124, 58, 237;
      --color-accent: #0891b2;
      --color-accent-rgb: 8, 145, 178;
      --glow-primary: 0 0 20px rgba(37, 99, 235, 0.25);
      --glow-secondary: 0 0 20px rgba(124, 58, 237, 0.25);
      --glow-accent: 0 0 20px rgba(8, 145, 178, 0.25);
      --glow-text: 0 0 10px rgba(37, 99, 235, 0.3);
    }

    /* Font Variations */
    [data-font="inter"] { --font-active: 'Inter', sans-serif; }
    [data-font="space-grotesk"] { --font-active: 'Space Grotesk', sans-serif; }
    [data-font="outfit"] { --font-active: 'Outfit', sans-serif; }
    [data-font="playfair-display"] { --font-active: 'Playfair Display', serif; }
    [data-font="cinzel"] { --font-active: 'Cinzel', serif; }
    [data-font="plus-jakarta-sans"] { --font-active: 'Plus Jakarta Sans', sans-serif; }
    [data-font="fira-code"] { --font-active: 'Fira Code', monospace; }
    [data-font="syne"] { --font-active: 'Syne', sans-serif; }
    [data-font="poppins"] { --font-active: 'Poppins', sans-serif; }

    /* Glow Intensity Modifiers */
    [data-glow="off"] {
      --glow-primary: none !important;
      --glow-secondary: none !important;
      --glow-accent: none !important;
      --glow-text: none !important;
    }
    [data-glow="low"] {
      --glow-spread: 12px;
      --glow-opacity: 0.35;
    }
    [data-glow="ultra"] {
      --glow-spread: 45px;
      --glow-opacity: 0.9;
    }

    /* ==========================================================================
       2. RESET & GLOBAL STYLES
       ========================================================================== */
    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: var(--font-active);
      background-color: var(--bg-base);
      color: var(--text-main);
      min-height: 100vh;
      line-height: 1.6;
      overflow-x: hidden;
      transition: background-color 0.4s ease, color 0.4s ease;
      background-image: 
        radial-gradient(circle at 15% 15%, rgba(var(--color-primary-rgb), 0.12) 0%, transparent 40%),
        radial-gradient(circle at 85% 85%, rgba(var(--color-secondary-rgb), 0.1) 0%, transparent 40%);
      background-attachment: fixed;
    }

    a {
      color: inherit;
      text-decoration: none;
    }

    .container {
      max-width: 1280px;
      margin: 0 auto;
      padding: 0 24px;
    }

    /* ==========================================================================
       3. HEADINGS & TYPOGRAPHY
       ========================================================================== */
    h1, h2, h3, h4, h5, h6 {
      font-family: var(--font-active);
      font-weight: 700;
      line-height: 1.2;
      color: var(--text-main);
      margin-bottom: 0.5em;
    }

    h1 { font-size: clamp(2.4rem, 5vw, 3.8rem); font-weight: 800; letter-spacing: -0.03em; }
    h2 { font-size: clamp(1.8rem, 3.5vw, 2.5rem); letter-spacing: -0.02em; }
    h3 { font-size: clamp(1.3rem, 2.5vw, 1.75rem); }
    h4 { font-size: 1.25rem; }

    .heading-gradient {
      background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-secondary) 50%, var(--color-accent) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
    }

    .heading-glow {
      text-shadow: var(--glow-text);
    }

    .badge-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 16px;
      font-size: 0.85rem;
      font-weight: 600;
      border-radius: var(--radius-full);
      background: rgba(var(--color-primary-rgb), 0.15);
      color: var(--color-primary);
      border: 1px solid var(--border-color);
      box-shadow: var(--glow-primary);
      margin-bottom: 16px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }

    .badge-pill .pulse-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--color-primary);
      box-shadow: 0 0 10px var(--color-primary);
      animation: pulseAnim 1.8s infinite;
    }

    @keyframes pulseAnim {
      0% { transform: scale(0.9); opacity: 1; }
      50% { transform: scale(1.4); opacity: 0.5; }
      100% { transform: scale(0.9); opacity: 1; }
    }

    /* ==========================================================================
       4. BUTTON SYSTEM WITH EFFECTS
       ========================================================================== */
    .btn {
      position: relative;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      padding: 12px 24px;
      font-family: var(--font-active);
      font-size: 0.95rem;
      font-weight: 600;
      border-radius: var(--radius-md);
      cursor: pointer;
      border: none;
      outline: none;
      transition: var(--transition-smooth);
      overflow: hidden;
      user-select: none;
      white-space: nowrap;
      text-decoration: none;
    }

    .btn-glow-primary {
      background: var(--color-primary);
      color: var(--text-inverse);
      box-shadow: var(--glow-primary);
    }
    .btn-glow-primary:hover {
      transform: translateY(-2px);
      box-shadow: 0 0 35px rgba(var(--color-primary-rgb), 0.85);
      filter: brightness(1.1);
    }

    .btn-glow-secondary {
      background: var(--color-secondary);
      color: #ffffff;
      box-shadow: var(--glow-secondary);
    }
    .btn-glow-secondary:hover {
      transform: translateY(-2px);
      box-shadow: 0 0 35px rgba(var(--color-secondary-rgb), 0.85);
    }

    .btn-neon-outline {
      background: transparent;
      color: var(--text-main);
      border: 1.5px solid var(--color-primary);
      box-shadow: inset 0 0 12px rgba(var(--color-primary-rgb), 0.2), 0 0 15px rgba(var(--color-primary-rgb), 0.25);
    }
    .btn-neon-outline:hover {
      background: rgba(var(--color-primary-rgb), 0.15);
      border-color: var(--color-primary);
      box-shadow: inset 0 0 20px rgba(var(--color-primary-rgb), 0.4), 0 0 25px rgba(var(--color-primary-rgb), 0.6);
      transform: translateY(-2px);
    }

    .btn-glass {
      background: var(--bg-glass);
      color: var(--text-main);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--border-color);
    }
    .btn-glass:hover {
      background: rgba(255, 255, 255, 0.12);
      border-color: var(--color-primary);
      transform: translateY(-2px);
      box-shadow: var(--glow-primary);
    }

    .btn-3d {
      background: linear-gradient(180deg, var(--color-primary) 0%, rgba(var(--color-primary-rgb), 0.75) 100%);
      color: var(--text-inverse);
      box-shadow: 0 6px 0 rgba(0, 0, 0, 0.4), 0 10px 20px rgba(var(--color-primary-rgb), 0.4);
      transform: translateY(0);
    }
    .btn-3d:active {
      transform: translateY(4px);
      box-shadow: 0 2px 0 rgba(0, 0, 0, 0.4), 0 4px 10px rgba(var(--color-primary-rgb), 0.4);
    }

    .btn-gradient {
      background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-secondary) 100%);
      color: #ffffff;
      box-shadow: var(--glow-primary);
    }
    .btn-gradient:hover {
      filter: brightness(1.15);
      transform: translateY(-2px);
      box-shadow: 0 0 35px rgba(var(--color-secondary-rgb), 0.7);
    }

    .btn-icon {
      width: 44px;
      height: 44px;
      padding: 0;
      border-radius: var(--radius-md);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: var(--bg-surface);
      border: 1px solid var(--border-color);
      color: var(--text-main);
    }
    .btn-icon:hover {
      border-color: var(--color-primary);
      color: var(--color-primary);
      box-shadow: var(--glow-primary);
      transform: translateY(-2px);
    }

    /* Ripple Animation effect */
    .ripple-effect {
      position: absolute;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.4);
      transform: scale(0);
      animation: rippleAnim 0.6s linear;
      pointer-events: none;
    }
    @keyframes rippleAnim {
      to { transform: scale(4); opacity: 0; }
    }

    /* ==========================================================================
       5. INTERACTIVE FLOATING CONTROL BAR (THEMES, FONTS, GLOW)
       ========================================================================== */
    .global-controls-bar {
      position: fixed;
      top: 16px;
      right: 16px;
      z-index: 1000;
      background: var(--bg-glass);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-full);
      padding: 6px 14px;
      display: flex;
      align-items: center;
      gap: 12px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), var(--glow-primary);
      transition: var(--transition-smooth);
    }

    .control-group {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 0.85rem;
    }
    .control-label {
      color: var(--text-muted);
      font-weight: 500;
      display: flex;
      align-items: center;
      gap: 4px;
    }
    .control-select {
      background: var(--bg-surface-elevated);
      color: var(--text-main);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-sm);
      padding: 4px 8px;
      font-size: 0.8rem;
      font-family: inherit;
      cursor: pointer;
      outline: none;
    }
    .control-select:focus {
      border-color: var(--color-primary);
      box-shadow: var(--glow-primary);
    }

    .gallery-link-btn {
      background: rgba(var(--color-primary-rgb), 0.15);
      border: 1px solid var(--border-color);
      color: var(--color-primary);
      padding: 4px 10px;
      border-radius: var(--radius-full);
      font-size: 0.8rem;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 5px;
      transition: var(--transition-smooth);
    }
    .gallery-link-btn:hover {
      background: var(--color-primary);
      color: var(--text-inverse);
      box-shadow: var(--glow-primary);
    }

    /* ==========================================================================
       6. NAVBAR
       ========================================================================== */
    .navbar {
      padding: 20px 0;
      border-bottom: 1px solid var(--border-color);
      background: var(--bg-glass);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      position: sticky;
      top: 0;
      z-index: 100;
    }
    .nav-inner {
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .brand-logo {
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 1.25rem;
      font-weight: 800;
      letter-spacing: -0.02em;
    }
    .brand-icon-box {
      width: 38px;
      height: 38px;
      border-radius: var(--radius-sm);
      background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-secondary) 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      color: #fff;
      font-size: 1.1rem;
      box-shadow: var(--glow-primary);
    }
    .nav-menu {
      display: flex;
      align-items: center;
      gap: 28px;
      list-style: none;
    }
    .nav-link {
      font-weight: 500;
      font-size: 0.95rem;
      color: var(--text-muted);
      transition: var(--transition-smooth);
    }
    .nav-link:hover, .nav-link.active {
      color: var(--color-primary);
      text-shadow: var(--glow-text);
    }
    .nav-actions {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    /* ==========================================================================
       7. RESIZABLE IMAGE PLACEHOLDER COMPONENT
       ========================================================================== */
    .resizable-image-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      padding: 18px;
      box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3), var(--glow-primary);
      transition: border-color 0.3s ease;
      margin: 20px 0;
    }
    .image-card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
      flex-wrap: wrap;
      gap: 10px;
    }
    .dimension-badge {
      background: var(--bg-surface-elevated);
      color: var(--color-accent);
      padding: 4px 10px;
      border-radius: var(--radius-sm);
      font-size: 0.8rem;
      font-family: 'Fira Code', monospace;
      border: 1px solid var(--border-color);
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .image-toolbar {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }
    .tool-btn {
      background: var(--bg-surface-elevated);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-sm);
      padding: 4px 10px;
      font-size: 0.78rem;
      cursor: pointer;
      font-family: inherit;
      transition: var(--transition-smooth);
    }
    .tool-btn:hover, .tool-btn.active {
      background: var(--color-primary);
      color: var(--text-inverse);
      border-color: var(--color-primary);
      box-shadow: var(--glow-primary);
    }
    
    .resizable-container {
      position: relative;
      width: 100%;
      max-width: 100%;
      height: 380px;
      min-width: 260px;
      min-height: 180px;
      border-radius: var(--radius-md);
      overflow: hidden;
      border: 1px dashed var(--border-color);
      background: #000;
      margin: 0 auto;
      transition: width 0.15s ease, height 0.15s ease;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .placeholder-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      pointer-events: none;
      transition: filter 0.3s ease;
    }
    .placeholder-overlay-grid {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(0,0,0,0.1) 0%, rgba(0,0,0,0.6) 100%);
      pointer-events: none;
    }
    .placeholder-center-label {
      position: absolute;
      pointer-events: none;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
      color: #fff;
      text-shadow: 0 2px 10px rgba(0,0,0,0.8);
    }
    .placeholder-center-label i {
      font-size: 2.2rem;
      color: var(--color-primary);
      filter: drop-shadow(0 0 10px var(--color-primary));
    }

    /* Resize Handle */
    .resize-handle {
      position: absolute;
      bottom: 0;
      right: 0;
      width: 28px;
      height: 28px;
      background: var(--color-primary);
      color: var(--text-inverse);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.75rem;
      cursor: nwse-resize;
      border-top-left-radius: 8px;
      box-shadow: 0 0 15px rgba(var(--color-primary-rgb), 0.8);
      z-index: 10;
      user-select: none;
    }

    /* Image Switcher Bar */
    .image-switcher-bar {
      margin-top: 12px;
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 0.82rem;
    }
    .image-url-input {
      flex: 1;
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-sm);
      padding: 6px 12px;
      color: var(--text-main);
      font-family: 'Fira Code', monospace;
      font-size: 0.8rem;
      outline: none;
    }
    .image-url-input:focus {
      border-color: var(--color-primary);
      box-shadow: var(--glow-primary);
    }

    /* ==========================================================================
       8. INTERACTIVE TEXT BOX COMPONENT
       ========================================================================== */
    .interactive-textbox-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      padding: 20px;
      box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
      margin: 20px 0;
    }
    .textbox-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
      flex-wrap: wrap;
      gap: 10px;
    }
    .textbox-title {
      font-size: 1rem;
      font-weight: 600;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .textbox-meta-bar {
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 0.8rem;
      color: var(--text-muted);
      font-family: 'Fira Code', monospace;
    }
    .meta-item {
      display: flex;
      align-items: center;
      gap: 4px;
    }
    .meta-val {
      color: var(--color-primary);
      font-weight: 600;
    }
    
    .textbox-toolbar {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 8px 12px;
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-color);
      border-bottom: none;
      border-top-left-radius: var(--radius-sm);
      border-top-right-radius: var(--radius-sm);
      flex-wrap: wrap;
    }
    .tb-tool-btn {
      background: transparent;
      border: none;
      color: var(--text-muted);
      padding: 4px 8px;
      border-radius: 4px;
      font-size: 0.82rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 4px;
      transition: var(--transition-smooth);
    }
    .tb-tool-btn:hover {
      background: rgba(255, 255, 255, 0.1);
      color: var(--color-primary);
    }

    .interactive-textarea {
      width: 100%;
      min-height: 120px;
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-color);
      border-bottom-left-radius: var(--radius-sm);
      border-bottom-right-radius: var(--radius-sm);
      padding: 14px;
      color: var(--text-main);
      font-family: inherit;
      font-size: 0.95rem;
      line-height: 1.6;
      resize: vertical;
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
    }
    .interactive-textarea:focus {
      border-color: var(--color-primary);
      box-shadow: var(--glow-primary);
    }

    /* Floating input */
    .floating-input-group {
      position: relative;
      margin-top: 14px;
    }
    .floating-input {
      width: 100%;
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-sm);
      padding: 12px 14px;
      color: var(--text-main);
      font-size: 0.95rem;
      outline: none;
      transition: var(--transition-smooth);
    }
    .floating-input:focus {
      border-color: var(--color-primary);
      box-shadow: var(--glow-primary);
    }

    /* ==========================================================================
       9. CARD SYSTEM & GRID LAYOUTS
       ========================================================================== */
    .grid-3 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 24px;
      margin: 32px 0;
    }
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 28px;
      margin: 32px 0;
    }
    .grid-4 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 20px;
      margin: 32px 0;
    }

    .card {
      background: var(--bg-surface);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      padding: 28px;
      transition: var(--transition-smooth);
      position: relative;
      overflow: hidden;
    }
    .card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: linear-gradient(90deg, var(--color-primary), var(--color-secondary));
      opacity: 0;
      transition: opacity 0.3s ease;
    }
    .card:hover {
      transform: translateY(-5px);
      border-color: var(--color-primary);
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4), var(--glow-primary);
    }
    .card:hover::before {
      opacity: 1;
    }

    .card-icon {
      width: 52px;
      height: 52px;
      border-radius: var(--radius-md);
      background: rgba(var(--color-primary-rgb), 0.12);
      border: 1px solid var(--border-color);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.5rem;
      color: var(--color-primary);
      margin-bottom: 20px;
      box-shadow: var(--glow-primary);
      transition: var(--transition-smooth);
    }
    .card:hover .card-icon {
      transform: scale(1.1) rotate(5deg);
      background: var(--color-primary);
      color: var(--text-inverse);
    }

    /* ==========================================================================
       10. HERO SECTION
       ========================================================================== */
    .hero-section {
      padding: 70px 0 50px;
      position: relative;
    }
    .hero-grid {
      display: grid;
      grid-template-columns: 1.1fr 0.9fr;
      gap: 40px;
      align-items: center;
    }
    .hero-content {
      display: flex;
      flex-direction: column;
      align-items: flex-start;
    }
    .hero-description {
      font-size: 1.15rem;
      color: var(--text-muted);
      margin-bottom: 28px;
      max-width: 580px;
    }
    .hero-btn-group {
      display: flex;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
      margin-bottom: 32px;
    }

    /* ==========================================================================
       11. BUTTONS & EFFECTS SHOWCASE LAB
       ========================================================================== */
    .effects-lab-section {
      background: var(--bg-surface);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      padding: 32px;
      margin: 48px 0;
      box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    .effects-lab-header {
      margin-bottom: 24px;
      border-bottom: 1px solid var(--border-color);
      padding-bottom: 16px;
    }
    .button-sample-grid {
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
      align-items: center;
    }

    /* ==========================================================================
       12. FOOTER
       ========================================================================== */
    .footer {
      border-top: 1px solid var(--border-color);
      background: var(--bg-surface);
      padding: 60px 0 30px;
      margin-top: 80px;
    }
    .footer-grid {
      display: grid;
      grid-template-columns: 2fr 1fr 1fr 1.5fr;
      gap: 40px;
      margin-bottom: 40px;
    }
    .footer-col h4 {
      font-size: 1rem;
      margin-bottom: 16px;
      color: var(--text-main);
    }
    .footer-links {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .footer-links a {
      color: var(--text-muted);
      font-size: 0.9rem;
      transition: var(--transition-smooth);
    }
    .footer-links a:hover {
      color: var(--color-primary);
      padding-left: 4px;
    }
    .footer-bottom {
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      padding-top: 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      color: var(--text-muted);
      font-size: 0.85rem;
      flex-wrap: wrap;
      gap: 16px;
    }

    /* ==========================================================================
       13. TOAST NOTIFICATION
       ========================================================================== */
    .toast-container {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 9999;
      display: flex;
      flex-direction: column;
      gap: 10px;
      pointer-events: none;
    }
    .toast-msg {
      background: var(--bg-surface-elevated);
      color: var(--text-main);
      border: 1px solid var(--color-primary);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), var(--glow-primary);
      padding: 12px 20px;
      border-radius: var(--radius-md);
      font-size: 0.9rem;
      font-weight: 500;
      display: flex;
      align-items: center;
      gap: 10px;
      animation: toastSlideIn 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }
    @keyframes toastSlideIn {
      from { transform: translateX(100%); opacity: 0; }
      to { transform: translateX(0); opacity: 1; }
    }

    /* Responsive */
    @media (max-width: 960px) {
      .hero-grid { grid-template-columns: 1fr; }
      .footer-grid { grid-template-columns: 1fr 1fr; }
      .global-controls-bar {
        top: auto;
        bottom: 16px;
        right: 16px;
        left: 16px;
        justify-content: space-between;
      }
      .nav-menu { display: none; }
    }
    """

def get_shared_js():
    return """
    // ==========================================================================
    // INTERACTIVE CORE LOGIC (THEMES, FONTS, RESIZE, COUNTERS, CLIPPBOARD)
    // ==========================================================================
    
    // 1. Theme Switcher
    function changeTheme(themeName) {
      document.documentElement.setAttribute('data-theme', themeName);
      localStorage.setItem('tpl_theme', themeName);
      showToast(`Theme applied: ${themeName.replace('-', ' ').toUpperCase()}`);
    }

    // 2. Font Switcher
    function changeFont(fontName) {
      document.documentElement.setAttribute('data-font', fontName);
      localStorage.setItem('tpl_font', fontName);
      showToast(`Font applied: ${fontName.replace('-', ' ').toUpperCase()}`);
    }

    // 3. Glow Intensity Switcher
    function changeGlow(intensity) {
      document.documentElement.setAttribute('data-glow', intensity);
      showToast(`Glow intensity: ${intensity.toUpperCase()}`);
    }

    // 4. Toast Notification
    function showToast(text, icon = 'fa-check-circle') {
      let container = document.querySelector('.toast-container');
      if (!container) {
        container = document.createElement('div');
        container.className = 'toast-container';
        document.body.appendChild(container);
      }
      const toast = document.createElement('div');
      toast.className = 'toast-msg';
      toast.innerHTML = `<i class="fa-solid ${icon}" style="color: var(--color-primary)"></i> ${text}`;
      container.appendChild(toast);
      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(10px)';
        toast.style.transition = 'all 0.3s ease';
        setTimeout(() => toast.remove(), 300);
      }, 2600);
    }

    // 5. Button Ripple Effect
    document.addEventListener('click', function(e) {
      const btn = e.target.closest('.btn');
      if (btn) {
        const rect = btn.getBoundingClientRect();
        const ripple = document.createElement('span');
        ripple.className = 'ripple-effect';
        const size = Math.max(rect.width, rect.height);
        ripple.style.width = ripple.style.height = `${size}px`;
        ripple.style.left = `${e.clientX - rect.left - size / 2}px`;
        ripple.style.top = `${e.clientY - rect.top - size / 2}px`;
        btn.appendChild(ripple);
        setTimeout(() => ripple.remove(), 600);
      }
    });

    // 6. Resizable Image Box Logic
    function initResizableImages() {
      document.querySelectorAll('.resizable-image-card').forEach((card, idx) => {
        const container = card.querySelector('.resizable-container');
        const handle = card.querySelector('.resize-handle');
        const badge = card.querySelector('.dimension-badge span');
        const img = card.querySelector('.placeholder-img');
        const urlInput = card.querySelector('.image-url-input');

        function updateBadge() {
          if (badge && container) {
            badge.textContent = `${Math.round(container.offsetWidth)} × ${Math.round(container.offsetHeight)} px`;
          }
        }

        updateBadge();

        if (handle && container) {
          let isResizing = false;
          let startX, startY, startW, startH;

          handle.addEventListener('mousedown', function(e) {
            e.preventDefault();
            isResizing = true;
            startX = e.clientX;
            startY = e.clientY;
            startW = container.offsetWidth;
            startH = container.offsetHeight;
            document.body.style.cursor = 'nwse-resize';
            document.body.style.userSelect = 'none';

            function onMouseMove(e) {
              if (!isResizing) return;
              const newW = Math.max(260, startW + (e.clientX - startX));
              const newH = Math.max(160, startH + (e.clientY - startY));
              container.style.width = `${newW}px`;
              container.style.height = `${newH}px`;
              updateBadge();
            }

            function onMouseUp() {
              isResizing = false;
              document.body.style.cursor = '';
              document.body.style.userSelect = '';
              window.removeEventListener('mousemove', onMouseMove);
              window.removeEventListener('mouseup', onMouseUp);
            }

            window.addEventListener('mousemove', onMouseMove);
            window.addEventListener('mouseup', onMouseUp);
          });
        }

        // Preset Dimension Buttons
        card.querySelectorAll('.tool-btn[data-preset]').forEach(btn => {
          btn.addEventListener('click', () => {
            const preset = btn.dataset.preset;
            card.querySelectorAll('.tool-btn[data-preset]').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            if (preset === 's') { container.style.width = '320px'; container.style.height = '200px'; }
            else if (preset === 'm') { container.style.width = '540px'; container.style.height = '320px'; }
            else if (preset === 'l') { container.style.width = '820px'; container.style.height = '460px'; }
            else if (preset === 'full') { container.style.width = '100%'; container.style.height = '420px'; }
            else if (preset === '16-9') {
              const currentW = container.offsetWidth;
              container.style.height = `${(currentW * 9) / 16}px`;
            } else if (preset === '4-3') {
              const currentW = container.offsetWidth;
              container.style.height = `${(currentW * 3) / 4}px`;
            } else if (preset === '1-1') {
              const currentW = container.offsetWidth;
              container.style.height = `${currentW}px`;
            }
            updateBadge();
          });
        });

        // URL Input update
        if (urlInput && img) {
          urlInput.addEventListener('change', () => {
            if (urlInput.value.trim()) {
              img.src = urlInput.value.trim();
              showToast('Image URL updated');
            }
          });
        }
      });
    }

    // 7. Interactive Textbox Counters & Actions
    function initInteractiveTextboxes() {
      document.querySelectorAll('.interactive-textbox-card').forEach(card => {
        const textarea = card.querySelector('.interactive-textarea');
        const charCount = card.querySelector('.char-count');
        const wordCount = card.querySelector('.word-count');
        const readTime = card.querySelector('.read-time');

        function updateMeta() {
          if (!textarea) return;
          const val = textarea.value;
          const chars = val.length;
          const words = val.trim() ? val.trim().split(/\\s+/).length : 0;
          const minutes = Math.ceil(words / 200);

          if (charCount) charCount.textContent = chars;
          if (wordCount) wordCount.textContent = words;
          if (readTime) readTime.textContent = `${minutes} min read`;
        }

        if (textarea) {
          textarea.addEventListener('input', updateMeta);
          updateMeta();
        }

        // Action Toolbar
        card.querySelectorAll('.tb-tool-btn').forEach(btn => {
          btn.addEventListener('click', () => {
            const act = btn.dataset.act;
            if (!textarea) return;

            if (act === 'copy') {
              navigator.clipboard.writeText(textarea.value);
              showToast('Text copied to clipboard!', 'fa-clipboard-check');
            } else if (act === 'clear') {
              textarea.value = '';
              updateMeta();
              showToast('Cleared text');
            } else if (act === 'upper') {
              textarea.value = textarea.value.toUpperCase();
              updateMeta();
            } else if (act === 'lower') {
              textarea.value = textarea.value.toLowerCase();
              updateMeta();
            } else if (act === 'sample') {
              textarea.value = btn.dataset.sample || "Explore the frontier of interactive web templates. Designed with precision typography, responsive fluid layouts, premade themes, and glow micro-interactions.";
              updateMeta();
              showToast('Sample text inserted');
            }
          });
        });
      });
    }

    // Initialize all interactive components on load
    document.addEventListener('DOMContentLoaded', () => {
      initResizableImages();
      initInteractiveTextboxes();

      // Check saved theme/font
      const savedTheme = localStorage.getItem('tpl_theme');
      if (savedTheme) {
        document.documentElement.setAttribute('data-theme', savedTheme);
        const sel = document.getElementById('themeSelector');
        if (sel) sel.value = savedTheme;
      }
      const savedFont = localStorage.getItem('tpl_font');
      if (savedFont) {
        document.documentElement.setAttribute('data-font', savedFont);
        const fontSel = document.getElementById('fontSelector');
        if (fontSel) fontSel.value = savedFont;
      }
    });
    """
print("builder_core.py created.")
