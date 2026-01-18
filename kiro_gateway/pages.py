# -*- coding: utf-8 -*-

"""
KiroGate Frontend Pages.

HTML templates for the web interface.
"""

from kiro_gateway.config import APP_VERSION, AVAILABLE_MODELS, STATIC_ASSETS_PROXY_ENABLED, STATIC_ASSETS_PROXY_BASE
import html
import json


def get_asset_url(cdn_url: str) -> str:
    """
    Return static asset URL based on configuration.

    Args:
        cdn_url: Original CDN URL (for example: "cdn.tailwindcss.com" or "cdn.jsdelivr.net/npm/echarts@5/dist/echarts.min.js")

    Returns:
        Full resource URL
    """
    if STATIC_ASSETS_PROXY_ENABLED:
        # Use proxy
        return f"{STATIC_ASSETS_PROXY_BASE}/proxy/{cdn_url}"
    else:
        # Access CDN directly
        return f"https://{cdn_url}"


# Compatibility: keep legacy PROXY_BASE variable name (deprecated, use get_asset_url)
PROXY_BASE = STATIC_ASSETS_PROXY_BASE if STATIC_ASSETS_PROXY_ENABLED else ""

# SEO and common head
def _render_common_head() -> str:
    tailwind_src = get_asset_url("cdn.tailwindcss.com")
    echarts_src = get_asset_url("cdn.jsdelivr.net/npm/echarts@5/dist/echarts.min.js")
    chartjs_src = get_asset_url("cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js")

    return f'''
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>KiroGate - OpenAI & Anthropic compatible Kiro API gateway</title>

  <!-- SEO Meta Tags -->
  <meta name="description" content="KiroGate is an open-source Kiro IDE API gateway that supports OpenAI and Anthropic API formats, letting you use Claude models from any compatible tool. It supports streaming, tool calling, multi-tenant and more.">
  <meta name="keywords" content="KiroGate, Kiro, Claude, OpenAI, Anthropic, API Gateway, Proxy, AI, LLM, Claude Code, Python, FastAPI, gateway proxy">
  <meta name="author" content="KiroGate">
  <meta name="robots" content="index, follow">

  <!-- Open Graph / Facebook -->
  <meta property="og:type" content="website">
  <meta property="og:title" content="KiroGate - OpenAI & Anthropic compatible Kiro API gateway">
  <meta property="og:description" content="Open-source Kiro IDE API gateway that supports OpenAI and Anthropic API formats so you can use Claude models through any compatible tool.">
  <meta property="og:site_name" content="KiroGate">

  <!-- Twitter -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="KiroGate - OpenAI & Anthropic compatible Kiro API gateway">
  <meta name="twitter:description" content="Open-source Kiro IDE API gateway that supports OpenAI and Anthropic API formats so you can use Claude models through any compatible tool.">

  <!-- Favicon -->
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🚀</text></svg>">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700&family=Sora:wght@400;500;600;700&display=swap" rel="stylesheet">

  <script src="{tailwind_src}"></script>
  <script src="{echarts_src}"></script>
  <script src="{chartjs_src}"></script>
  <style>
    :root {{
      --primary: #38bdf8;
      --primary-dark: #0284c7;
      --primary-light: #7dd3fc;
      --accent: #22d3ee;
      --accent-2: #a3e635;
      --success: #22c55e;
      --warning: #f59e0b;
      --danger: #f43f5e;
    }}

    /* Light mode (default) */
    [data-theme="light"] {{
      --bg-main: #f4f7fb;
      --bg-card: rgba(255, 255, 255, 0.78);
      --bg-nav: rgba(248, 250, 252, 0.82);
      --bg-input: rgba(255, 255, 255, 0.92);
      --bg-hover: rgba(226, 232, 240, 0.7);
      --text: #0f172a;
      --text-muted: #64748b;
      --border: rgba(148, 163, 184, 0.35);
      --border-dark: rgba(100, 116, 139, 0.5);
      --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.08);
      --shadow: 0 12px 28px rgba(15, 23, 42, 0.08);
      --shadow-lg: 0 24px 48px rgba(15, 23, 42, 0.12);
      --glow: 0 0 32px rgba(56, 189, 248, 0.18);
      --grid-line: rgba(148, 163, 184, 0.2);
    }}

    /* Dark mode */
    [data-theme="dark"] {{
      --bg-main: #05070f;
      --bg-card: rgba(15, 23, 42, 0.72);
      --bg-nav: rgba(7, 10, 18, 0.82);
      --bg-input: rgba(15, 23, 42, 0.85);
      --bg-hover: rgba(30, 41, 59, 0.6);
      --text: #e2e8f0;
      --text-muted: #94a3b8;
      --border: rgba(148, 163, 184, 0.16);
      --border-dark: rgba(148, 163, 184, 0.28);
      --shadow-sm: 0 1px 2px rgba(2, 6, 23, 0.45);
      --shadow: 0 14px 32px rgba(2, 6, 23, 0.55);
      --shadow-lg: 0 30px 60px rgba(2, 6, 23, 0.65);
      --glow: 0 0 40px rgba(56, 189, 248, 0.3);
      --grid-line: rgba(148, 163, 184, 0.1);
    }}

    * {{
      scrollbar-width: thin;
      scrollbar-color: var(--border-dark) transparent;
    }}

    body {{
      background: var(--bg-main);
      color: var(--text);
      font-family: 'Sora', 'Noto Sans SC', system-ui, -apple-system, sans-serif;
      transition: background-color 0.3s ease, color 0.3s ease;
      line-height: 1.6;
      min-height: 100vh;
      position: relative;
      isolation: isolate;
    }}
    body::before {{
      content: '';
      position: fixed;
      inset: -20% -10% -20% -10%;
      background:
        radial-gradient(circle at 15% 15%, rgba(56, 189, 248, 0.25), transparent 45%),
        radial-gradient(circle at 85% 10%, rgba(34, 211, 238, 0.2), transparent 45%),
        radial-gradient(circle at 50% 90%, rgba(163, 230, 53, 0.18), transparent 50%);
      z-index: -2;
      pointer-events: none;
    }}
    body::after {{
      content: '';
      position: fixed;
      inset: 0;
      background-image:
        linear-gradient(var(--grid-line) 1px, transparent 1px),
        linear-gradient(90deg, var(--grid-line) 1px, transparent 1px);
      background-size: 28px 28px;
      opacity: 0.5;
      z-index: -1;
      pointer-events: none;
    }}
    nav, main, footer {{
      position: relative;
      z-index: 1;
    }}

    /* Enhanced card with subtle gradient border */
    .card {{
      background: var(--bg-card);
      border-radius: 1rem;
      padding: 1.5rem;
      border: 1px solid var(--border);
      box-shadow: var(--shadow);
      transition: all 0.3s ease;
      position: relative;
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
    }}
    .card:hover {{
      box-shadow: var(--shadow-lg), var(--glow);
      border-color: var(--border-dark);
      transform: translateY(-1px);
    }}

    /* Primary button with gradient and glow */
    .btn-primary {{
      background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 70%, var(--accent-2) 120%);
      color: #ffffff;
      padding: 0.625rem 1.25rem;
      border-radius: 0.75rem;
      font-weight: 600;
      letter-spacing: 0.01em;
      transition: all 0.3s ease;
      box-shadow: 0 12px 24px rgba(56, 189, 248, 0.25);
      border: 1px solid rgba(255, 255, 255, 0.08);
      cursor: pointer;
    }}
    .btn-primary:hover {{
      transform: translateY(-2px);
      box-shadow: 0 18px 36px rgba(56, 189, 248, 0.35);
      filter: brightness(1.05);
    }}
    .btn-primary:active {{
      transform: translateY(0);
    }}

    /* Navigation link with underline animation */
    .nav-link {{
      color: var(--text-muted);
      transition: color 0.2s ease;
      position: relative;
      padding-bottom: 2px;
    }}
    .nav-link::after {{
      content: '';
      position: absolute;
      bottom: 0;
      left: 0;
      width: 0;
      height: 2px;
      background: linear-gradient(90deg, var(--primary), var(--accent), var(--accent-2));
      transition: width 0.3s ease;
      border-radius: 1px;
    }}
    .nav-link:hover {{ color: var(--primary); }}
    .nav-link:hover::after {{ width: 100%; }}
    .nav-link.active {{ color: var(--primary); }}
    .nav-link.active::after {{ width: 100%; }}

    /* Theme toggle with smooth animation */
    .theme-toggle {{
      cursor: pointer;
      padding: 0.5rem;
      border-radius: 0.625rem;
      transition: all 0.2s ease;
      background: transparent;
      border: 1px solid transparent;
    }}
    .theme-toggle:hover {{
      background: var(--bg-hover);
      border-color: var(--border);
    }}
    /* Code block optimizations */
    pre {{
      max-width: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: 0.75rem;
      font-size: 0.875rem;
    }}
    pre::-webkit-scrollbar {{
      height: 6px;
    }}
    pre::-webkit-scrollbar-track {{
      background: transparent;
      border-radius: 3px;
    }}
    pre::-webkit-scrollbar-thumb {{
      background: var(--border-dark);
      border-radius: 3px;
    }}
    pre::-webkit-scrollbar-thumb:hover {{
      background: var(--text-muted);
    }}

    /* Enhanced loading animations */
    .loading-spinner {{
      display: inline-block;
      width: 20px;
      height: 20px;
      border: 2px solid var(--border);
      border-radius: 50%;
      border-top-color: var(--primary);
      animation: spin 0.8s linear infinite;
    }}
    @keyframes spin {{
      to {{ transform: rotate(360deg); }}
    }}
    .loading-pulse {{
      animation: pulse 1.5s ease-in-out infinite;
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.5; }}
    }}
    @keyframes fadeIn {{
      from {{ opacity: 0; transform: translateY(10px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    .fade-in {{
      animation: fadeIn 0.4s ease-out;
    }}

    /* Responsive table */
    .table-responsive {{
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      border-radius: 0.75rem;
    }}
    .table-responsive::-webkit-scrollbar {{
      height: 6px;
    }}
    .table-responsive::-webkit-scrollbar-track {{
      background: transparent;
    }}
    .table-responsive::-webkit-scrollbar-thumb {{
      background: var(--border-dark);
      border-radius: 3px;
    }}

    /* Enhanced table rows */
    .table-row {{
      border-bottom: 1px solid var(--border);
      transition: background-color 0.2s ease;
    }}
    .table-row:hover {{
      background: var(--bg-hover);
    }}
    .table-row:last-child {{
      border-bottom: none;
    }}
    .data-table {{
      border-collapse: separate;
      border-spacing: 0;
      width: 100%;
    }}
    .data-table thead th {{
      position: sticky;
      top: 0;
      z-index: 1;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      font-size: 0.7rem;
      color: var(--text-muted);
      background: linear-gradient(90deg, rgba(56, 189, 248, 0.08), rgba(34, 211, 238, 0.05));
      border-bottom: 1px solid var(--border);
      backdrop-filter: blur(10px);
    }}
    .data-table tbody tr {{
      transition: transform 0.2s ease, background-color 0.2s ease;
    }}
    .data-table tbody tr:hover {{
      transform: translateY(-1px);
    }}
    .toolbar {{
      background: rgba(15, 23, 42, 0.04);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 0.75rem;
      box-shadow: var(--shadow-sm);
    }}
    [data-theme="dark"] .toolbar {{
      background: rgba(15, 23, 42, 0.35);
    }}
    .announcement-banner {{
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.08) 0%, rgba(34, 211, 238, 0.08) 60%, rgba(163, 230, 53, 0.06) 100%);
      border-bottom: 1px solid var(--border);
      backdrop-filter: blur(10px);
    }}
    .announcement-banner .title {{
      color: var(--text);
      font-weight: 600;
    }}
    .announcement-banner .content {{
      color: var(--text-muted);
    }}
    .btn-announcement {{
      background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
      color: #fff;
      padding: 0.4rem 0.85rem;
      border-radius: 0.5rem;
      font-size: 0.875rem;
      font-weight: 500;
      transition: all 0.2s ease;
      border: none;
      cursor: pointer;
    }}
    .btn-announcement:hover {{
      transform: translateY(-1px);
      box-shadow: 0 8px 18px rgba(56, 189, 248, 0.35);
    }}
    .btn-announcement-outline {{
      background: var(--bg-card);
      color: var(--text);
      padding: 0.4rem 0.85rem;
      border-radius: 0.5rem;
      font-size: 0.875rem;
      border: 1px solid var(--border);
      transition: all 0.2s ease;
      cursor: pointer;
    }}
    .btn-announcement-outline:hover {{
      background: var(--bg-hover);
      border-color: var(--border-dark);
    }}

    /* Mode banner with gradient */
    .mode-banner {{
      background: linear-gradient(90deg, rgba(56, 189, 248, 0.08) 0%, rgba(34, 211, 238, 0.12) 50%, rgba(163, 230, 53, 0.08) 100%);
      border-bottom: 1px dashed var(--border);
    }}
    .mode-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.25rem 0.75rem;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 600;
      border: 1px solid transparent;
      transition: all 0.2s ease;
    }}
    .mode-pill.normal {{
      background: rgba(16, 185, 129, 0.12);
      color: #10b981;
      border-color: rgba(16, 185, 129, 0.3);
    }}
    .mode-pill.self-use {{
      background: rgba(245, 158, 11, 0.12);
      color: #f59e0b;
      border-color: rgba(245, 158, 11, 0.3);
    }}
    .mode-pill.maintenance {{
      background: rgba(239, 68, 68, 0.12);
      color: #ef4444;
      border-color: rgba(239, 68, 68, 0.3);
    }}

    /* Self-use mode visibility */
    .self-use-only {{
      display: none;
    }}
    body[data-self-use="true"] .public-only {{
      display: none !important;
    }}
    body[data-self-use="true"] .self-use-only {{
      display: block;
    }}

    /* Feature cards with hover effect */
    .feature-card {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 1.5rem;
      transition: all 0.3s ease;
      position: relative;
      overflow: hidden;
    }}
    .feature-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: linear-gradient(90deg, var(--primary), var(--accent));
      opacity: 0;
      transition: opacity 0.3s ease;
    }}
    .feature-card:hover {{
      transform: translateY(-4px);
      box-shadow: var(--shadow-lg), var(--glow);
      border-color: var(--primary-light);
    }}
    .feature-card:hover::before {{
      opacity: 1;
    }}

    /* Stat cards */
    .stat-card {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 1.25rem;
      text-align: center;
      transition: all 0.3s ease;
    }}
    .stat-card:hover {{
      transform: translateY(-2px);
      box-shadow: var(--shadow-lg);
    }}
    .stat-value {{
      font-size: 2rem;
      font-weight: 700;
      line-height: 1.2;
      background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }}
    .stat-label {{
      font-size: 0.875rem;
      color: var(--text-muted);
      margin-top: 0.5rem;
    }}

    /* Input fields */
    input[type="text"], input[type="password"], input[type="email"], input[type="number"], textarea, select {{
      background: var(--bg-input);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 0.625rem;
      padding: 0.625rem 0.875rem;
      transition: all 0.2s ease;
      outline: none;
    }}
    input:focus, textarea:focus, select:focus {{
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.16);
    }}

    /* Gradient text */
    .gradient-text {{
      background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }}

    /* Hero section background */
    .hero-bg {{
      position: relative;
      overflow: hidden;
    }}
    .hero-bg::before {{
      content: '';
      position: absolute;
      top: -50%;
      left: -50%;
      width: 200%;
      height: 200%;
      background: radial-gradient(circle at 30% 20%, rgba(56, 189, 248, 0.12) 0%, transparent 50%),
                  radial-gradient(circle at 70% 80%, rgba(34, 211, 238, 0.1) 0%, transparent 50%);
      animation: heroFloat 20s ease-in-out infinite;
      pointer-events: none;
    }}
    @keyframes heroFloat {{
      0%, 100% {{ transform: translate(0, 0) rotate(0deg); }}
      50% {{ transform: translate(-2%, 2%) rotate(1deg); }}
    }}
    .text-indigo-400,
    .text-indigo-500 {{
      color: var(--primary) !important;
    }}
    .text-indigo-300 {{
      color: var(--primary-light) !important;
    }}
    .text-purple-400 {{
      color: var(--accent) !important;
    }}
    .bg-indigo-500\/10,
    .hover\:bg-indigo-500\/10:hover {{
      background-color: rgba(56, 189, 248, 0.12) !important;
    }}
    .bg-indigo-500\/20,
    .hover\:bg-indigo-500\/20:hover {{
      background-color: rgba(56, 189, 248, 0.2) !important;
    }}
    .bg-indigo-500\/30,
    .hover\:bg-indigo-500\/30:hover {{
      background-color: rgba(56, 189, 248, 0.3) !important;
    }}
    .bg-purple-500\/20 {{
      background-color: rgba(34, 211, 238, 0.2) !important;
    }}
    .hover\:ring-indigo-500\/50:hover {{
      --tw-ring-color: rgba(56, 189, 248, 0.5) !important;
    }}
    .hover\:text-indigo-300:hover,
    .hover\:text-indigo-400:hover {{
      color: var(--primary) !important;
    }}
    .accent-indigo-500 {{
      accent-color: var(--primary);
    }}
  </style>
  <script>
    // Theme initialization
    (function() {{
      const theme = localStorage.getItem('theme') || 'light';
      document.documentElement.setAttribute('data-theme', theme);
    }})();
  </script>
'''

COMMON_NAV = r'''
  <nav style="background: var(--bg-nav); border-bottom: 1px solid var(--border); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);" class="sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16">
        <div class="flex items-center space-x-8">
          <a href="/" class="flex items-center gap-2 text-2xl font-bold group">
            <span class="text-2xl group-hover:scale-110 transition-transform">⚡</span>
            <span class="gradient-text">KiroGate</span>
          </a>
          <div class="hidden md:flex space-x-6">
            <a href="/" class="nav-link">Home</a>
            <a href="/docs" class="nav-link">Docs</a>
            <a href="/swagger" class="nav-link">API</a>
            <a href="/playground" class="nav-link">Playground</a>
            <a href="/deploy" class="nav-link">Deploy</a>
            <a href="/dashboard" class="nav-link">Dashboard</a>
          </div>
        </div>
        <div class="flex items-center space-x-3">
          <!-- Login/user button area -->
          <div id="auth-btn-area">
            <a href="/login" id="login-btn" class="hidden sm:inline-flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all btn-primary">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 16l-4-4m0 0l4-4m-4 4h14m-5 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h7a3 3 0 013 3v1"/></svg>
              Login
            </a>
          </div>
          <button onclick="toggleTheme()" class="theme-toggle" title="Toggle theme">
            <svg id="theme-icon-sun" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" style="display: none;">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/>
            </svg>
            <svg id="theme-icon-moon" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" style="display: none;">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/>
            </svg>
          </button>
          <span class="hidden sm:inline text-xs px-2 py-1 rounded-full" style="background: var(--bg-input); color: var(--text-muted);">v{APP_VERSION}</span>
          <!-- Mobile hamburger menu button -->
          <button onclick="toggleMobileMenu()" class="md:hidden theme-toggle" title="Menu">
            <svg id="menu-icon-open" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
            </svg>
            <svg id="menu-icon-close" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" style="display: none;">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>
      </div>
    </div>
    <!-- Mobile navigation menu -->
    <div id="mobile-menu" class="md:hidden hidden" style="background: var(--bg-nav); border-top: 1px solid var(--border);">
      <div class="px-4 py-3 space-y-1">
        <a href="/" class="block nav-link py-2.5 px-4 rounded-lg hover:bg-indigo-500/10 transition-colors">Home</a>
        <a href="/docs" class="block nav-link py-2.5 px-4 rounded-lg hover:bg-indigo-500/10 transition-colors">Docs</a>
        <a href="/swagger" class="block nav-link py-2.5 px-4 rounded-lg hover:bg-indigo-500/10 transition-colors">API</a>
        <a href="/playground" class="block nav-link py-2.5 px-4 rounded-lg hover:bg-indigo-500/10 transition-colors">Playground</a>
        <a href="/deploy" class="block nav-link py-2.5 px-4 rounded-lg hover:bg-indigo-500/10 transition-colors">Deploy</a>
        <a href="/dashboard" class="block nav-link py-2.5 px-4 rounded-lg hover:bg-indigo-500/10 transition-colors">Dashboard</a>
        <div id="mobile-auth-area" class="pt-3 mt-3" style="border-top: 1px solid var(--border);">
          <a href="/login" class="block py-2.5 px-4 rounded-lg text-center font-medium btn-primary">Login</a>
        </div>
      </div>
    </div>
  </nav>
  <div id="siteModeBanner" class="mode-banner" style="display: none;">
    <div class="max-w-7xl mx-auto px-4 py-2 flex items-center gap-2">
      <span class="text-xs sm:text-sm" style="color: var(--text-muted);">Current mode:</span>
      <span id="siteModeText" class="mode-pill normal">Normal</span>
    </div>
  </div>
  <div id="siteAnnouncement" class="announcement-banner" style="display: none;">
    <div class="max-w-7xl mx-auto px-4 py-3 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
      <div class="flex items-start gap-2">
        <span class="text-lg">📣</span>
        <div>
          <div class="text-sm font-semibold title">Site announcement</div>
          <div id="siteAnnouncementContent" class="text-sm content"></div>
        </div>
      </div>
      <div id="announcementActions" class="flex items-center gap-2">
        <button onclick="markAnnouncementRead()" class="btn-announcement">Mark as read</button>
        <button onclick="dismissAnnouncement()" class="btn-announcement-outline">Don't remind again</button>
      </div>
    </div>
  </div>
  <script>
    let currentAnnouncementId = null;

    function escapeHtml(value) {{
      return String(value || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }}

    (function() {{
      const modeEl = document.getElementById('siteModeText');
      const banner = document.getElementById('siteModeBanner');
      if (!modeEl || !banner) return;
      fetch('/api/site-mode')
        .then(r => r.ok ? r.json() : null)
        .then(d => {{
          if (!d) return;
          modeEl.textContent = d.label || 'Normal';
          modeEl.classList.remove('normal', 'self-use', 'maintenance');
          const cls = d.mode === 'self_use' ? 'self-use' : d.mode === 'maintenance' ? 'maintenance' : 'normal';
          modeEl.classList.add(cls);

          // Only show banner when mode is not normal
          if (d.mode === 'normal') {{
            banner.style.display = 'none';
          }} else {{
            banner.style.display = 'block';
          }}
        }})
        .catch(() => {{}});
    }})();

    function hideAnnouncement() {{
      const banner = document.getElementById('siteAnnouncement');
      if (banner) banner.style.display = 'none';
    }}

    async function loadAnnouncement() {{
      try {{
        const r = await fetch('/user/api/announcement');
        if (!r.ok) return;
        const d = await r.json();
        if (!d.active || !d.announcement || !d.announcement.content) return;
        currentAnnouncementId = d.announcement.id;
        const banner = document.getElementById('siteAnnouncement');
        const content = document.getElementById('siteAnnouncementContent');
        const actions = document.getElementById('announcementActions');
        const canMark = d.can_mark !== false;
        if (banner && content) {{
          content.innerHTML = d.announcement.content;
          banner.style.display = 'block';
        }}
        if (actions) {{
          actions.style.display = canMark ? 'flex' : 'none';
        }}
      }} catch {{}}
    }}

    async function markAnnouncementRead() {{
      if (!currentAnnouncementId) return;
      const fd = new FormData();
      fd.append('announcement_id', currentAnnouncementId);
      try {{
        await fetch('/user/api/announcement/read', {{ method: 'POST', body: fd }});
      }} catch {{}}
      hideAnnouncement();
    }}

    async function dismissAnnouncement() {{
      if (!currentAnnouncementId) return;
      const fd = new FormData();
      fd.append('announcement_id', currentAnnouncementId);
      try {{
        await fetch('/user/api/announcement/dismiss', {{ method: 'POST', body: fd }});
      }} catch {{}}
      hideAnnouncement();
    }}

    function toggleTheme() {{
      const html = document.documentElement;
      const currentTheme = html.getAttribute('data-theme');
      const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
      html.setAttribute('data-theme', newTheme);
      localStorage.setItem('theme', newTheme);
      updateThemeIcon();
    }}

    function updateThemeIcon() {{
      const theme = document.documentElement.getAttribute('data-theme');
      const sunIcon = document.getElementById('theme-icon-sun');
      const moonIcon = document.getElementById('theme-icon-moon');
      if (theme === 'dark') {{
        sunIcon.style.display = 'block';
        moonIcon.style.display = 'none';
      }} else {{
        sunIcon.style.display = 'none';
        moonIcon.style.display = 'block';
      }}
    }}

    function toggleMobileMenu() {{
      const menu = document.getElementById('mobile-menu');
      const openIcon = document.getElementById('menu-icon-open');
      const closeIcon = document.getElementById('menu-icon-close');
      const isHidden = menu.classList.contains('hidden');

      if (isHidden) {{
        menu.classList.remove('hidden');
        openIcon.style.display = 'none';
        closeIcon.style.display = 'block';
      }} else {{
        menu.classList.add('hidden');
        openIcon.style.display = 'block';
        closeIcon.style.display = 'none';
      }}
    }}

    // Initialize icon on page load
    document.addEventListener('DOMContentLoaded', updateThemeIcon);

    // Check auth status and update button
    (async function checkAuth() {{
      try {{
        const r = await fetch('/user/api/profile');
        if (r.ok) {{
          const d = await r.json();
          const rawName = d.username || 'User';
          const safeName = escapeHtml(rawName);
          const safeInitial = escapeHtml(rawName.slice(0, 1).toUpperCase() || 'U');
          const area = document.getElementById('auth-btn-area');
          const mobileArea = document.getElementById('mobile-auth-area');
          if (area) {{
            area.innerHTML = `<a href="/user" class="hidden sm:flex items-center gap-2 nav-link font-medium">
              <span class="w-7 h-7 rounded-full flex items-center justify-center text-sm text-white" style="background: var(--primary);">${{safeInitial}}</span>
              <span>${{safeName}}</span>
            </a>`;
          }}
          if (mobileArea) {{
            mobileArea.innerHTML = `<a href="/user" class="flex items-center justify-center gap-2 py-2 px-3 rounded font-medium" style="background: var(--bg-card); border: 1px solid var(--border);">
              <span class="w-6 h-6 rounded-full flex items-center justify-center text-xs text-white" style="background: var(--primary);">${{safeInitial}}</span>
              <span>${{safeName || 'User Center'}}</span>
            </a>`;
          }}
        }}
      }} catch {{}} finally {{
        loadAnnouncement();
      }}
    }})();
  </script>
'''

COMMON_FOOTER = '''
  <footer style="background: var(--bg-card); border-top: 1px solid var(--border);" class="py-8 sm:py-10 mt-16 sm:mt-20">
    <div class="max-w-7xl mx-auto px-4">
      <div class="flex flex-col items-center">
        <div class="flex items-center gap-2 mb-4">
          <span class="text-2xl">⚡</span>
          <span class="text-xl font-bold gradient-text">KiroGate</span>
        </div>
        <p class="text-sm text-center mb-4" style="color: var(--text-muted);">OpenAI & Anthropic compatible Kiro API gateway</p>
        <div class="flex flex-wrap justify-center gap-x-6 gap-y-2 text-sm mb-6">
          <span class="flex items-center gap-2">
            <span class="w-2 h-2 rounded-full bg-blue-400"></span>
            <span style="color: var(--text);">Python</span>
            <a href="https://kirogate.fly.dev" class="text-indigo-400 hover:text-indigo-300 transition-colors" target="_blank">Online</a>
            <span style="color: var(--border-dark);">·</span>
            <a href="https://github.com/dext7r/KiroGate" class="text-indigo-400 hover:text-indigo-300 transition-colors" target="_blank">GitHub</a>
          </span>
        </div>
        <p class="text-xs opacity-60" style="color: var(--text-muted);">To buy osmanthus and share wine, yet it's not like youthful days.</p>
      </div>
    </div>
  </footer>
'''

# Remove old THEME_SCRIPT, already integrated into COMMON_NAV


def render_home_page() -> str:
    """Render the home page."""
    models_json = json.dumps(AVAILABLE_MODELS)

    common_head = _render_common_head()

    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}</head>
<body>
  {COMMON_NAV}

  <main class="max-w-7xl mx-auto px-4 py-8 sm:py-12">
    <!-- Hero Section -->
    <section class="text-center py-12 sm:py-20 hero-bg">
      <div class="relative z-10">
        <div class="inline-flex items-center gap-2 px-4 py-2 rounded-full mb-6" style="background: var(--bg-card); border: 1px solid var(--border);">
          <span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>
          <span class="text-sm" style="color: var(--text-muted);">Service running</span>
        </div>
        <h1 class="text-4xl sm:text-5xl md:text-6xl font-bold mb-6">
          <span class="gradient-text">KiroGate</span>
          <span style="color: var(--text);"> API Gateway</span>
        </h1>
        <p class="text-lg sm:text-xl mb-8 max-w-2xl mx-auto px-4" style="color: var(--text-muted);">
          Seamlessly proxy OpenAI and Anthropic API requests to Kiro (AWS CodeWhisperer),
          supporting full streaming, tool calling and multi-model switching.
        </p>
        <div class="flex flex-col sm:flex-row justify-center gap-4 px-4">
          <a href="/docs" class="btn-primary text-lg px-8 py-3.5 inline-flex items-center justify-center gap-2">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/></svg>
            View docs
          </a>
          <a href="/playground" class="text-lg px-8 py-3.5 rounded-xl font-medium inline-flex items-center justify-center gap-2 transition-all hover:scale-105" style="background: var(--bg-card); border: 1px solid var(--border); color: var(--text);">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            Try online
          </a>
        </div>
      </div>
    </section>

    <!-- Features Grid -->
    <section class="grid md:grid-cols-3 gap-6 py-16">
      <div class="feature-card">
        <div class="text-4xl mb-4">🔄</div>
        <h3 class="text-xl font-semibold mb-3">Dual API compatibility</h3>
        <p style="color: var(--text-muted);">Supports both OpenAI and Anthropic API formats with no code changes.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">⚡</div>
        <h3 class="text-xl font-semibold mb-3">Streaming</h3>
        <p style="color: var(--text-muted);">Full SSE streaming support for real-time model responses.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">🔧</div>
        <h3 class="text-xl font-semibold mb-3">Tool calling</h3>
        <p style="color: var(--text-muted);">Supports function calling to build powerful AI agents.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">👥</div>
        <h3 class="text-xl font-semibold mb-3">User system</h3>
        <p style="color: var(--text-muted);">Supports LinuxDo/GitHub login and lets you add tokens to get API keys.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">🔑</div>
        <h3 class="text-xl font-semibold mb-3">API key generation</h3>
        <p style="color: var(--text-muted);">Generates sk-xxx style keys that work seamlessly with OpenAI clients.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">🎁</div>
        <h3 class="text-xl font-semibold mb-3">Token shared pool</h3>
        <p style="color: var(--text-muted);">Public tokens form a shared pool with smart load balancing.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">🔁</div>
        <h3 class="text-xl font-semibold mb-3">Automatic retry</h3>
        <p style="color: var(--text-muted);">Intelligently handles 403/429/5xx errors and refreshes tokens automatically.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">📊</div>
        <h3 class="text-xl font-semibold mb-3">Monitoring dashboard</h3>
        <p style="color: var(--text-muted);">View request stats, response time and model usage in real time.</p>
      </div>
      <div class="feature-card">
        <div class="text-4xl mb-4">🛡️</div>
        <h3 class="text-xl font-semibold mb-3">Admin console</h3>
        <p style="color: var(--text-muted);">User management, token pool management, IP blacklist and more.</p>
      </div>
    </section>

    <!-- Models Chart -->
    <section class="py-12">
      <div class="text-center mb-8">
        <h2 class="text-3xl font-bold mb-3">Supported models</h2>
        <p style="color: var(--text-muted);">Multiple Claude models to choose from</p>
      </div>
      <div class="card">
        <div id="modelsChart" style="height: 320px;"></div>
      </div>
    </section>
  </main>

  {COMMON_FOOTER}

  <script>
    // Wait for echarts to load
    function initModelsChart() {{
      if (typeof echarts === 'undefined') {{
        setTimeout(initModelsChart, 100);
        return;
      }}
      const modelsChart = echarts.init(document.getElementById('modelsChart'));
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      modelsChart.setOption({{
      tooltip: {{
        trigger: 'axis',
        backgroundColor: isDark ? 'rgba(17, 24, 39, 0.95)' : 'rgba(255, 255, 255, 0.95)',
        borderColor: isDark ? '#334155' : '#e2e8f0',
        textStyle: {{ color: isDark ? '#e2e8f0' : '#0f172a' }}
      }},
      grid: {{ left: '3%', right: '4%', bottom: '15%', top: '10%', containLabel: true }},
      xAxis: {{
        type: 'category',
        data: {models_json},
        axisLabel: {{ rotate: 30, color: isDark ? '#94a3b8' : '#64748b', fontSize: 11 }},
        axisLine: {{ lineStyle: {{ color: isDark ? '#334155' : '#e2e8f0' }} }}
      }},
      yAxis: {{
        type: 'value',
        name: 'Performance index',
        nameTextStyle: {{ color: isDark ? '#94a3b8' : '#64748b' }},
        axisLabel: {{ color: isDark ? '#94a3b8' : '#64748b' }},
        axisLine: {{ lineStyle: {{ color: isDark ? '#334155' : '#e2e8f0' }} }},
        splitLine: {{ lineStyle: {{ color: isDark ? '#1e293b' : '#f1f5f9' }} }}
      }},
      series: [{{
        name: 'Model capability',
        type: 'bar',
        data: [100, 100, 70, 90, 90, 85, 85, 80],
        itemStyle: {{
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            {{ offset: 0, color: '#818cf8' }},
            {{ offset: 1, color: '#6366f1' }}
          ]),
          borderRadius: [6, 6, 0, 0]
        }},
        emphasis: {{
          itemStyle: {{
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              {{ offset: 0, color: '#a5b4fc' }},
              {{ offset: 1, color: '#818cf8' }}
            ])
          }}
        }}
      }}]
    }});
    window.addEventListener('resize', () => modelsChart.resize());
    }}

    // Initialize chart after page load
    if (document.readyState === 'loading') {{
      document.addEventListener('DOMContentLoaded', initModelsChart);
    }} else {{
      initModelsChart();
    }}
  </script>
</body>
</html>'''


def render_docs_page() -> str:
    """Render the API documentation page."""
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}</head>
<body>
  {COMMON_NAV}

  <main class="max-w-7xl mx-auto px-4 py-12">
    <div class="text-center mb-12">
      <h1 class="text-4xl font-bold mb-4">
        <span class="gradient-text">API Docs</span>
      </h1>
      <p style="color: var(--text-muted);">Get started quickly with the KiroGate API</p>
    </div>

    <div class="space-y-8">
      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">🔑</div>
          <h2 class="text-2xl font-semibold">Authentication methods</h2>
        </div>
        <p style="color: var(--text-muted);" class="mb-6">All API requests must include an API key in the headers. Three authentication modes are supported:</p>

        <div class="space-y-6">
          <div class="p-4 rounded-xl" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(16, 185, 129, 0.05)); border: 1px solid rgba(16, 185, 129, 0.2);">
            <h3 class="text-lg font-medium mb-3 text-emerald-400">Mode 1: User API key (sk-xxx format) ⭐ Recommended</h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm mb-3">
# OpenAI format
Authorization: Bearer sk-xxxxxxxxxxxxxxxx

# Anthropic format
x-api-key: sk-xxxxxxxxxxxxxxxx</pre>
            <p class="text-sm" style="color: var(--text-muted);">Generated in the user center after login, automatically using your tokens or the public token pool.</p>
          </div>

          <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
            <h3 class="text-lg font-medium mb-3 text-blue-400">Mode 2: Combined mode (user-provided REFRESH_TOKEN)</h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm mb-3">
# OpenAI format
Authorization: Bearer YOUR_PROXY_API_KEY:YOUR_REFRESH_TOKEN

# Anthropic format
x-api-key: YOUR_PROXY_API_KEY:YOUR_REFRESH_TOKEN</pre>
          </div>

          <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
            <h3 class="text-lg font-medium mb-3 text-amber-400">Mode 3: Simple mode (use server-configured REFRESH_TOKEN)</h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm">
# OpenAI format
Authorization: Bearer YOUR_PROXY_API_KEY

# Anthropic format
x-api-key: YOUR_PROXY_API_KEY</pre>
          </div>
        </div>

        <div class="p-4 rounded-xl mt-6" style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1)); border: 1px solid rgba(99, 102, 241, 0.2);">
          <p class="text-sm font-semibold mb-2" style="color: var(--text);">💡 Recommended usage</p>
          <ul class="text-sm space-y-1.5" style="color: var(--text-muted);">
            <li>• <strong>Regular users</strong>: After logging in, generate an <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-input);">sk-xxx</code> API key — simplest to use.</li>
            <li>• <strong>Self-hosted users</strong>: Use combined mode with your own REFRESH_TOKEN; no server config needed.</li>
            <li>• <strong>Cache optimization</strong>: Each user's auth info is cached (up to 100 users) to improve performance.</li>
          </ul>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📡</div>
          <h2 class="text-2xl font-semibold">Endpoints</h2>
        </div>
        <div class="space-y-3">
          <div class="p-4 rounded-xl flex items-start gap-4" style="background: var(--bg-input); border: 1px solid var(--border);">
            <span class="px-2.5 py-1 text-xs font-bold rounded-md bg-emerald-500 text-white shrink-0">GET</span>
            <div>
              <code class="font-mono">/</code>
              <p class="text-sm mt-1" style="color: var(--text-muted);">Health check endpoint</p>
            </div>
          </div>
          <div class="p-4 rounded-xl flex items-start gap-4" style="background: var(--bg-input); border: 1px solid var(--border);">
            <span class="px-2.5 py-1 text-xs font-bold rounded-md bg-emerald-500 text-white shrink-0">GET</span>
            <div>
              <code class="font-mono">/health</code>
              <p class="text-sm mt-1" style="color: var(--text-muted);">Detailed health check returning token status and cache info.</p>
            </div>
          </div>
          <div class="p-4 rounded-xl flex items-start gap-4" style="background: var(--bg-input); border: 1px solid var(--border);">
            <span class="px-2.5 py-1 text-xs font-bold rounded-md bg-emerald-500 text-white shrink-0">GET</span>
            <div>
              <code class="font-mono">/v1/models</code>
              <p class="text-sm mt-1" style="color: var(--text-muted);">Get list of available models (requires authentication).</p>
            </div>
          </div>
          <div class="p-4 rounded-xl flex items-start gap-4" style="background: var(--bg-input); border: 1px solid var(--border);">
            <span class="px-2.5 py-1 text-xs font-bold rounded-md bg-blue-500 text-white shrink-0">POST</span>
            <div>
              <code class="font-mono">/v1/chat/completions</code>
              <p class="text-sm mt-1" style="color: var(--text-muted);">OpenAI-compatible chat completions API (requires authentication).</p>
            </div>
          </div>
          <div class="p-4 rounded-xl flex items-start gap-4" style="background: var(--bg-input); border: 1px solid var(--border);">
            <span class="px-2.5 py-1 text-xs font-bold rounded-md bg-blue-500 text-white shrink-0">POST</span>
            <div>
              <code class="font-mono">/v1/messages</code>
              <p class="text-sm mt-1" style="color: var(--text-muted);">Anthropic-compatible messages API (requires authentication).</p>
            </div>
          </div>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">💡</div>
          <h2 class="text-2xl font-semibold">Usage examples</h2>
        </div>

        <div class="space-y-6">
          <div>
            <h3 class="text-lg font-medium mb-3 flex items-center gap-2">
              <span class="w-6 h-6 rounded bg-yellow-500/20 text-yellow-400 flex items-center justify-center text-xs">🐍</span>
              OpenAI SDK (Python)
            </h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm">
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="YOUR_PROXY_API_KEY"
)

response = client.chat.completions.create(
    model="claude-sonnet-4-5",
    messages=[{{"role": "user", "content": "Hello!"}}],
    stream=True
)

for chunk in response:
    print(chunk.choices[0].delta.content, end="")</pre>
          </div>

          <div>
            <h3 class="text-lg font-medium mb-3 flex items-center gap-2">
              <span class="w-6 h-6 rounded bg-purple-500/20 text-purple-400 flex items-center justify-center text-xs">🤖</span>
              Anthropic SDK (Python)
            </h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm">
import anthropic

client = anthropic.Anthropic(
    base_url="http://localhost:8000",
    api_key="YOUR_PROXY_API_KEY"
)

message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    messages=[{{"role": "user", "content": "Hello!"}}]
)

print(message.content[0].text)</pre>
          </div>

          <div>
            <h3 class="text-lg font-medium mb-3 flex items-center gap-2">
              <span class="w-6 h-6 rounded bg-green-500/20 text-green-400 flex items-center justify-center text-xs">$</span>
              cURL
            </h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm">
curl http://localhost:8000/v1/chat/completions \\
  -H "Authorization: Bearer YOUR_PROXY_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{{
    "model": "claude-sonnet-4-5",
    "messages": [{{"role": "user", "content": "Hello!"}}]
  }}'</pre>
          </div>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">🤖</div>
          <h2 class="text-2xl font-semibold">Available models</h2>
        </div>
        <div class="grid md:grid-cols-2 gap-3">
          {"".join([f'<div class="px-4 py-3 rounded-lg flex items-center gap-3" style="background: var(--bg-input); border: 1px solid var(--border);"><span class="w-2 h-2 rounded-full bg-green-400"></span><code class="text-sm">{m}</code></div>' for m in AVAILABLE_MODELS])}
        </div>
      </section>
    </div>
  </main>

  {COMMON_FOOTER}
</body>
</html>'''


def render_playground_page() -> str:
    """Render the API playground page."""
    models_options = "".join([f'<option value="{m}">{m}</option>' for m in AVAILABLE_MODELS])

    common_head = _render_common_head()

    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}</head>
<body>
  {COMMON_NAV}

  <main class="max-w-7xl mx-auto px-4 py-12">
    <div class="text-center mb-10">
      <h1 class="text-4xl font-bold mb-4">
        <span class="gradient-text">API Playground</span>
      </h1>
      <p style="color: var(--text-muted);">Test KiroGate API online</p>
    </div>

    <div class="grid lg:grid-cols-2 gap-6">
      <!-- Request Panel -->
      <div class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">⚙️</div>
          <h2 class="text-xl font-semibold">Request configuration</h2>
        </div>

        <div class="space-y-5">
          <div>
            <label class="block text-sm font-medium mb-2" style="color: var(--text-muted);">API Key</label>
            <div class="relative flex gap-2">
              <div class="relative flex-1">
                <input type="password" id="apiKey" class="w-full rounded-lg px-4 py-2.5 pr-10" placeholder="sk-xxx or PROXY_KEY or PROXY_KEY:REFRESH_TOKEN" oninput="updateAuthMode()">
                <button type="button" onclick="toggleKeyVisibility()" class="absolute right-3 top-1/2 -translate-y-1/2 p-1 hover:opacity-70 transition-opacity" style="color: var(--text-muted);" title="Show/Hide">
                  <span id="toggleKeyIcon">👁️</span>
                </button>
              </div>
              <button type="button" onclick="copyApiKey(this)" class="px-3 py-2.5 rounded-lg hover:opacity-80 transition-opacity" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text-muted);" title="Copy">📋</button>
              <button type="button" onclick="clearApiKey()" class="px-3 py-2.5 rounded-lg hover:opacity-80 transition-opacity" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text-muted);" title="Clear">🗑️</button>
            </div>
            <div id="authModeDisplay" class="mt-2 text-sm flex items-center gap-2">
              <span id="authModeIcon">🔒</span>
              <span id="authModeText" style="color: var(--text-muted);">Supports sk-xxx / PROXY_KEY / PROXY_KEY:TOKEN formats</span>
            </div>
          </div>

          <div>
            <label class="block text-sm font-medium mb-2" style="color: var(--text-muted);">Model</label>
            <select id="model" class="w-full rounded-lg px-4 py-2.5">
              {models_options}
            </select>
          </div>

          <div>
            <div class="flex justify-between items-center mb-2">
              <label class="text-sm font-medium" style="color: var(--text-muted);">Message content</label>
              <button type="button" onclick="clearMessage()" class="text-xs px-2.5 py-1 rounded-lg hover:opacity-80 transition-opacity" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text-muted);">🗑️ Clear</button>
            </div>
            <textarea id="message" rows="4" class="w-full rounded-lg px-4 py-3" placeholder="Enter your message...">Hello! Please introduce yourself briefly.</textarea>
          </div>

          <div class="flex flex-wrap items-center gap-4 p-4 rounded-lg" style="background: var(--bg-input);">
            <label class="flex items-center gap-2 cursor-pointer">
              <input type="checkbox" id="stream" checked class="w-4 h-4 rounded accent-indigo-500">
              <span class="text-sm">Streaming response</span>
            </label>
            <div class="flex items-center gap-3">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="apiFormat" value="openai" checked class="w-4 h-4 accent-indigo-500">
                <span class="text-sm">OpenAI format</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="radio" name="apiFormat" value="anthropic" class="w-4 h-4 accent-indigo-500">
                <span class="text-sm">Anthropic format</span>
              </label>
            </div>
          </div>

          <button id="sendBtn" onclick="sendRequest()" class="btn-primary w-full py-3.5 text-lg font-medium">
            <span id="sendBtnText" class="flex items-center justify-center gap-2">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
              Send request
            </span>
            <span id="sendBtnLoading" class="hidden flex items-center justify-center gap-2"><span class="loading-spinner mr-2"></span>Requesting...</span>
          </button>
        </div>
      </div>

      <!-- Response Panel -->
      <div class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📤</div>
          <h2 class="text-xl font-semibold">Response</h2>
        </div>
        <div id="response" class="rounded-xl p-4 min-h-[300px] whitespace-pre-wrap text-sm font-mono overflow-auto" style="background: var(--bg-input); border: 1px solid var(--border);">
          <span style="color: var(--text-muted);">Response will appear here...</span>
        </div>
        <div id="stats" class="mt-4 text-sm flex items-center gap-2" style="color: var(--text-muted);"></div>
      </div>
    </div>
  </main>

  {COMMON_FOOTER}

  <script>
    function toggleKeyVisibility() {{
      const input = document.getElementById('apiKey');
      const icon = document.getElementById('toggleKeyIcon');
      if (input.type === 'password') {{
        input.type = 'text';
        icon.textContent = '🙈';
      }} else {{
        input.type = 'password';
        icon.textContent = '👁️';
      }}
    }}

    function copyApiKey(btn) {{
      const input = document.getElementById('apiKey');
      if (!input.value) return;
      navigator.clipboard.writeText(input.value);
      if (btn) {{
        const original = btn.textContent;
        btn.textContent = '✅';
        setTimeout(() => btn.textContent = original, 1000);
      }}
    }}

    function clearApiKey() {{
      document.getElementById('apiKey').value = '';
      localStorage.removeItem('playground_api_key');
      updateAuthMode();
    }}

    function clearMessage() {{
      document.getElementById('message').value = '';
    }}

    function updateAuthMode() {{
      const apiKey = document.getElementById('apiKey').value;
      const iconEl = document.getElementById('authModeIcon');
      const textEl = document.getElementById('authModeText');

      // Persist to localStorage
      if (apiKey) {{
        localStorage.setItem('playground_api_key', apiKey);
      }} else {{
        localStorage.removeItem('playground_api_key');
      }}

      if (!apiKey) {{
        iconEl.textContent = '🔒';
        textEl.innerHTML = 'Supports sk-xxx / PROXY_KEY / PROXY_KEY:TOKEN formats';
        textEl.style.color = 'var(--text-muted)';
        return;
      }}

      if (apiKey.startsWith('sk-')) {{
        iconEl.textContent = '🔑';
        textEl.innerHTML = '<span style="color: #22c55e; font-weight: 600;">User API key</span> <span style="color: var(--text-muted);">- Uses your tokens or the public pool</span>';
      }} else if (apiKey.includes(':')) {{
        iconEl.textContent = '👥';
        textEl.innerHTML = '<span style="color: #3b82f6; font-weight: 600;">Combined mode</span> <span style="color: var(--text-muted);">- PROXY_KEY:REFRESH_TOKEN</span>';
      }} else {{
        iconEl.textContent = '🔐';
        textEl.innerHTML = '<span style="color: #f59e0b; font-weight: 600;">Simple mode</span> <span style="color: var(--text-muted);">- Use server token</span>';
      }}
    }}

    async function sendRequest() {{
      const apiKey = document.getElementById('apiKey').value;
      const model = document.getElementById('model').value;
      const message = document.getElementById('message').value;
      const stream = document.getElementById('stream').checked;
      const format = document.querySelector('input[name="apiFormat"]:checked').value;

      const responseEl = document.getElementById('response');
      const statsEl = document.getElementById('stats');
      const sendBtn = document.getElementById('sendBtn');
      const sendBtnText = document.getElementById('sendBtnText');
      const sendBtnLoading = document.getElementById('sendBtnLoading');

      // Show loading state
      sendBtn.disabled = true;
      sendBtnText.classList.add('hidden');
      sendBtnLoading.classList.remove('hidden');
      responseEl.innerHTML = '<span class="loading-pulse" style="color: var(--text-muted);">Requesting...</span>';
      statsEl.textContent = '';

      const startTime = Date.now();

      try {{
        const endpoint = format === 'openai' ? '/v1/chat/completions' : '/v1/messages';
        const headers = {{
          'Content-Type': 'application/json',
        }};

        if (format === 'openai') {{
          headers['Authorization'] = 'Bearer ' + apiKey;
        }} else {{
          headers['x-api-key'] = apiKey;
        }}

        const body = format === 'openai' ? {{
          model,
          messages: [{{ role: 'user', content: message }}],
          stream
        }} : {{
          model,
          max_tokens: 1024,
          messages: [{{ role: 'user', content: message }}],
          stream
        }};

        const response = await fetch(endpoint, {{
          method: 'POST',
          headers,
          body: JSON.stringify(body)
        }});

        if (!response.ok) {{
          const error = await response.text();
          throw new Error(error);
        }}

        if (stream) {{
          responseEl.textContent = '';
          const reader = response.body.getReader();
          const decoder = new TextDecoder();
          let fullContent = '';
          let buffer = '';

          while (true) {{
            const {{ done, value }} = await reader.read();
            if (done) break;

            buffer += decoder.decode(value, {{ stream: true }});
            const lines = buffer.split('\\n');
            buffer = lines.pop() || '';

            for (let i = 0; i < lines.length; i++) {{
              const line = lines[i].trim();

              if (format === 'openai') {{
                if (line.startsWith('data: ') && !line.includes('[DONE]')) {{
                  try {{
                    const data = JSON.parse(line.slice(6));
                    const content = data.choices?.[0]?.delta?.content || '';
                    fullContent += content;
                  }} catch {{}}
                }}
              }} else if (format === 'anthropic') {{
                if (line.startsWith('event: content_block_delta')) {{
                  const nextLine = lines[i + 1];
                  if (nextLine && nextLine.trim().startsWith('data: ')) {{
                    try {{
                      const data = JSON.parse(nextLine.trim().slice(6));
                      if (data.delta?.text) {{
                        fullContent += data.delta.text;
                      }}
                    }} catch {{}}
                  }}
                }}
              }}
            }}
            responseEl.textContent = fullContent;
          }}
        }} else {{
          const data = await response.json();
          if (format === 'openai') {{
            responseEl.textContent = data.choices?.[0]?.message?.content || JSON.stringify(data, null, 2);
          }} else {{
            const text = data.content?.find(c => c.type === 'text')?.text || JSON.stringify(data, null, 2);
            responseEl.textContent = text;
          }}
        }}

        const duration = ((Date.now() - startTime) / 1000).toFixed(2);
        statsEl.textContent = 'Time: ' + duration + 's';

      }} catch (e) {{
        responseEl.textContent = 'Error: ' + e.message;
      }} finally {{
        // Restore button state
        sendBtn.disabled = false;
        sendBtnText.classList.remove('hidden');
        sendBtnLoading.classList.add('hidden');
      }}
    }}

    // Restore API key on page load
    (function() {{
      const savedKey = localStorage.getItem('playground_api_key');
      if (savedKey) {{
        document.getElementById('apiKey').value = savedKey;
        updateAuthMode();
      }}
    }})();
  </script>
</body>
</html>'''


def render_deploy_page() -> str:
    """Render the deployment guide page."""
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}</head>
<body>
  {COMMON_NAV}

  <main class="max-w-7xl mx-auto px-4 py-12">
    <div class="text-center mb-12">
      <h1 class="text-4xl font-bold mb-4">
        <span class="gradient-text">Deployment guide</span>
      </h1>
      <p style="color: var(--text-muted);">Quickly deploy your own KiroGate instance</p>
    </div>

    <div class="space-y-8">
      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📋</div>
          <h2 class="text-2xl font-semibold">Environment requirements</h2>
        </div>
        <div class="grid sm:grid-cols-3 gap-4">
          <div class="p-4 rounded-xl text-center" style="background: var(--bg-input); border: 1px solid var(--border);">
            <div class="text-3xl mb-2">🐍</div>
            <div class="font-medium">Python 3.10+</div>
          </div>
          <div class="p-4 rounded-xl text-center" style="background: var(--bg-input); border: 1px solid var(--border);">
            <div class="text-3xl mb-2">📦</div>
            <div class="font-medium">pip or poetry</div>
          </div>
          <div class="p-4 rounded-xl text-center" style="background: var(--bg-input); border: 1px solid var(--border);">
            <div class="text-3xl mb-2">🌐</div>
            <div class="font-medium">Network connectivity</div>
          </div>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">⚙️</div>
          <h2 class="text-2xl font-semibold">Environment variables</h2>
        </div>
        <pre class="p-4 rounded-lg overflow-x-auto text-sm">
# Required
PROXY_API_KEY="your-secret-api-key"      # Proxy server password

# Optional (required only for simple mode)
# If you use combined mode (PROXY_API_KEY:REFRESH_TOKEN), you can skip this.
REFRESH_TOKEN="your-kiro-refresh-token"  # Kiro Refresh Token

# Other optional settings
KIRO_REGION="us-east-1"                  # AWS region
PROFILE_ARN="arn:aws:..."                # Profile ARN
LOG_LEVEL="INFO"                          # Log level

# Or use a credentials file
KIRO_CREDS_FILE="~/.kiro/credentials.json"</pre>

        <div class="p-4 rounded-xl mt-4" style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1)); border: 1px solid rgba(99, 102, 241, 0.2);">
          <p class="text-sm font-semibold mb-2" style="color: var(--text);">💡 Configuration notes</p>
          <ul class="text-sm space-y-1.5" style="color: var(--text-muted);">
            <li>• <strong>Simple mode</strong>: You must configure the <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-input);">REFRESH_TOKEN</code> environment variable.</li>
            <li>• <strong>Combined mode (recommended)</strong>: No need to configure <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-input);">REFRESH_TOKEN</code>; users pass it in their requests.</li>
            <li>• <strong>Multi-tenant deployment</strong>: Combined mode lets multiple users share the same gateway instance.</li>
          </ul>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">🐍</div>
          <h2 class="text-2xl font-semibold">Run locally</h2>
        </div>
        <pre class="p-4 rounded-lg overflow-x-auto text-sm">
# Clone repository
git clone https://github.com/dext7r/KiroGate.git
cd KiroGate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env and fill in configuration

# Start service
python main.py</pre>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">🐳</div>
          <h2 class="text-2xl font-semibold">Docker deployment</h2>
        </div>

        <div class="space-y-6">
          <div>
            <h3 class="text-lg font-medium mb-3 text-emerald-400">Docker Compose (recommended)</h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm">
# Copy config file
cp .env.example .env
# Edit .env and fill in your credentials
# Start service (automatically creates persistent volume)
docker-compose up -d
# View logs
docker logs -f kirogate</pre>
          </div>

            <h3 class="text-lg font-medium mb-3 text-blue-400">Run Docker manually</h3>
            <pre class="p-4 rounded-lg overflow-x-auto text-sm">
docker build -t kirogate .
docker run -d -p 8000:8000 \\
  -v kirogate_data:/app/data \\
  -e PROXY_API_KEY="your-key" \\
  -e ADMIN_PASSWORD="your-admin-pwd" \\
  --name kirogate kirogate</pre>
          </div>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">🚀</div>
          <h2 class="text-2xl font-semibold">Fly.io deployment</h2>
        </div>
        <pre class="p-4 rounded-lg overflow-x-auto text-sm">
# 1. Install Fly CLI and log in
curl -L https://fly.io/install.sh | sh
fly auth login

# 2. Create app
fly apps create kirogate

# 3. Create volume (important: prevent data loss)
fly volumes create kirogate_data --region nrt --size 1

# 4. Set environment variables
fly secrets set PROXY_API_KEY="your-password"
fly secrets set ADMIN_PASSWORD="your-admin-password"
fly secrets set ADMIN_SECRET_KEY="your-random-secret"

# 5. Deploy
fly deploy</pre>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--danger), #f97316);">💾</div>
          <h2 class="text-2xl font-semibold">Data persistence</h2>
        </div>
        <div class="p-4 rounded-xl mb-4" style="background: rgba(239, 68, 68, 0.1); border: 1px solid rgba(239, 68, 68, 0.3);">
          <p class="text-sm font-semibold text-red-400">⚠️ Important notice</p>
          <p class="text-sm mt-1" style="color: var(--text-muted);">User data (database) must be stored persistently, otherwise each deployment will wipe all users, tokens and API keys!</p>
        </div>
        <div class="grid sm:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
            <p class="font-medium text-emerald-400 mb-2">🐳 Docker Compose</p>
            <p class="text-sm" style="color: var(--text-muted);">Named volume <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-card);">kirogate_data:/app/data</code> is configured; use <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-card);">docker-compose down</code> to keep data.</p>
          </div>
          <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
            <p class="font-medium text-blue-400 mb-2">🚀 Fly.io</p>
            <p class="text-sm" style="color: var(--text-muted);">Create the volume manually: <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-card);">fly volumes create kirogate_data --region nrt --size 1</code></p>
          </div>
        </div>
      </section>

      <section class="card">
        <div class="flex items-center gap-3 mb-6">
          <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">🔐</div>
          <h2 class="text-2xl font-semibold">Get Refresh Token</h2>
        </div>

        <div class="space-y-4">
          <div class="p-4 rounded-xl" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(16, 185, 129, 0.05)); border: 1px solid rgba(16, 185, 129, 0.2);">
            <p class="text-sm font-semibold mb-3 text-emerald-400">🌐 Method 1: Get via browser (recommended)</p>
            <ol class="text-sm space-y-2" style="color: var(--text-muted);">
              <li><span class="inline-flex items-center justify-center w-5 h-5 rounded-full text-xs font-bold mr-2" style="background: var(--primary); color: white;">1</span>Open <a href="https://app.kiro.dev/account/usage" target="_blank" class="text-indigo-400 hover:underline">https://app.kiro.dev/account/usage</a> and log in.</li>
              <li><span class="inline-flex items-center justify-center w-5 h-5 rounded-full text-xs font-bold mr-2" style="background: var(--primary); color: white;">2</span>Press <kbd class="px-1.5 py-0.5 rounded text-xs" style="background: var(--bg-input); border: 1px solid var(--border);">F12</kbd> to open DevTools.</li>
              <li><span class="inline-flex items-center justify-center w-5 h-5 rounded-full text-xs font-bold mr-2" style="background: var(--primary); color: white;">3</span>Click <strong>Application</strong> → <strong>Storage</strong> → <strong>Cookies</strong>.</li>
              <li><span class="inline-flex items-center justify-center w-5 h-5 rounded-full text-xs font-bold mr-2" style="background: var(--primary); color: white;">4</span>Select <code class="px-1.5 py-0.5 rounded" style="background: var(--bg-input);">https://app.kiro.dev</code>.</li>
              <li><span class="inline-flex items-center justify-center w-5 h-5 rounded-full text-xs font-bold mr-2" style="background: var(--primary); color: white;">5</span>Copy the value of <code class="text-emerald-400">RefreshToken</code>.</li>
            </ol>
          </div>

          <div class="p-4 rounded-xl" style="background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1)); border: 1px solid rgba(99, 102, 241, 0.2);">
            <p class="text-sm font-semibold mb-2" style="color: var(--text);">🛠️ Method 2: Kiro Account Manager</p>
            <p class="text-sm" style="color: var(--text-muted);">
              Use <a href="https://github.com/chaogei/Kiro-account-manager" class="text-indigo-400 hover:underline font-medium" target="_blank">Kiro Account Manager</a>
              to easily manage Refresh Tokens for multiple accounts.
            </p>
          </div>
        </div>
      </section>
    </div>
  </main>

  {COMMON_FOOTER}
</body>
</html>'''


def render_status_page(status_data: dict) -> str:
    """Render the status page."""
    status_color = "#10b981" if status_data.get("status") == "healthy" else "#ef4444"
    token_color = "#10b981" if status_data.get("token_valid") else "#ef4444"

    common_head = _render_common_head()

    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}
  <meta http-equiv="refresh" content="30">
</head>
<body>
  {COMMON_NAV}

  <main class="max-w-4xl mx-auto px-4 py-12">
    <div class="text-center mb-10">
      <h1 class="text-4xl font-bold mb-4">
        <span class="gradient-text">System status</span>
      </h1>
      <p style="color: var(--text-muted);">Monitor service status in real time</p>
    </div>

    <div class="grid md:grid-cols-2 gap-6 mb-8">
      <div class="card text-center stat-card">
        <h2 class="text-lg font-semibold mb-4" style="color: var(--text-muted);">Service status</h2>
        <div class="flex items-center justify-center gap-3">
          <div class="w-4 h-4 rounded-full animate-pulse" style="background: {status_color};"></div>
          <span class="text-3xl font-bold">{status_data.get("status", "unknown").upper()}</span>
        </div>
      </div>
      <div class="card text-center">
        <h2 class="text-lg font-semibold mb-4" style="color: var(--text-muted);">Token status</h2>
        <div class="flex items-center justify-center gap-3">
          <div class="w-4 h-4 rounded-full" style="background: {token_color};"></div>
          <span class="text-3xl font-bold">{"VALID" if status_data.get("token_valid") else "INVALID/NOT CONFIGURED"}</span>
        </div>
      </div>
    </div>

    <div class="card mb-8">
      <div class="flex items-center gap-3 mb-6">
        <div class="w-10 h-10 rounded-lg flex items-center justify-center text-xl" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📊</div>
        <h2 class="text-xl font-semibold">Details</h2>
      </div>
      <div class="grid grid-cols-2 gap-4">
        <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
          <p class="text-sm mb-1" style="color: var(--text-muted);">Version</p>
          <p class="font-mono text-lg font-medium">{status_data.get("version", "unknown")}</p>
        </div>
        <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
          <p class="text-sm mb-1" style="color: var(--text-muted);">Cache size</p>
          <p class="font-mono text-lg font-medium">{status_data.get("cache_size", 0)}</p>
        </div>
        <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
          <p class="text-sm mb-1" style="color: var(--text-muted);">Last update</p>
          <p class="font-mono text-sm">{status_data.get("cache_last_update", "N/A")}</p>
        </div>
        <div class="p-4 rounded-xl" style="background: var(--bg-input); border: 1px solid var(--border);">
          <p class="text-sm mb-1" style="color: var(--text-muted);">Timestamp</p>
          <p class="font-mono text-sm">{status_data.get("timestamp", "N/A")}</p>
        </div>
      </div>
    </div>

    <p class="text-sm text-center" style="color: var(--text-muted);">
      <span class="inline-flex items-center gap-2">
        <span class="loading-spinner"></span>
        Page auto-refreshes every 30 seconds
      </span>
    </p>
  </main>

  {COMMON_FOOTER}
</body>
</html>'''


def render_dashboard_page() -> str:
    """Render the dashboard page with metrics."""
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}
<style>
.mc{{background:var(--bg-card);border:1px solid var(--border);border-radius:1rem;padding:1.25rem;text-align:center;transition:all .3s ease}}
.mc:hover{{border-color:var(--primary);transform:translateY(-2px);box-shadow:var(--shadow-lg),var(--glow)}}
.mi{{font-size:2rem;margin-bottom:.75rem}}
.stat-value{{font-size:1.75rem;font-weight:700;line-height:1.2}}
.stat-label{{font-size:.75rem;margin-top:.5rem;color:var(--text-muted)}}
.chart-card{{background:var(--bg-card);border:1px solid var(--border);border-radius:1rem;padding:1.5rem;box-shadow:var(--shadow)}}
.chart-title{{font-size:1rem;font-weight:600;margin-bottom:1rem;display:flex;align-items:center;gap:.5rem}}
</style>
</head>
<body>
  {COMMON_NAV}
  <main class="max-w-7xl mx-auto px-4 py-8">
    <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-8">
      <div>
        <h1 class="text-3xl font-bold">
          <span class="gradient-text">Dashboard</span>
        </h1>
        <p class="text-sm mt-1" style="color: var(--text-muted);">Monitor request metrics in real time</p>
      </div>
      <button onclick="refreshData()" class="btn-primary flex items-center gap-2">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
        Refresh
      </button>
    </div>

    <!-- Primary Stats -->
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6 kpi-grid">
      <div class="mc">
        <div class="mi">📈</div>
        <div class="stat-value text-indigo-400" id="totalRequests">-</div>
        <div class="stat-label">Total requests</div>
      </div>
      <div class="mc">
        <div class="mi">✅</div>
        <div class="stat-value text-emerald-400" id="successRate">-</div>
        <div class="stat-label">Success rate</div>
      </div>
      <div class="mc">
        <div class="mi">⏱️</div>
        <div class="stat-value text-amber-400" id="avgResponseTime">-</div>
        <div class="stat-label">Average latency</div>
      </div>
      <div class="mc">
        <div class="mi">🕐</div>
        <div class="stat-value text-purple-400" id="uptime">-</div>
        <div class="stat-label">Uptime</div>
      </div>
    </div>

    <!-- Secondary Stats -->
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
      <div class="mc">
        <div class="mi">⚡</div>
        <div class="stat-value text-blue-400" style="font-size:1.5rem" id="streamRequests">-</div>
        <div class="stat-label">Streaming requests</div>
      </div>
      <div class="mc">
        <div class="mi">💾</div>
        <div class="stat-value text-cyan-400" style="font-size:1.5rem" id="nonStreamRequests">-</div>
        <div class="stat-label">Non-streaming requests</div>
      </div>
      <div class="mc">
        <div class="mi">❌</div>
        <div class="stat-value text-red-400" style="font-size:1.5rem" id="failedRequests">-</div>
        <div class="stat-label">Failed requests</div>
      </div>
      <div class="mc">
        <div class="mi">🤖</div>
        <div class="stat-value text-emerald-400" style="font-size:1.25rem" id="topModel">-</div>
        <div class="stat-label">Top model</div>
      </div>
    </div>

    <!-- API Type Stats -->
    <div class="grid grid-cols-2 gap-4 mb-8">
      <div class="mc">
        <div class="mi">🟢</div>
        <div class="stat-value text-emerald-400" style="font-size:1.5rem" id="openaiRequests">-</div>
        <div class="stat-label">OpenAI API</div>
      </div>
      <div class="mc">
        <div class="mi">🟣</div>
        <div class="stat-value text-purple-400" style="font-size:1.5rem" id="anthropicRequests">-</div>
        <div class="stat-label">Anthropic API</div>
      </div>
    </div>

    <!-- Charts -->
    <div class="grid lg:grid-cols-2 gap-6 mb-8">
      <div class="chart-card">
        <h2 class="chart-title">
          <span class="w-8 h-8 rounded-lg flex items-center justify-center text-sm" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📈</span>
          Requests in last 24 hours
        </h2>
        <div id="latencyChart" style="height:280px"></div>
      </div>
      <div class="chart-card">
        <h2 class="chart-title">
          <span class="w-8 h-8 rounded-lg flex items-center justify-center text-sm" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📊</span>
          Status distribution
        </h2>
        <div style="height:280px;position:relative">
          <canvas id="statusChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Recent Requests -->
    <div class="chart-card">
      <h2 class="chart-title">
        <span class="w-8 h-8 rounded-lg flex items-center justify-center text-sm" style="background: linear-gradient(135deg, var(--primary), var(--accent));">📋</span>
        Recent requests
      </h2>
      <div class="table-responsive">
        <table class="w-full text-sm data-table">
          <thead>
            <tr class="text-left" style="color:var(--text-muted);border-bottom:1px solid var(--border)">
              <th class="py-3 px-3">Time</th>
              <th class="py-3 px-3">API</th>
              <th class="py-3 px-3">Path</th>
              <th class="py-3 px-3">Status</th>
              <th class="py-3 px-3">Latency</th>
              <th class="py-3 px-3">Model</th>
            </tr>
          </thead>
          <tbody id="recentRequestsTable">
            <tr><td colspan="6" class="py-6 text-center" style="color:var(--text-muted)">Loading...</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </main>
  {COMMON_FOOTER}
  <script>
let lc,sc;
const START_TIME = null;
const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
async function refreshData(){{
  try{{
    const r=await fetch('/api/metrics'),d=await r.json();
    document.getElementById('totalRequests').textContent=d.totalRequests||0;
    document.getElementById('successRate').textContent=d.totalRequests>0?((d.successRequests/d.totalRequests)*100).toFixed(1)+'%':'0%';
    document.getElementById('avgResponseTime').textContent=(d.avgResponseTime||0).toFixed(0)+'ms';

    const startTime = d.startTime || START_TIME || Date.now();
    const now=Date.now();
    const u=Math.max(0, Math.floor((now-startTime)/1000));
    const days=Math.floor(u/86400);
    const hours=Math.floor((u%86400)/3600);
    const mins=Math.floor((u%3600)/60);
    document.getElementById('uptime').textContent=days>0?days+'d '+hours+'h':hours+'h '+mins+'m';

    document.getElementById('streamRequests').textContent=d.streamRequests||0;
    document.getElementById('nonStreamRequests').textContent=d.nonStreamRequests||0;
    document.getElementById('failedRequests').textContent=d.failedRequests||0;

    const m=Object.entries(d.modelUsage||{{}}).filter(e=>e[0]!=='unknown').sort((a,b)=>b[1]-a[1])[0];
    const formatModel=(name)=>{{
      if(!name)return'-';
      let n=name.replace(/-\\d{{8}}$/,'');
      const parts=n.split('-');
      if(parts.length<=2)return n;
      if(n.includes('claude')){{
        const ver=parts.filter(p=>/^\\d+$/.test(p)).join('.');
        const type=parts.find(p=>['opus','sonnet','haiku'].includes(p))||parts[parts.length-1];
        return ver?type+'-'+ver:type;
      }}
      return parts.slice(-2).join('-');
    }};
    document.getElementById('topModel').textContent=m?formatModel(m[0]):'-';
    document.getElementById('openaiRequests').textContent=(d.apiTypeUsage||{{}}).openai||0;
    document.getElementById('anthropicRequests').textContent=(d.apiTypeUsage||{{}}).anthropic||0;

    const hr=d.hourlyRequests||[];
    lc.setOption({{
      xAxis:{{data:hr.map(h=>new Date(h.hour).getHours()+':00')}},
      series:[{{data:hr.map(h=>h.count)}}]
    }});

    sc.data.datasets[0].data=[d.successRequests||0,d.failedRequests||0];
    sc.update();

    const rq=(d.recentRequests||[]).slice(-10).reverse();
    const tb=document.getElementById('recentRequestsTable');
    tb.innerHTML=rq.length?rq.map(q=>`
      <tr class="table-row">
        <td class="py-3 px-3">${{new Date(q.timestamp).toLocaleTimeString()}}</td>
        <td class="py-3 px-3"><span class="text-xs px-2 py-1 rounded-md ${{q.apiType==='anthropic'?'bg-purple-500/20 text-purple-400':'bg-emerald-500/20 text-emerald-400'}}">${{q.apiType}}</span></td>
        <td class="py-3 px-3 font-mono text-xs">${{q.path}}</td>
        <td class="py-3 px-3 ${{q.status<400?'text-emerald-400':'text-red-400'}}">${{q.status}}</td>
        <td class="py-3 px-3">${{q.duration.toFixed(0)}}ms</td>
        <td class="py-3 px-3">${{q.model||'-'}}</td>
      </tr>`).join(''):'<tr><td colspan="6" class="py-6 text-center" style="color:var(--text-muted)">No requests yet</td></tr>';
  }}catch(e){{console.error(e)}}
}}

// Wait for echarts and Chart to finish loading
function initDashboardCharts() {{
  if (typeof echarts === 'undefined' || typeof Chart === 'undefined') {{
    setTimeout(initDashboardCharts, 100);
    return;
  }}
  lc=echarts.init(document.getElementById('latencyChart'));
lc.setOption({{
  tooltip:{{trigger:'axis',backgroundColor:isDark?'rgba(17,24,39,0.95)':'rgba(255,255,255,0.95)',borderColor:isDark?'#334155':'#e2e8f0',textStyle:{{color:isDark?'#e2e8f0':'#0f172a'}}}},
  grid:{{left:'3%',right:'4%',bottom:'3%',containLabel:true}},
  xAxis:{{type:'category',data:[],axisLabel:{{color:isDark?'#94a3b8':'#64748b',fontSize:11}},axisLine:{{lineStyle:{{color:isDark?'#334155':'#e2e8f0'}}}}}},
  yAxis:{{type:'value',name:'Requests',nameTextStyle:{{color:isDark?'#94a3b8':'#64748b'}},axisLabel:{{color:isDark?'#94a3b8':'#64748b'}},axisLine:{{lineStyle:{{color:isDark?'#334155':'#e2e8f0'}}}},splitLine:{{lineStyle:{{color:isDark?'#1e293b':'#f1f5f9'}}}}}},
  series:[{{
    type:'bar',
    data:[],
    itemStyle:{{
      color:new echarts.graphic.LinearGradient(0,0,0,1,[
        {{offset:0,color:'#818cf8'}},
        {{offset:1,color:'#6366f1'}}
      ]),
      borderRadius:[6,6,0,0]
    }},
    emphasis:{{itemStyle:{{color:'#a5b4fc'}}}}
  }}]
}});

sc=new Chart(document.getElementById('statusChart'),{{
  type:'doughnut',
  data:{{
    labels:['Success','Failure'],
    datasets:[{{data:[0,0],backgroundColor:['#10b981','#ef4444'],borderWidth:0,hoverOffset:8}}]
  }},
  options:{{
    responsive:true,
    maintainAspectRatio:false,
    cutout:'65%',
    plugins:{{
      legend:{{position:'bottom',labels:{{color:isDark?'#94a3b8':'#64748b',padding:20,font:{{size:13}}}}}}
    }}
  }}
}});

  refreshData();
  setInterval(refreshData,5000);
  window.addEventListener('resize',()=>lc.resize());
}}

// Initialize charts after page load
if (document.readyState === 'loading') {{
  document.addEventListener('DOMContentLoaded', initDashboardCharts);
}} else {{
  initDashboardCharts();
}}
  </script>
</body>
</html>'''


def render_swagger_page() -> str:
    """Render the Swagger UI page."""
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  {common_head}
  <link rel="stylesheet" href="{get_asset_url("cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css")}">
  <style>
    .swagger-ui .topbar {{ display: none; }}
    .swagger-ui .info .title {{ font-size: 2rem; }}
    .swagger-ui .opblock-tag {{ font-size: 1.2rem; }}
    .swagger-ui .opblock.opblock-post {{ border-color: #49cc90; background: rgba(73, 204, 144, 0.1); }}
    .swagger-ui .opblock.opblock-get {{ border-color: #61affe; background: rgba(97, 175, 254, 0.1); }}
    .swagger-ui {{ background: var(--bg); }}
    .swagger-ui .info .title, .swagger-ui .info .base-url {{ color: var(--text); }}
    .swagger-ui .opblock-tag {{ color: var(--text); }}
    .swagger-ui .opblock-summary-description {{ color: var(--text-muted); }}
  </style>
</head>
<body>
  {COMMON_NAV}
  <main class="max-w-7xl mx-auto px-4 py-6">
    <div id="swagger-ui"></div>
  </main>
  {COMMON_FOOTER}
  <script src="{get_asset_url("cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js")}"></script>
  <script>
    window.onload = function() {{
      SwaggerUIBundle({{
        url: "/openapi.json",
        dom_id: '#swagger-ui',
        deepLinking: true,
        persistAuthorization: true,
        presets: [
          SwaggerUIBundle.presets.apis,
          SwaggerUIBundle.SwaggerUIStandalonePreset
        ],
        layout: "BaseLayout",
        defaultModelsExpandDepth: 1,
        defaultModelExpandDepth: 1,
        docExpansion: "list",
        filter: true,
        showExtensions: true,
        showCommonExtensions: true,
        syntaxHighlight: {{
          activate: true,
          theme: "monokai"
        }}
      }});
    }}
  </script>
</body>
</html>'''


def render_admin_login_page(error: str = "") -> str:
    """Render the admin login page."""
    safe_error = html.escape(error) if error else ''
    error_html = f'<div class="bg-red-500/20 border border-red-500 text-red-400 px-4 py-3 rounded-lg mb-4">{safe_error}</div>' if safe_error else ''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Admin Login - KiroGate</title>
  <meta name="robots" content="noindex, nofollow">
  <script src="{get_asset_url("cdn.tailwindcss.com")}"></script>
  <style>
    :root {{ --bg-main: #f4f7fb; --bg-card: rgba(255, 255, 255, 0.82); --text: #0f172a; --text-muted: #64748b; --border: rgba(148, 163, 184, 0.35); --primary: #38bdf8; --bg-input: rgba(255, 255, 255, 0.9); }}
    .dark {{ --bg-main: #05070f; --bg-card: rgba(15, 23, 42, 0.8); --text: #e2e8f0; --text-muted: #94a3b8; --border: rgba(148, 163, 184, 0.2); --bg-input: rgba(15, 23, 42, 0.85); }}
    body {{ background: var(--bg-main); color: var(--text); font-family: 'Sora', 'Noto Sans SC', system-ui, sans-serif; min-height: 100vh; display: flex; align-items: center; justify-content: center; transition: background .3s, color .3s; }}
    .card {{ background: var(--bg-card); border: 1px solid var(--border); }}
    input {{ background: var(--bg-input); border-color: var(--border); color: var(--text); }}
  </style>
</head>
<body>
  <button onclick="toggleTheme()" class="fixed top-4 right-4 p-2 rounded-lg" style="background: var(--bg-card); border: 1px solid var(--border);">
    <span id="themeIcon">🌙</span>
  </button>
  <div class="w-full max-w-md px-6">
    <div class="card rounded-xl p-8 shadow-2xl">
      <div class="text-center mb-8">
        <span class="text-4xl">🔐</span>
        <h1 class="text-2xl font-bold mt-4">Admin Login</h1>
        <p class="text-sm mt-2" style="color: var(--text-muted);">KiroGate Admin Panel</p>
      </div>

      {error_html}

      <form action="/admin/login" method="POST" class="space-y-6">
        <div>
          <label class="block text-sm mb-2" style="color: var(--text-muted);">Admin password</label>
          <input type="password" name="password" required autofocus
            class="w-full px-4 py-3 rounded-lg border focus:outline-none focus:ring-2 focus:ring-indigo-500"
            placeholder="Enter admin password">
        </div>
        <button type="submit" class="w-full py-3 rounded-lg font-semibold text-white transition-all hover:opacity-90"
          style="background: var(--primary);">
          Sign in
        </button>
      </form>

      <div class="mt-6 text-center">
        <a href="/" class="text-sm hover:underline" style="color: #6366f1;">← Back to Home</a>
      </div>
    </div>
  </div>
  <script>
    function initTheme() {{
      const saved = localStorage.getItem('theme');
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      const isDark = saved === 'dark' || (!saved && prefersDark);
      document.documentElement.classList.toggle('dark', isDark);
      document.getElementById('themeIcon').textContent = isDark ? '☀️' : '🌙';
    }}
    function toggleTheme() {{
      const isDark = document.documentElement.classList.toggle('dark');
      localStorage.setItem('theme', isDark ? 'dark' : 'light');
      document.getElementById('themeIcon').textContent = isDark ? '☀️' : '🌙';
    }}
    initTheme();
  </script>
</body>
</html>'''


def render_admin_page() -> str:
    """Render the admin dashboard page."""
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}
  <meta name="robots" content="noindex, nofollow">
  <style>
    .admin-header {{
      background: var(--bg-nav);
      border-bottom: 1px solid var(--border);
      backdrop-filter: blur(14px);
    }}
    .admin-shell {{
      position: relative;
    }}
    .card {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 1.5rem;
      box-shadow: var(--shadow);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
    }}
    .admin-tag {{
      background: rgba(56, 189, 248, 0.15);
      color: var(--primary);
      border: 1px solid rgba(56, 189, 248, 0.4);
    }}
    .btn {{
      padding: .5rem 1rem;
      border-radius: .75rem;
      font-weight: 600;
      transition: all .2s ease;
      cursor: pointer;
      background: var(--bg-input);
      border: 1px solid var(--border);
      color: var(--text);
    }}
    .btn:hover {{
      border-color: var(--border-dark);
      transform: translateY(-1px);
    }}
    .btn-primary {{
      background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 70%, var(--accent-2) 120%);
      color: #fff;
      border: 1px solid rgba(255, 255, 255, 0.08);
      box-shadow: 0 12px 24px rgba(56, 189, 248, 0.28);
    }}
    .btn-primary:hover {{ box-shadow: 0 16px 36px rgba(56, 189, 248, 0.35); }}
    .btn-danger {{
      background: rgba(244, 63, 94, 0.18);
      color: #fecdd3;
      border: 1px solid rgba(244, 63, 94, 0.4);
    }}
    .btn-success {{
      background: rgba(34, 197, 94, 0.18);
      color: #bbf7d0;
      border: 1px solid rgba(34, 197, 94, 0.4);
    }}
    .btn:disabled {{ opacity: 0.5; cursor: not-allowed; transform: none; }}
    .tab {{
      padding: .75rem 1.25rem;
      cursor: pointer;
      border-bottom: 2px solid transparent;
      transition: all .2s ease;
      letter-spacing: 0.02em;
    }}
    .tab:hover {{ color: var(--primary); }}
    .tab.active {{
      color: var(--primary);
      border-bottom-color: var(--primary);
      text-shadow: 0 0 18px rgba(56, 189, 248, 0.35);
    }}
    .table-row {{ border-bottom: 1px solid var(--border); }}
    .table-row:hover {{ background: var(--bg-hover); }}
    .switch {{ position: relative; width: 50px; height: 26px; }}
    .switch input {{ opacity: 0; width: 0; height: 0; }}
    .slider {{ position: absolute; cursor: pointer; inset: 0; background: #475569; border-radius: 26px; transition: .3s; }}
    .slider:before {{ content: ""; position: absolute; height: 20px; width: 20px; left: 3px; bottom: 3px; background: white; border-radius: 50%; transition: .3s; }}
    input:checked + .slider {{ background: var(--success); }}
    input:checked + .slider:before {{ transform: translateX(24px); }}
    .status-dot {{ width: 10px; height: 10px; border-radius: 50%; display: inline-block; }}
    .status-ok {{ background: var(--success); }}
    .status-error {{ background: var(--danger); }}
  </style>
</head>
<body>
  <!-- Admin Header -->
  <header class="sticky top-0 z-50 admin-header">
    <div class="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between">
      <div class="flex items-center gap-4">
        <a href="/" class="flex items-center gap-2 text-xl font-bold" style="color: var(--text); text-decoration: none;">
          <span>⚡</span>
          <span class="hidden sm:inline">KiroGate</span>
        </a>
        <span class="inline-flex items-center gap-1 px-2 py-1 rounded text-xs font-medium admin-tag">🛡️ Admin</span>
      </div>
      <nav class="hidden md:flex items-center gap-6">
        <a href="/" style="color: var(--text-muted); text-decoration: none;">Home</a>
        <a href="/docs" style="color: var(--text-muted); text-decoration: none;">Docs</a>
        <a href="/playground" style="color: var(--text-muted); text-decoration: none;">Playground</a>
        <a href="/dashboard" style="color: var(--text-muted); text-decoration: none;">Dashboard</a>
        <a href="/user" style="color: var(--text-muted); text-decoration: none;">Users</a>
      </nav>
      <div class="flex items-center gap-2">
        <button onclick="toggleTheme()" class="p-2 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);" title="Toggle theme">
          <span id="themeIcon">🌙</span>
        </button>
        <a href="/admin/logout" class="hidden sm:inline-block btn btn-danger text-sm">Logout</a>
        <button onclick="document.getElementById('adminMobileMenu').classList.toggle('hidden')" class="md:hidden p-2 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">☰</button>
      </div>
    </div>
    <!-- Mobile Menu -->
    <div id="adminMobileMenu" class="hidden md:hidden px-4 py-3" style="border-top: 1px solid var(--border);">
      <div class="flex flex-col gap-2">
        <a href="/" class="py-2 px-3 rounded" style="color: var(--text);">Home</a>
        <a href="/docs" class="py-2 px-3 rounded" style="color: var(--text);">Docs</a>
        <a href="/playground" class="py-2 px-3 rounded" style="color: var(--text);">Playground</a>
        <a href="/dashboard" class="py-2 px-3 rounded" style="color: var(--text);">Dashboard</a>
        <a href="/user" class="py-2 px-3 rounded" style="color: var(--text);">User Center</a>
        <a href="/admin/logout" class="py-2 px-3 rounded text-red-400">Sign out</a>
      </div>
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-4 py-6 admin-shell">
    <!-- Status Cards -->
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
      <div class="card text-center">
        <div class="text-2xl mb-2" id="siteIcon">🟢</div>
        <div class="flex items-center justify-center gap-2">
          <label class="switch" style="transform: scale(0.8);">
            <input type="checkbox" id="siteToggleQuick" checked onchange="toggleSite(this.checked)">
            <span class="slider"></span>
          </label>
        </div>
        <div class="text-sm mt-2" style="color: var(--text-muted);">Site toggle</div>
      </div>
      <div class="card text-center stat-card cursor-pointer hover:ring-2 hover:ring-indigo-500/50 transition-all" onclick="showTab('donated-tokens')">
        <div class="text-2xl mb-2">🔑</div>
        <div class="text-2xl font-bold" id="tokenStatus">-</div>
        <div class="text-sm" style="color: var(--text-muted);">Token status</div>
      </div>
      <div class="card text-center stat-card cursor-pointer hover:ring-2 hover:ring-indigo-500/50 transition-all" onclick="showTab('overview')">
        <div class="text-2xl mb-2">📊</div>
        <div class="text-2xl font-bold" id="totalRequests">-</div>
        <div class="text-sm" style="color: var(--text-muted);">Total requests</div>
      </div>
      <div class="card text-center stat-card cursor-pointer hover:ring-2 hover:ring-indigo-500/50 transition-all" onclick="showTab('tokens')">
        <div class="text-2xl mb-2">👥</div>
        <div class="text-2xl font-bold" id="cachedTokens">-</div>
        <div class="text-sm" style="color: var(--text-muted);">Cached users</div>
      </div>
    </div>

    <!-- Tabs -->
    <div class="flex flex-wrap border-b mb-6" style="border-color: var(--border);">
      <div class="tab active" onclick="showTab('overview')">📈 Overview</div>
      <div class="tab" onclick="showTab('users')">👥 Users</div>
      <div class="tab" onclick="showTab('donated-tokens')">🎁 Token Pool</div>
      <div class="tab" onclick="showTab('ip-stats')">🌐 IP Stats</div>
      <div class="tab" onclick="showTab('blacklist')">🚫 Blacklist</div>
      <div class="tab" onclick="showTab('tokens')">🔑 Cache</div>
      <div class="tab" onclick="showTab('announcement')">📣 Announcement</div>
      <div class="tab" onclick="showTab('system')">⚙️ System</div>
    </div>

    <!-- Tab Content: Overview -->
    <div id="tab-overview" class="tab-content">
        <div class="card">
        <h2 class="text-lg font-semibold mb-4">📊 Real-time Stats</h2>
        <div class="grid md:grid-cols-3 gap-4">
          <div style="background: var(--bg-input);" class="p-4 rounded-lg">
            <div class="text-sm" style="color: var(--text-muted);">Success rate</div>
            <div class="text-2xl font-bold text-green-400" id="successRate">-</div>
          </div>
          <div style="background: var(--bg-input);" class="p-4 rounded-lg">
            <div class="text-sm" style="color: var(--text-muted);">Average response time</div>
            <div class="text-2xl font-bold text-yellow-400" id="avgLatency">-</div>
          </div>
          <div style="background: var(--bg-input);" class="p-4 rounded-lg">
            <div class="text-sm" style="color: var(--text-muted);">Active connections</div>
            <div class="text-2xl font-bold text-blue-400" id="activeConns">-</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Tab Content: Users -->
    <div id="tab-users" class="tab-content hidden">
      <div class="card">
        <div class="flex flex-wrap justify-between items-center gap-4 mb-4 toolbar">
          <h2 class="text-lg font-semibold">👥 Registered User Management</h2>
          <div class="flex items-center gap-2">
            <input type="text" id="usersSearch" placeholder="Search username..." oninput="filterUsers()"
              class="px-3 py-2 rounded-lg text-sm w-40" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="usersStatusFilter" onchange="filterUsers()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="">All statuses</option>
              <option value="false">Active</option>
              <option value="true">Banned</option>
            </select>
            <input type="number" id="usersTrustLevel" min="0" placeholder="Trust level" oninput="filterUsers()"
              class="px-3 py-2 rounded-lg text-sm w-28" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="usersPageSize" onchange="filterUsers()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="10">10/page</option>
              <option value="20" selected>20/page</option>
              <option value="50">50/page</option>
            </select>
            <button onclick="batchBanUsers()" id="batchBanUsersBtn" class="btn btn-danger text-sm">Ban selected</button>
            <button onclick="batchUnbanUsers()" id="batchUnbanUsersBtn" class="btn btn-success text-sm">Unban selected</button>
            <button onclick="refreshUsers()" class="btn btn-primary text-sm">Refresh</button>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-sm data-table">
            <thead>
              <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                <th class="text-left py-3 px-3">
                  <input type="checkbox" id="selectAllUsers" onchange="toggleSelectAllUsers(this.checked)">
                </th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('id')">ID ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('username')">Username ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('trust_level')">Trust level ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('token_count')">Token count ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('api_key_count')">API Key ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('is_banned')">Status ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortUsers('created_at')">Registration time ↕</th>
                <th class="text-left py-3 px-3">Actions</th>
              </tr>
            </thead>
            <tbody id="usersTable">
              <tr><td colspan="9" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
            </tbody>
          </table>
        </div>
        <div id="usersPagination" class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border); display: none;">
          <span id="usersInfo" class="text-sm" style="color: var(--text-muted);"></span>
          <div id="usersPages" class="flex gap-1"></div>
        </div>
      </div>
    </div>

    <!-- Tab Content: Donated Tokens -->
    <div id="tab-donated-tokens" class="tab-content hidden">
      <div class="card">
        <div class="flex flex-wrap justify-between items-center gap-4 mb-4 toolbar">
          <h2 class="text-lg font-semibold">🎁 Add Token Pool</h2>
          <div class="flex items-center gap-2">
            <input type="text" id="poolSearch" placeholder="Search username..." oninput="filterPoolTokens()"
              class="px-3 py-2 rounded-lg text-sm w-40" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="poolVisibilityFilter" onchange="filterPoolTokens()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="">All visibility</option>
              <option value="public">Public</option>
              <option value="private">Private</option>
            </select>
            <select id="poolStatusFilter" onchange="filterPoolTokens()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="">All statuses</option>
              <option value="active">Valid</option>
              <option value="invalid">Invalid</option>
              <option value="expired">Expired</option>
            </select>
            <select id="poolPageSize" onchange="filterPoolTokens()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="10">10/page</option>
              <option value="20" selected>20/page</option>
              <option value="50">50/page</option>
            </select>
            <button onclick="batchDeletePoolTokens()" class="btn btn-danger text-sm">Delete selected</button>
            <button onclick="refreshDonatedTokens()" class="btn btn-primary text-sm">Refresh</button>
          </div>
        </div>
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <div style="background: var(--bg-input);" class="p-3 rounded-lg text-center cursor-pointer hover:ring-2 hover:ring-indigo-500/50 transition-all" onclick="applyPoolQuickFilter('all')">
            <div class="text-xl font-bold text-green-400" id="poolTotalTokens">-</div>
            <div class="text-xs" style="color: var(--text-muted);">Total tokens</div>
          </div>
          <div style="background: var(--bg-input);" class="p-3 rounded-lg text-center cursor-pointer hover:ring-2 hover:ring-indigo-500/50 transition-all" onclick="applyPoolQuickFilter('active')">
            <div class="text-xl font-bold text-blue-400" id="poolActiveTokens">-</div>
            <div class="text-xs" style="color: var(--text-muted);">Valid</div>
          </div>
          <div style="background: var(--bg-input);" class="p-3 rounded-lg text-center cursor-pointer hover:ring-2 hover:ring-indigo-500/50 transition-all" onclick="applyPoolQuickFilter('public')">
            <div class="text-xl font-bold text-purple-400" id="poolPublicTokens">-</div>
            <div class="text-xs" style="color: var(--text-muted);">Public</div>
          </div>
          <div style="background: var(--bg-input);" class="p-3 rounded-lg text-center">
            <div class="text-xl font-bold text-yellow-400" id="poolAvgSuccessRate">-</div>
            <div class="text-xs" style="color: var(--text-muted);">Average success rate</div>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-sm data-table">
            <thead>
              <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                <th class="text-left py-3 px-3">
                  <input type="checkbox" id="selectAllPool" onchange="toggleSelectAllPool(this.checked)">
                </th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPoolTokens('id')">ID ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPoolTokens('username')">Owner ↕</th>
                <th class="text-left py-3 px-3">Visibility</th>
                <th class="text-left py-3 px-3">Status</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPoolTokens('success_rate')">Success rate ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPoolTokens('use_count')">Usage count ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPoolTokens('last_used')">Last used ↕</th>
                <th class="text-left py-3 px-3">Actions</th>
              </tr>
            </thead>
            <tbody id="donatedTokensTable">
              <tr><td colspan="9" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
            </tbody>
          </table>
        </div>
        <div id="poolPagination" class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border); display: none;">
          <span id="poolInfo" class="text-sm" style="color: var(--text-muted);"></span>
          <div id="poolPages" class="flex gap-1"></div>
        </div>
      </div>
    </div>

    <!-- Tab Content: IP Stats -->
    <div id="tab-ip-stats" class="tab-content hidden">
      <div class="card">
        <div class="flex flex-wrap justify-between items-center gap-4 mb-4 toolbar">
          <h2 class="text-lg font-semibold">🌐 IP Request Stats</h2>
          <div class="flex items-center gap-2">
            <input type="text" id="ipStatsSearch" placeholder="Search IP..." oninput="filterIpStats()"
              class="px-3 py-2 rounded-lg text-sm w-40" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="ipStatsPageSize" onchange="filterIpStats()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="10">10/page</option>
              <option value="20" selected>20/page</option>
              <option value="50">50/page</option>
            </select>
            <button onclick="batchBanIps()" class="btn btn-danger text-sm">Ban selected</button>
            <button onclick="refreshIpStats()" class="btn btn-primary text-sm">Refresh</button>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-sm data-table">
            <thead>
              <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                <th class="text-left py-3 px-3">
                  <input type="checkbox" id="selectAllIps" onchange="toggleSelectAllIps(this.checked)">
                </th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortIpStats('ip')">IP address ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortIpStats('count')">Request count ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortIpStats('last_seen')">Last seen ↕</th>
                <th class="text-left py-3 px-3">Actions</th>
              </tr>
            </thead>
            <tbody id="ipStatsTable">
              <tr><td colspan="5" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
            </tbody>
          </table>
        </div>
        <div id="ipStatsPagination" class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border); display: none;">
          <span id="ipStatsInfo" class="text-sm" style="color: var(--text-muted);"></span>
          <div id="ipStatsPages" class="flex gap-1"></div>
        </div>
      </div>
    </div>

    <!-- Tab Content: Blacklist -->
    <div id="tab-blacklist" class="tab-content hidden">
      <div class="card">
        <div class="flex flex-wrap justify-between items-center gap-4 mb-4 toolbar">
          <h2 class="text-lg font-semibold">🚫 IP Blacklist</h2>
          <div class="flex items-center gap-2">
            <input type="text" id="blacklistSearch" placeholder="Search IP or reason..." oninput="filterBlacklist()"
              class="px-3 py-2 rounded-lg text-sm w-40" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="blacklistPageSize" onchange="filterBlacklist()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="10">10/page</option>
              <option value="20" selected>20/page</option>
              <option value="50">50/page</option>
            </select>
            <button onclick="refreshBlacklist()" class="btn btn-primary text-sm">Refresh</button>
            <input type="text" id="banIpInput" placeholder="Enter IP address"
              class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <button onclick="banIp()" class="btn btn-danger text-sm">Ban</button>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-sm data-table">
            <thead>
              <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                <th class="text-left py-3 px-3">
                  <input type="checkbox" id="blacklistSelectAll" onchange="toggleSelectAllBlacklist(this.checked)">
                </th>
                <th class="text-left py-3 px-3">IP address</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortBlacklist('banned_at')">Banned at ↕</th>
                <th class="text-left py-3 px-3">Reason</th>
                <th class="text-left py-3 px-3">Actions</th>
              </tr>
            </thead>
            <tbody id="blacklistTable">
              <tr><td colspan="5" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
            </tbody>
          </table>
        </div>
        <div class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border);">
          <div class="flex items-center gap-2">
            <button onclick="batchUnbanBlacklist()" class="btn btn-success text-sm" id="batchUnbanBtn" style="display: none;">Unban selected (<span id="selectedBlacklistCount">0</span>)</button>
          </div>
          <div id="blacklistPagination" class="flex items-center gap-4" style="display: none;">
            <span id="blacklistInfo" class="text-sm" style="color: var(--text-muted);"></span>
            <div id="blacklistPages" class="flex gap-1"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Tab Content: Token Management -->
    <div id="tab-tokens" class="tab-content hidden">
        <div class="card mb-6">
        <div class="flex flex-wrap justify-between items-center gap-4 mb-4 toolbar">
          <h2 class="text-lg font-semibold">🔑 Cached User Tokens</h2>
          <div class="flex items-center gap-2">
            <input type="text" id="tokensSearch" placeholder="Search token..." oninput="filterCachedTokens()"
              class="px-3 py-2 rounded-lg text-sm w-40" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="tokensPageSize" onchange="filterCachedTokens()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="10">10/page</option>
              <option value="20" selected>20/page</option>
              <option value="50">50/page</option>
            </select>
            <button onclick="refreshTokenList()" class="btn btn-primary text-sm">Refresh</button>
            <button onclick="batchRemoveTokens()" class="btn btn-danger text-sm">Remove selected</button>
          </div>
        </div>
        <p class="text-sm mb-4" style="color: var(--text-muted);">
          In multi-tenant mode, each user's REFRESH_TOKEN is cached to improve performance. Up to 100 users are cached.
        </p>
        <div class="overflow-x-auto">
          <table class="w-full text-sm data-table">
            <thead>
              <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                <th class="text-left py-3 px-3">
                  <input type="checkbox" id="selectAllTokens" onchange="toggleAllTokens(this.checked)" class="rounded">
                </th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortCachedTokens('index')"># ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortCachedTokens('masked_token')">Token (masked) ↕</th>
                <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortCachedTokens('has_access_token')">Status ↕</th>
                <th class="text-left py-3 px-3">Actions</th>
              </tr>
            </thead>
            <tbody id="tokenListTable">
              <tr><td colspan="5" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
            </tbody>
          </table>
        </div>
        <div id="tokensPagination" class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border); display: none;">
          <span id="tokensInfo" class="text-sm" style="color: var(--text-muted);"></span>
          <div id="tokensPages" class="flex gap-1"></div>
        </div>
      </div>

        <div class="card">
        <h2 class="text-lg font-semibold mb-4">📊 Token Usage Stats</h2>
        <div class="grid md:grid-cols-2 gap-4">
          <div style="background: var(--bg-input);" class="p-4 rounded-lg">
            <div class="text-sm" style="color: var(--text-muted);">Global Token Status</div>
            <div class="text-xl font-bold mt-1" id="globalTokenStatus">-</div>
          </div>
          <div style="background: var(--bg-input);" class="p-4 rounded-lg">
            <div class="text-sm" style="color: var(--text-muted);">Cached users</div>
            <div class="text-xl font-bold mt-1" id="cachedUsersCount">-</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Tab Content: Announcement -->
    <div id="tab-announcement" class="tab-content hidden">
        <div class="card">
        <div class="flex flex-wrap items-center justify-between gap-4 mb-4 toolbar">
          <h2 class="text-lg font-semibold">📣 Site Announcement</h2>
          <label class="switch">
            <input type="checkbox" id="announcementToggle">
            <span class="slider"></span>
          </label>
        </div>
        <textarea id="announcementContent" class="w-full h-36 p-3 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);" placeholder="Enter announcement content..."></textarea>
        <div class="flex flex-wrap items-center justify-between gap-3 mt-3">
            <div class="flex flex-wrap items-center gap-4 text-xs" style="color: var(--text-muted);">
            <span>Last updated: <span id="announcementUpdatedAt">-</span></span>
            <label class="flex items-center gap-2">
              <input type="checkbox" id="announcementGuestToggle">
              <span>Visible to guests</span>
            </label>
          </div>
          <div class="flex items-center gap-2">
            <button onclick="refreshAnnouncement()" class="btn" style="background: var(--bg-input); border: 1px solid var(--border);">Refresh</button>
            <button onclick="saveAnnouncement()" class="btn btn-primary">Save</button>
          </div>
        </div>
        <p class="text-xs mt-3" style="color: var(--text-muted);">When announcements are enabled, users can mark them as read or hide them; updates will notify all users again.</p>
      </div>
    </div>

    <!-- Tab Content: System -->
    <div id="tab-system" class="tab-content hidden">
      <div class="grid md:grid-cols-2 gap-6">
        <div class="card">
          <h2 class="text-lg font-semibold mb-4">⚙️ Site Controls</h2>
          <div class="flex items-center justify-between p-4 rounded-lg" style="background: var(--bg-input);">
            <div>
              <div class="font-medium">Site toggle</div>
              <div class="text-sm" style="color: var(--text-muted);">When disabled, all API requests return 503.</div>
            </div>
            <label class="switch">
              <input type="checkbox" id="siteToggle" onchange="toggleSite(this.checked)">
              <span class="slider"></span>
            </label>
          </div>
          <div class="flex items-center justify-between p-4 rounded-lg mt-4" style="background: var(--bg-input);">
            <div>
              <div class="font-medium">Self-use mode</div>
              <div class="text-sm" style="color: var(--text-muted);">Disable public token pool and close new user registration.</div>
            </div>
            <label class="switch">
              <input type="checkbox" id="selfUseToggle" onchange="toggleSelfUse(this.checked)">
              <span class="slider"></span>
            </label>
          </div>
        </div>

        <div class="card">
          <h2 class="text-lg font-semibold mb-4">🔐 Proxy API Key</h2>
          <div class="space-y-3">
            <input id="proxyApiKeyInput" type="password" class="w-full rounded px-3 py-2"
              style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);"
              placeholder="Not loaded">
            <div class="flex flex-wrap items-center gap-2">
              <button onclick="refreshProxyApiKey()" class="btn" style="background: var(--bg-input); border: 1px solid var(--border);">Refresh</button>
              <button onclick="toggleProxyApiKey()" id="proxyApiKeyToggle" class="btn" style="background: var(--bg-input); border: 1px solid var(--border);">Show</button>
              <button onclick="copyProxyApiKey()" class="btn" style="background: var(--bg-input); border: 1px solid var(--border);">Copy</button>
              <button onclick="saveProxyApiKey()" class="btn btn-primary">Save</button>
            </div>
            <p class="text-xs" style="color: var(--text-muted);">Takes effect immediately after saving; the old key becomes invalid.</p>
          </div>
        </div>

        <div class="card">
          <h2 class="text-lg font-semibold mb-4">💾 Data Import/Export</h2>
          <div class="space-y-4">
            <div class="space-y-2">
              <div class="text-sm font-medium">Export selection (single or multiple)</div>
              <select id="dbExportSelect" multiple size="2" class="w-full rounded px-3 py-2 text-sm"
                style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
                <option value="users">User database (loading)</option>
                <option value="metrics">Metrics database (loading)</option>
              </select>
              <div class="flex flex-wrap items-center gap-2">
                <button onclick="selectAllDbOptions('dbExportSelect', true)" class="btn"
                  style="background: var(--bg-input); border: 1px solid var(--border);">Select all</button>
                <button onclick="selectAllDbOptions('dbExportSelect', false)" class="btn"
                  style="background: var(--bg-input); border: 1px solid var(--border);">Clear</button>
                <button onclick="exportDatabase()" class="btn btn-primary">Export selected (zip)</button>
              </div>
            </div>
            <div class="space-y-2">
              <div class="text-sm font-medium">Import (parse before confirming)</div>
              <input id="dbImportFile" type="file" accept=".zip,.db" class="w-full rounded px-3 py-2 text-sm"
                style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <div class="flex flex-wrap items-center gap-2">
                <button onclick="previewDatabaseImport()" class="btn"
                  style="background: var(--bg-input); border: 1px solid var(--border);">Parse file</button>
                <button id="dbImportConfirmBtn" onclick="confirmDatabaseImport()" class="btn btn-primary" disabled>Confirm import</button>
              </div>
              <select id="dbImportSelect" multiple size="2" class="w-full rounded px-3 py-2 text-sm"
                style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
                <option disabled>Please parse export file first</option>
              </select>
              <p id="dbImportStatus" class="text-xs" style="color: var(--text-muted);">Database structure will be validated before import.</p>
            </div>
            <p class="text-xs" style="color: var(--text-muted);">Import will overwrite existing data; it's recommended to export a backup first. Restart the service after completion to load the latest data.</p>
          </div>
        </div>

        <div class="card">
          <h2 class="text-lg font-semibold mb-4">🔧 System Operations</h2>
          <div class="space-y-3">
            <button onclick="refreshToken()" class="w-full btn btn-primary flex items-center justify-center gap-2">
              <span>🔄</span> Refresh Kiro Token
            </button>
            <button onclick="clearCache()" class="w-full btn flex items-center justify-center gap-2"
              style="background: var(--bg-input); border: 1px solid var(--border);">
              <span>🗑️</span> Clear model cache
            </button>
          </div>
        </div>
      </div>

        <div class="card mt-6">
          <h2 class="text-lg font-semibold mb-4">📋 System Information</h2>
        <div class="grid md:grid-cols-2 gap-4 text-sm">
          <div class="flex justify-between p-3 rounded" style="background: var(--bg-input);">
            <span style="color: var(--text-muted);">Version</span>
            <span class="font-mono">{APP_VERSION}</span>
          </div>
          <div class="flex justify-between p-3 rounded" style="background: var(--bg-input);">
            <span style="color: var(--text-muted);">Cache size</span>
            <span class="font-mono" id="cacheSize">-</span>
          </div>
        </div>
      </div>
    </div>
  </main>

  <script>
    let currentTab = 'overview';
    const allTabs = ['overview','users','donated-tokens','ip-stats','blacklist','tokens','announcement','system'];

    function escapeHtml(value) {{
      return String(value || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }}

    function buildQuery(params) {{
      const qs = new URLSearchParams();
      Object.entries(params).forEach(([key, value]) => {{
        if (value === undefined || value === null || value === '') return;
        qs.append(key, String(value));
      }});
      const str = qs.toString();
      return str ? `?${{str}}` : '';
    }}

    async function fetchJson(url, options = {{}}) {{
      const r = await fetch(url, options);
      const text = await r.text();
      let data = {{}};
      try {{ data = text ? JSON.parse(text) : {{}}; }} catch (e) {{ data = {{}}; }}
      if (!r.ok) throw data;
      return data;
    }}

    let currentAnnouncementId = null;

    async function refreshAnnouncement() {{
      try {{
        const d = await fetchJson('/admin/api/announcement');
        const ann = d.announcement || null;
        currentAnnouncementId = ann ? ann.id : null;
        document.getElementById('announcementContent').value = ann?.content || '';
        const guestToggle = document.getElementById('announcementGuestToggle');
        if (guestToggle) guestToggle.checked = !!ann?.allow_guest;
        document.getElementById('announcementToggle').checked = !!d.is_active;
        const updated = ann?.updated_at ? new Date(ann.updated_at).toLocaleString() : '-';
        document.getElementById('announcementUpdatedAt').textContent = updated;
      }} catch (e) {{ console.error(e); }}
    }}

    async function saveAnnouncement() {{
      const content = document.getElementById('announcementContent').value.trim();
      const isActive = document.getElementById('announcementToggle').checked;
      const allowGuest = document.getElementById('announcementGuestToggle')?.checked;
      if (isActive && !content) {{
        alert('Please enter announcement content');
        return;
      }}
      const fd = new FormData();
      fd.append('content', content);
      fd.append('is_active', isActive ? 'true' : 'false');
      fd.append('allow_guest', allowGuest ? 'true' : 'false');
      try {{
        await fetchJson('/admin/api/announcement', {{ method: 'POST', body: fd }});
        alert('Saved successfully');
        refreshAnnouncement();
      }} catch (e) {{
        alert(e.error || 'Save failed');
      }}
    }}

    async function refreshProxyApiKey() {{
      try {{
        const d = await fetchJson('/admin/api/proxy-key');
        const input = document.getElementById('proxyApiKeyInput');
        if (input) input.value = d.proxy_api_key || '';
      }} catch (e) {{ console.error(e); }}
    }}

    function toggleProxyApiKey() {{
      const input = document.getElementById('proxyApiKeyInput');
      const btn = document.getElementById('proxyApiKeyToggle');
      if (!input || !btn) return;
      const isHidden = input.type === 'password';
      input.type = isHidden ? 'text' : 'password';
      btn.textContent = isHidden ? 'Hide' : 'Show';
    }}

    async function copyProxyApiKey() {{
      const input = document.getElementById('proxyApiKeyInput');
      if (!input || !input.value) return;
      try {{
        await navigator.clipboard.writeText(input.value);
        alert('Copied');
      }} catch (e) {{
        input.select();
        document.execCommand('copy');
        alert('Copied');
      }}
    }}

    async function saveProxyApiKey() {{
      const input = document.getElementById('proxyApiKeyInput');
      const value = input ? input.value.trim() : '';
      if (!value) {{
        alert('Please enter an API key');
        return;
      }}
      const fd = new FormData();
      fd.append('proxy_api_key', value);
      try {{
        await fetchJson('/admin/api/proxy-key', {{ method: 'POST', body: fd }});
        alert('Saved successfully');
        refreshProxyApiKey();
      }} catch (e) {{
        alert(e.error || 'Save failed');
      }}
    }}

    let dbImportToken = null;

    function formatBytes(bytes) {{
      const value = Number(bytes);
      if (!Number.isFinite(value)) return '-';
      const units = ['B', 'KB', 'MB', 'GB', 'TB'];
      let size = value;
      let idx = 0;
      while (size >= 1024 && idx < units.length - 1) {{
        size /= 1024;
        idx += 1;
      }}
      const digits = idx === 0 ? 0 : (size >= 10 ? 0 : 1);
      return `${{size.toFixed(digits)}} ${{units[idx]}}`;
    }}

    function setDbSelectOptions(selectId, items, autoSelectAll = false) {{
      const select = document.getElementById(selectId);
      if (!select) return;
      select.innerHTML = '';
      items.forEach(item => {{
        const option = document.createElement('option');
        option.value = item.key;
        const sizeText = item.exists === false ? 'Not found' : formatBytes(item.size_bytes);
        option.textContent = `${{item.label}}（${{sizeText}}）`;
        option.disabled = item.exists === false;
        option.selected = autoSelectAll && !option.disabled;
        select.appendChild(option);
      }});
      if (!items.length) {{
        const option = document.createElement('option');
        option.textContent = 'No options available';
        option.disabled = true;
        select.appendChild(option);
      }}
    }}

    function selectAllDbOptions(selectId, enabled) {{
      const select = document.getElementById(selectId);
      if (!select) return;
      Array.from(select.options).forEach(option => {{
        if (!option.disabled) option.selected = !!enabled;
      }});
    }}

    function getSelectedDbOptions(selectId) {{
      const select = document.getElementById(selectId);
      if (!select) return [];
      return Array.from(select.selectedOptions).map(option => option.value).filter(Boolean);
    }}

    function getSelectedDbLabels(selectId) {{
      const select = document.getElementById(selectId);
      if (!select) return [];
      return Array.from(select.selectedOptions).map(option => {{
        const text = option.textContent || '';
        return text.split('（')[0] || text;
      }});
    }}

    function resetDbImportState(message) {{
      dbImportToken = null;
      setDbSelectOptions('dbImportSelect', [], false);
      const status = document.getElementById('dbImportStatus');
      if (status) status.textContent = message || 'Please parse the export file first.';
      const btn = document.getElementById('dbImportConfirmBtn');
      if (btn) btn.disabled = true;
    }}

    async function loadDbInfo() {{
      try {{
        const d = await fetchJson('/admin/api/db/info');
        const items = Array.isArray(d.items) ? d.items : [];
        setDbSelectOptions('dbExportSelect', items, false);
      }} catch (e) {{
        setDbSelectOptions('dbExportSelect', [
          {{ key: 'users', label: 'User database', size_bytes: null, exists: true }},
          {{ key: 'metrics', label: 'Metrics database', size_bytes: null, exists: true }},
        ], false);
      }}
    }}

    function exportDatabase() {{
      const selected = getSelectedDbOptions('dbExportSelect');
      if (!selected.length) {{
        alert('Please select at least one database to export.');
        return;
      }}
      const qs = new URLSearchParams();
      qs.set('db_types', selected.join(','));
      window.location.href = `/admin/api/db/export?${{qs.toString()}}`;
    }}

    async function previewDatabaseImport() {{
      const input = document.getElementById('dbImportFile');
      if (!input || !input.files || !input.files.length) {{
        alert('Please select a file to import.');
        return;
      }}
      const fd = new FormData();
      fd.append('file', input.files[0]);
      try {{
        const d = await fetchJson('/admin/api/db/import/preview', {{ method: 'POST', body: fd }});
        dbImportToken = d.token || null;
        const items = Array.isArray(d.items) ? d.items : [];
        setDbSelectOptions('dbImportSelect', items, true);
        const status = document.getElementById('dbImportStatus');
        if (status) status.textContent = d.message || 'Parsing complete. Please select the databases to import.';
        const btn = document.getElementById('dbImportConfirmBtn');
        if (btn) btn.disabled = !dbImportToken || items.length === 0;
      }} catch (e) {{
        resetDbImportState(e.error || 'Parsing failed.');
        alert(e.error || 'Parsing failed.');
      }}
    }}

    async function confirmDatabaseImport() {{
      const selected = getSelectedDbOptions('dbImportSelect');
      if (!dbImportToken) {{
        alert('Please parse the import file first.');
        return;
      }}
      if (!selected.length) {{
        alert('Please select at least one database to import.');
        return;
      }}
      const labels = getSelectedDbLabels('dbImportSelect').join('、');
      if (!confirm(`Import ${{labels}}? This operation will overwrite existing data.`)) return;
      const fd = new FormData();
      fd.append('token', dbImportToken);
      fd.append('db_types', selected.join(','));
      try {{
        const d = await fetchJson('/admin/api/db/import/confirm', {{ method: 'POST', body: fd }});
        alert(d.message || 'Import completed.');
        const input = document.getElementById('dbImportFile');
        if (input) input.value = '';
        resetDbImportState('Import completed. Re-parse the file again when needed.');
        loadDbInfo();
      }} catch (e) {{
        alert(e.error || 'Import failed.');
      }}
    }}

    function renderTokenStatus(status) {{
      if (status === 'active') return '<span class="text-green-400">Active</span>';
      if (status === 'invalid') return '<span class="text-red-400">Invalid</span>';
      if (status === 'expired') return '<span class="text-red-400">Expired</span>';
      return `<span class="text-red-400">${{status || '-'}}</span>`;
    }}

    function normalizeSuccessRate(rate) {{
      const value = Number(rate);
      if (!Number.isFinite(value)) return null;
      return value <= 1 ? value * 100 : value;
    }}

    function formatSuccessRate(rate, digits = 1) {{
      const percent = normalizeSuccessRate(rate);
      if (percent === null) return '-';
      return percent.toFixed(digits) + '%';
    }}

    function setTokenVisibility(value) {{
      const select = document.getElementById('tokenVisibilityFilter');
      if (!select) return;
      select.value = value;
      updateTokenChips();
      filterTokens();
    }}

    function setTokenStatus(value) {{
      const select = document.getElementById('tokenStatusFilter');
      if (!select) return;
      select.value = value;
      updateTokenChips();
      filterTokens();
    }}

    function updateTokenChips() {{
      const visibility = document.getElementById('tokenVisibilityFilter')?.value ?? '';
      const status = document.getElementById('tokenStatusFilter')?.value ?? '';
      document.querySelectorAll('.filter-chip[data-group="visibility"]').forEach(chip => {{
        chip.classList.toggle('active', chip.dataset.value === visibility);
      }});
      document.querySelectorAll('.filter-chip[data-group="status"]').forEach(chip => {{
        chip.classList.toggle('active', chip.dataset.value === status);
      }});
    }}

    function setKeysActive(value) {{
      document.getElementById('keysActiveFilter').value = value;
      updateKeysChips();
      filterKeys();
    }}

    function updateKeysChips() {{
      const activeValue = document.getElementById('keysActiveFilter').value;
      document.querySelectorAll('.filter-chip[data-group="keys-active"]').forEach(chip => {{
        chip.classList.toggle('active', chip.dataset.value === activeValue);
      }});
    }}

    function showTab(tab) {{
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(c => c.classList.add('hidden'));
      document.querySelector(`.tab:nth-child(${{allTabs.indexOf(tab)+1}})`).classList.add('active');
      document.getElementById('tab-' + tab).classList.remove('hidden');
      currentTab = tab;
      if (tab === 'users') refreshUsers();
      if (tab === 'donated-tokens') refreshDonatedTokens();
      if (tab === 'ip-stats') refreshIpStats();
      if (tab === 'blacklist') refreshBlacklist();
      if (tab === 'tokens') refreshTokenList();
      if (tab === 'announcement') refreshAnnouncement();
      if (tab === 'system') refreshProxyApiKey();
    }}

    async function refreshStats() {{
      try {{
        const d = await fetchJson('/admin/api/stats');
        // Site toggle and icon
        const siteEnabled = d.site_enabled;
        document.getElementById('siteIcon').textContent = siteEnabled ? '🟢' : '🔴';
        document.getElementById('siteToggleQuick').checked = siteEnabled;
        document.getElementById('siteToggle').checked = siteEnabled;
        const selfUseToggle = document.getElementById('selfUseToggle');
        if (selfUseToggle) selfUseToggle.checked = !!d.self_use_enabled;
        // Token status
        document.getElementById('tokenStatus').innerHTML = d.token_valid ? '<span class="text-green-400">Valid</span>' : '<span class="text-yellow-400">Unknown</span>';
        document.getElementById('totalRequests').textContent = d.total_requests || 0;
        document.getElementById('cachedTokens').textContent = d.cached_tokens || 0;
        document.getElementById('successRate').textContent = d.total_requests > 0 ? ((d.success_requests / d.total_requests) * 100).toFixed(1) + '%' : '0%';
        document.getElementById('avgLatency').textContent = (d.avg_latency || 0).toFixed(0) + 'ms';
        document.getElementById('activeConns').textContent = d.active_connections || 0;
        document.getElementById('cacheSize').textContent = d.cache_size || 0;
        // Token tab stats
        document.getElementById('globalTokenStatus').innerHTML = d.token_valid ? '<span class="text-green-400">Valid</span>' : '<span class="text-yellow-400">Not configured / unknown</span>';
        document.getElementById('cachedUsersCount').textContent = (d.cached_tokens || 0) + ' / 100';
      }} catch (e) {{ console.error(e); }}
    }}

    // IP stats data and state
    let allIpStats = [];
    let ipStatsCurrentPage = 1;
    let ipStatsSortField = 'count';
    let ipStatsSortAsc = false;
    let selectedIps = new Set();

    async function refreshIpStats() {{
      try {{
        const pageSize = parseInt(document.getElementById('ipStatsPageSize').value);
        const search = document.getElementById('ipStatsSearch').value.trim();
        const d = await fetchJson('/admin/api/ip-stats' + buildQuery({{
          page: ipStatsCurrentPage,
          page_size: pageSize,
          search,
          sort_field: ipStatsSortField,
          sort_order: ipStatsSortAsc ? 'asc' : 'desc'
        }}));
        allIpStats = d.items || [];
        const total = d.pagination?.total ?? allIpStats.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && ipStatsCurrentPage > totalPages) {{
          ipStatsCurrentPage = totalPages;
          return refreshIpStats();
        }}
        selectedIps.clear();
        document.getElementById('selectAllIps').checked = false;
        renderIpStatsTable(allIpStats);
        renderIpStatsPagination(total, pageSize, totalPages);
      }} catch (e) {{ console.error(e); }}
    }}

    function filterIpStats() {{
      ipStatsCurrentPage = 1;
      refreshIpStats();
    }}

    function sortIpStats(field) {{
      if (ipStatsSortField === field) {{
        ipStatsSortAsc = !ipStatsSortAsc;
      }} else {{
        ipStatsSortField = field;
        ipStatsSortAsc = false;
      }}
      ipStatsCurrentPage = 1;
      refreshIpStats();
    }}

    function goIpStatsPage(page) {{
      ipStatsCurrentPage = page;
      refreshIpStats();
    }}

    function toggleSelectAllIps(checked) {{
      const checkboxes = document.querySelectorAll('#ipStatsTable input[type="checkbox"]');
      checkboxes.forEach(cb => {{
        cb.checked = checked;
        if (checked) selectedIps.add(cb.value);
        else selectedIps.delete(cb.value);
      }});
    }}

    function toggleIpSelection(ip, checked) {{
      if (checked) selectedIps.add(ip);
      else selectedIps.delete(ip);
    }}

    async function batchBanIps() {{
      if (selectedIps.size === 0) {{ alert('Please select IPs to block first.'); return; }}
      if (!confirm(`Block the selected ${{selectedIps.size}} IPs?`)) return;
      for (const ip of selectedIps) {{
        const fd = new FormData();
        fd.append('ip', ip);
        await fetch('/admin/api/ban-ip', {{ method: 'POST', body: fd }});
      }}
      selectedIps.clear();
      refreshIpStats();
      refreshBlacklist();
    }}

    function renderIpStatsTable(ips) {{
      const tb = document.getElementById('ipStatsTable');
      if (!ips.length) {{
        tb.innerHTML = '<tr><td colspan="5" class="py-6 text-center" style="color: var(--text-muted);">No data</td></tr>';
        return;
      }}
      tb.innerHTML = ips.map(ip => {{
        const lastSeen = ip.last_seen ?? ip.lastSeen;
        return `
        <tr class="table-row">
          <td class="py-3 px-3">
            <input type="checkbox" value="${{ip.ip}}" ${{selectedIps.has(ip.ip) ? 'checked' : ''}} onchange="toggleIpSelection('${{ip.ip}}', this.checked)">
          </td>
          <td class="py-3 px-3 font-mono">${{ip.ip}}</td>
          <td class="py-3 px-3">${{ip.count}}</td>
          <td class="py-3 px-3">${{lastSeen ? new Date(lastSeen).toLocaleString() : '-'}}</td>
          <td class="py-3 px-3">
            <button onclick="banIpDirect('${{ip.ip}}')" class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-400 hover:bg-red-500/30">Block</button>
          </td>
        </tr>
      `;
      }}).join('');
    }}

    function renderIpStatsPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('ipStatsPagination');
      const info = document.getElementById('ipStatsInfo');
      const pages = document.getElementById('ipStatsPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (ipStatsCurrentPage - 1) * pageSize + 1;
      const end = Math.min(ipStatsCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} items`;

      let html = '';
      if (ipStatsCurrentPage > 1) html += `<button onclick="goIpStatsPage(${{ipStatsCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= ipStatsCurrentPage - 1 && i <= ipStatsCurrentPage + 1)) {{
          html += `<button onclick="goIpStatsPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === ipStatsCurrentPage ? 'text-white' : ''}}" style="background: ${{i === ipStatsCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === 2 || i === totalPages - 1) {{
          html += `<span class="px-2">...</span>`;
        }}
      }}

      if (ipStatsCurrentPage < totalPages) html += `<button onclick="goIpStatsPage(${{ipStatsCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    // Blacklist data and state
    let allBlacklist = [];
    let blacklistCurrentPage = 1;
    let blacklistSortField = 'banned_at';
    let blacklistSortAsc = false;
    let selectedBlacklistIps = new Set();

    async function refreshBlacklist() {{
      try {{
        const pageSize = parseInt(document.getElementById('blacklistPageSize').value);
        const search = document.getElementById('blacklistSearch').value.trim();
        const d = await fetchJson('/admin/api/blacklist' + buildQuery({{
          page: blacklistCurrentPage,
          page_size: pageSize,
          search,
          sort_field: blacklistSortField,
          sort_order: blacklistSortAsc ? 'asc' : 'desc'
        }}));
        allBlacklist = d.items || [];
        const total = d.pagination?.total ?? allBlacklist.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && blacklistCurrentPage > totalPages) {{
          blacklistCurrentPage = totalPages;
          return refreshBlacklist();
        }}
        selectedBlacklistIps.clear();
        renderBlacklistTable(allBlacklist);
        renderBlacklistPagination(total, pageSize, totalPages);
        updateBatchUnbanButton();
      }} catch (e) {{ console.error(e); }}
    }}

    function filterBlacklist() {{
      blacklistCurrentPage = 1;
      refreshBlacklist();
    }}

    function sortBlacklist(field) {{
      if (blacklistSortField === field) {{
        blacklistSortAsc = !blacklistSortAsc;
      }} else {{
        blacklistSortField = field;
        blacklistSortAsc = true;
      }}
      blacklistCurrentPage = 1;
      refreshBlacklist();
    }}

    function goBlacklistPage(page) {{
      blacklistCurrentPage = page;
      refreshBlacklist();
    }}

    function renderBlacklistTable(blacklist) {{
      const tb = document.getElementById('blacklistTable');
      if (!blacklist.length) {{
        tb.innerHTML = '<tr><td colspan="5" class="py-6 text-center" style="color: var(--text-muted);">Blacklist is empty</td></tr>';
        document.getElementById('blacklistSelectAll').checked = false;
        return;
      }}
      tb.innerHTML = blacklist.map(ip => {{
        const bannedAt = ip.banned_at ?? ip.bannedAt;
        const reason = escapeHtml(ip.reason || '-');
        return `
        <tr class="table-row">
          <td class="py-3 px-3">
            <input type="checkbox" class="blacklist-checkbox" value="${{ip.ip}}" onchange="toggleBlacklistSelection('${{ip.ip}}', this.checked)">
          </td>
          <td class="py-3 px-3 font-mono">${{ip.ip}}</td>
          <td class="py-3 px-3">${{bannedAt ? new Date(bannedAt).toLocaleString() : '-'}}</td>
          <td class="py-3 px-3">${{reason}}</td>
          <td class="py-3 px-3">
            <button onclick="unbanIp('${{ip.ip}}')" class="text-xs px-2 py-1 rounded bg-green-500/20 text-green-400 hover:bg-green-500/30">Unban</button>
          </td>
        </tr>
      `;
      }}).join('');

      // Update checkbox states
      document.querySelectorAll('.blacklist-checkbox').forEach(cb => {{
        cb.checked = selectedBlacklistIps.has(cb.value);
      }});
      const allChecked = blacklist.length > 0 && blacklist.every(ip => selectedBlacklistIps.has(ip.ip));
      document.getElementById('blacklistSelectAll').checked = allChecked;
    }}

    function renderBlacklistPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('blacklistPagination');
      const info = document.getElementById('blacklistInfo');
      const pages = document.getElementById('blacklistPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (blacklistCurrentPage - 1) * pageSize + 1;
      const end = Math.min(blacklistCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} items`;

      let html = '';
      if (blacklistCurrentPage > 1) html += `<button onclick="goBlacklistPage(${{blacklistCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= blacklistCurrentPage - 1 && i <= blacklistCurrentPage + 1)) {{
          html += `<button onclick="goBlacklistPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === blacklistCurrentPage ? 'text-white' : ''}}" style="background: ${{i === blacklistCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === blacklistCurrentPage - 2 || i === blacklistCurrentPage + 2) {{
          html += '<span class="px-2">...</span>';
        }}
      }}

      if (blacklistCurrentPage < totalPages) html += `<button onclick="goBlacklistPage(${{blacklistCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    function toggleBlacklistSelection(ip, checked) {{
      if (checked) {{
        selectedBlacklistIps.add(ip);
      }} else {{
        selectedBlacklistIps.delete(ip);
      }}
      updateBatchUnbanButton();

      // Update select all checkbox
      const allCheckboxes = document.querySelectorAll('.blacklist-checkbox');
      const allChecked = allCheckboxes.length > 0 && Array.from(allCheckboxes).every(cb => cb.checked);
      document.getElementById('blacklistSelectAll').checked = allChecked;
    }}

    function toggleSelectAllBlacklist(checked) {{
      document.querySelectorAll('.blacklist-checkbox').forEach(cb => {{
        cb.checked = checked;
        if (checked) {{
          selectedBlacklistIps.add(cb.value);
        }} else {{
          selectedBlacklistIps.delete(cb.value);
        }}
      }});
      updateBatchUnbanButton();
    }}

    function updateBatchUnbanButton() {{
      const btn = document.getElementById('batchUnbanBtn');
      const count = document.getElementById('selectedBlacklistCount');
      if (selectedBlacklistIps.size > 0) {{
        btn.style.display = 'inline-block';
        count.textContent = selectedBlacklistIps.size;
      }} else {{
        btn.style.display = 'none';
      }}
    }}

    async function batchUnbanBlacklist() {{
      if (selectedBlacklistIps.size === 0) return;
      if (!confirm(`Unban the selected ${{selectedBlacklistIps.size}} IPs?`)) return;

      const ips = Array.from(selectedBlacklistIps);
      for (const ip of ips) {{
        const fd = new FormData();
        fd.append('ip', ip);
        await fetch('/admin/api/unban-ip', {{ method: 'POST', body: fd }});
      }}

      selectedBlacklistIps.clear();
      refreshBlacklist();
      refreshStats();
    }}


    async function banIpDirect(ip) {{
      if (!confirm('Block IP ' + ip + '?')) return;
      const fd = new FormData();
      fd.append('ip', ip);
      fd.append('reason', 'Admin manual block');
      await fetch('/admin/api/ban-ip', {{ method: 'POST', body: fd }});
      refreshIpStats();
      refreshBlacklist();
      refreshStats();
    }}

    async function banIp() {{
      const ip = document.getElementById('banIpInput').value.trim();
      if (!ip) return alert('Please enter an IP address.');
      const fd = new FormData();
      fd.append('ip', ip);
      fd.append('reason', 'Admin manual block');
      await fetch('/admin/api/ban-ip', {{ method: 'POST', body: fd }});
      document.getElementById('banIpInput').value = '';
      refreshBlacklist();
      refreshStats();
    }}

    async function unbanIp(ip) {{
      if (!confirm('Unban IP ' + ip + '?')) return;
      const fd = new FormData();
      fd.append('ip', ip);
      await fetch('/admin/api/unban-ip', {{ method: 'POST', body: fd }});
      refreshBlacklist();
      refreshStats();
    }}

    async function toggleSite(enabled) {{
      const fd = new FormData();
      fd.append('enabled', enabled);
      await fetch('/admin/api/toggle-site', {{ method: 'POST', body: fd }});
      refreshStats();
    }}

    async function toggleSelfUse(enabled) {{
      const fd = new FormData();
      fd.append('enabled', enabled);
      await fetch('/admin/api/toggle-self-use', {{ method: 'POST', body: fd }});
      refreshStats();
    }}

    async function refreshToken() {{
      const r = await fetch('/admin/api/refresh-token', {{ method: 'POST' }});
      const d = await r.json();
      alert(d.message || (d.success ? 'Refresh succeeded.' : 'Refresh failed.'));
      refreshStats();
    }}

    async function clearCache() {{
      const r = await fetch('/admin/api/clear-cache', {{ method: 'POST' }});
      const d = await r.json();
      alert(d.message || (d.success ? 'Cleared successfully.' : 'Clear failed.'));
    }}

    // Cached token list data and state
    let allCachedTokens = [];
    let tokensCurrentPage = 1;
    let tokensSortField = 'index';
    let tokensSortAsc = false;
    let selectedTokens = new Set();

    async function refreshTokenList() {{
      try {{
        const pageSize = parseInt(document.getElementById('tokensPageSize').value);
        const search = document.getElementById('tokensSearch').value.trim();
        const d = await fetchJson('/admin/api/tokens' + buildQuery({{
          page: tokensCurrentPage,
          page_size: pageSize,
          search
        }}));
        allCachedTokens = (d.tokens || []).map((t, i) => ({{ ...t, index: (tokensCurrentPage - 1) * pageSize + i + 1 }}));
        const total = d.pagination?.total ?? d.count ?? allCachedTokens.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && tokensCurrentPage > totalPages) {{
          tokensCurrentPage = totalPages;
          return refreshTokenList();
        }}
        selectedTokens.clear();
        renderCachedTokens();
        renderTokensPagination(total, pageSize, totalPages);
      }} catch (e) {{ console.error(e); }}
    }}

    function filterCachedTokens() {{
      tokensCurrentPage = 1;
      refreshTokenList();
    }}

    function renderCachedTokens() {{
      const tokens = [...allCachedTokens];
      tokens.sort((a, b) => {{
        let va = a[tokensSortField], vb = b[tokensSortField];
        if (tokensSortField === 'has_access_token') {{
          va = va ? 1 : 0;
          vb = vb ? 1 : 0;
        }}
        if (va < vb) return tokensSortAsc ? -1 : 1;
        if (va > vb) return tokensSortAsc ? 1 : -1;
        return 0;
      }});
      renderTokensTable(tokens);
    }}

    function sortCachedTokens(field) {{
      if (tokensSortField === field) {{
        tokensSortAsc = !tokensSortAsc;
      }} else {{
        tokensSortField = field;
        tokensSortAsc = true;
      }}
      renderCachedTokens();
    }}

    function goTokensPage(page) {{
      tokensCurrentPage = page;
      refreshTokenList();
    }}

    function toggleAllTokens(checked) {{
      if (checked) {{
        allCachedTokens.forEach(t => selectedTokens.add(t.token_id));
      }} else {{
        selectedTokens.clear();
      }}
      renderCachedTokens();
    }}

    function toggleTokenSelection(tokenId, checked) {{
      if (checked) {{
        selectedTokens.add(tokenId);
      }} else {{
        selectedTokens.delete(tokenId);
      }}
      updateSelectAllCheckbox();
    }}

    function updateSelectAllCheckbox() {{
      const selectAll = document.getElementById('selectAllTokens');
      if (selectAll) {{
        selectAll.checked = allCachedTokens.length > 0 && selectedTokens.size === allCachedTokens.length;
        selectAll.indeterminate = selectedTokens.size > 0 && selectedTokens.size < allCachedTokens.length;
      }}
    }}

    function renderTokensTable(tokens) {{
      const tb = document.getElementById('tokenListTable');
      if (!tokens.length) {{
        tb.innerHTML = '<tr><td colspan="5" class="py-6 text-center" style="color: var(--text-muted);">No data</td></tr>';
        return;
      }}
      tb.innerHTML = tokens.map(t => `
        <tr class="table-row">
          <td class="py-3 px-3">
            <input type="checkbox" class="rounded"
              ${{selectedTokens.has(t.token_id) ? 'checked' : ''}}
              onchange="toggleTokenSelection('${{t.token_id}}', this.checked)">
          </td>
          <td class="py-3 px-3">${{t.index}}</td>
          <td class="py-3 px-3 font-mono">${{t.masked_token}}</td>
          <td class="py-3 px-3">${{t.has_access_token ? '<span class="text-green-400">Authenticated</span>' : '<span class="text-yellow-400">Pending authentication</span>'}}</td>
          <td class="py-3 px-3">
            <button onclick="removeToken('${{t.token_id}}')" class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-400 hover:bg-red-500/30">Remove</button>
          </td>
        </tr>
      `).join('');
      updateSelectAllCheckbox();
    }}

    function renderTokensPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('tokensPagination');
      const info = document.getElementById('tokensInfo');
      const pages = document.getElementById('tokensPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (tokensCurrentPage - 1) * pageSize + 1;
      const end = Math.min(tokensCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} items`;

      let html = '';
      if (tokensCurrentPage > 1) html += `<button onclick="goTokensPage(${{tokensCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= tokensCurrentPage - 1 && i <= tokensCurrentPage + 1)) {{
          html += `<button onclick="goTokensPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === tokensCurrentPage ? 'text-white' : ''}}" style="background: ${{i === tokensCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === tokensCurrentPage - 2 || i === tokensCurrentPage + 2) {{
          html += '<span class="px-2">...</span>';
        }}
      }}

      if (tokensCurrentPage < totalPages) html += `<button onclick="goTokensPage(${{tokensCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    async function removeToken(tokenId) {{
      if (!confirm('Remove this token? The user will need to re-authenticate.')) return;
      const fd = new FormData();
      fd.append('token_id', tokenId);
      await fetch('/admin/api/remove-token', {{ method: 'POST', body: fd }});
      refreshTokenList();
      refreshStats();
    }}

    async function batchRemoveTokens() {{
      if (selectedTokens.size === 0) {{
        alert('Please select tokens to remove first.');
        return;
      }}
      if (!confirm(`Remove the selected ${{selectedTokens.size}} tokens? Affected users will need to re-authenticate.`)) return;

      const promises = Array.from(selectedTokens).map(async tokenId => {{
        const fd = new FormData();
        fd.append('token_id', tokenId);
        return fetch('/admin/api/remove-token', {{ method: 'POST', body: fd }});
      }});

      await Promise.all(promises);
      selectedTokens.clear();
      refreshTokenList();
      refreshStats();
      alert('Batch removal completed.');
    }}

    // User list data and state
    let allUsers = [];
    let usersCurrentPage = 1;
    let usersSortField = 'id';
    let usersSortAsc = false;
    let selectedUsers = new Set();

    async function refreshUsers() {{
      try {{
        const pageSize = parseInt(document.getElementById('usersPageSize').value);
        const search = document.getElementById('usersSearch').value.trim();
        const statusValue = document.getElementById('usersStatusFilter')?.value ?? '';
        const trustLevelRaw = document.getElementById('usersTrustLevel')?.value ?? '';
        const trustLevel = trustLevelRaw === '' ? undefined : parseInt(trustLevelRaw, 10);
        const d = await fetchJson('/admin/api/users' + buildQuery({{
          page: usersCurrentPage,
          page_size: pageSize,
          search,
          is_banned: statusValue === '' ? undefined : statusValue,
          trust_level: Number.isFinite(trustLevel) ? trustLevel : undefined,
          sort_field: usersSortField,
          sort_order: usersSortAsc ? 'asc' : 'desc'
        }}));
        allUsers = d.users || [];
        const total = d.pagination?.total ?? allUsers.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && usersCurrentPage > totalPages) {{
          usersCurrentPage = totalPages;
          return refreshUsers();
        }}
        selectedUsers.clear();
        document.getElementById('selectAllUsers').checked = false;
        renderUsersTable(allUsers);
        renderUsersPagination(total, pageSize, totalPages);
        updateBatchUserButtons();
      }} catch (e) {{ console.error(e); }}
    }}

    function filterUsers() {{
      usersCurrentPage = 1;
      refreshUsers();
    }}

    function sortUsers(field) {{
      if (usersSortField === field) {{
        usersSortAsc = !usersSortAsc;
      }} else {{
        usersSortField = field;
        usersSortAsc = true;
      }}
      usersCurrentPage = 1;
      refreshUsers();
    }}

    function goUsersPage(page) {{
      usersCurrentPage = page;
      refreshUsers();
    }}

    function renderUsersTable(users) {{
      const tb = document.getElementById('usersTable');
      if (!users.length) {{
        tb.innerHTML = '<tr><td colspan="9" class="py-6 text-center" style="color: var(--text-muted);">No data</td></tr>';
        document.getElementById('selectAllUsers').checked = false;
        return;
      }}
      tb.innerHTML = users.map(u => {{
        const username = escapeHtml(u.username || '-');
        return `
        <tr class="table-row">
          <td class="py-3 px-3">
            <input type="checkbox" value="${{u.id}}" ${{selectedUsers.has(u.id) ? 'checked' : ''}} onchange="toggleUserSelection(${{u.id}}, this.checked)">
          </td>
          <td class="py-3 px-3">${{u.id}}</td>
          <td class="py-3 px-3 font-medium">${{username}}</td>
          <td class="py-3 px-3">Lv.${{u.trust_level}}</td>
          <td class="py-3 px-3">${{u.token_count}}</td>
          <td class="py-3 px-3">${{u.api_key_count}}</td>
          <td class="py-3 px-3">${{u.is_banned ? '<span class="text-red-400">Banned</span>' : '<span class="text-green-400">Active</span>'}}</td>
          <td class="py-3 px-3">${{u.created_at ? new Date(u.created_at).toLocaleString() : '-'}}</td>
          <td class="py-3 px-3">
            ${{u.is_banned
              ? `<button onclick="unbanUser(${{u.id}})" class="text-xs px-2 py-1 rounded bg-green-500/20 text-green-400 hover:bg-green-500/30">Unban</button>`
              : `<button onclick="banUser(${{u.id}})" class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-400 hover:bg-red-500/30">Ban</button>`
            }}
          </td>
        </tr>
      `;
      }}).join('');
      const allChecked = users.length > 0 && users.every(u => selectedUsers.has(u.id));
      document.getElementById('selectAllUsers').checked = allChecked;
    }}

    function renderUsersPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('usersPagination');
      const info = document.getElementById('usersInfo');
      const pages = document.getElementById('usersPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (usersCurrentPage - 1) * pageSize + 1;
      const end = Math.min(usersCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} users`;

      let html = '';
      if (usersCurrentPage > 1) html += `<button onclick="goUsersPage(${{usersCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= usersCurrentPage - 1 && i <= usersCurrentPage + 1)) {{
          html += `<button onclick="goUsersPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === usersCurrentPage ? 'text-white' : ''}}" style="background: ${{i === usersCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === usersCurrentPage - 2 || i === usersCurrentPage + 2) {{
          html += '<span class="px-2">...</span>';
        }}
      }}

      if (usersCurrentPage < totalPages) html += `<button onclick="goUsersPage(${{usersCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    async function banUser(userId) {{
      if (!confirm('Ban this user?')) return;
      const fd = new FormData();
      fd.append('user_id', userId);
      await fetch('/admin/api/users/ban', {{ method: 'POST', body: fd }});
      refreshUsers();
    }}

    async function unbanUser(userId) {{
      if (!confirm('Unban this user?')) return;
      const fd = new FormData();
      fd.append('user_id', userId);
      await fetch('/admin/api/users/unban', {{ method: 'POST', body: fd }});
      refreshUsers();
    }}

    function toggleSelectAllUsers(checked) {{
      const checkboxes = document.querySelectorAll('#usersTable input[type="checkbox"]');
      checkboxes.forEach(cb => {{
        cb.checked = checked;
        if (checked) selectedUsers.add(parseInt(cb.value, 10));
        else selectedUsers.delete(parseInt(cb.value, 10));
      }});
      updateBatchUserButtons();
    }}

    function toggleUserSelection(userId, checked) {{
      if (checked) selectedUsers.add(userId);
      else selectedUsers.delete(userId);
      updateBatchUserButtons();
      const allCheckboxes = document.querySelectorAll('#usersTable input[type="checkbox"]');
      const allChecked = allCheckboxes.length > 0 && Array.from(allCheckboxes).every(cb => cb.checked);
      document.getElementById('selectAllUsers').checked = allChecked;
    }}

    function updateBatchUserButtons() {{
      const banBtn = document.getElementById('batchBanUsersBtn');
      const unbanBtn = document.getElementById('batchUnbanUsersBtn');
      const hasSelection = selectedUsers.size > 0;
      if (banBtn) banBtn.disabled = !hasSelection;
      if (unbanBtn) unbanBtn.disabled = !hasSelection;
    }}

    async function batchBanUsers() {{
      if (selectedUsers.size === 0) {{
        alert('Please select users to ban first.');
        return;
      }}
      if (!confirm(`Ban the selected ${{selectedUsers.size}} users?`)) return;
      const promises = Array.from(selectedUsers).map(userId => {{
        const fd = new FormData();
        fd.append('user_id', userId);
        return fetch('/admin/api/users/ban', {{ method: 'POST', body: fd }});
      }});
      await Promise.all(promises);
      selectedUsers.clear();
      refreshUsers();
    }}

    async function batchUnbanUsers() {{
      if (selectedUsers.size === 0) {{
        alert('Please select users to unban first.');
        return;
      }}
      if (!confirm(`Unban the selected ${{selectedUsers.size}} users?`)) return;
      const promises = Array.from(selectedUsers).map(userId => {{
        const fd = new FormData();
        fd.append('user_id', userId);
        return fetch('/admin/api/users/unban', {{ method: 'POST', body: fd }});
      }});
      await Promise.all(promises);
      selectedUsers.clear();
      refreshUsers();
    }}

    // Donated token pool data and state
    let allPoolTokens = [];
    let poolCurrentPage = 1;
    let poolSortField = 'id';
    let poolSortAsc = false;
    let selectedPoolTokens = new Set();
    let poolStatsData = {{}};

    async function refreshDonatedTokens() {{
      try {{
        const pageSize = parseInt(document.getElementById('poolPageSize').value);
        const search = document.getElementById('poolSearch').value.trim();
        const visibility = document.getElementById('poolVisibilityFilter').value;
        const status = document.getElementById('poolStatusFilter').value;
        const d = await fetchJson('/admin/api/donated-tokens' + buildQuery({{
          page: poolCurrentPage,
          page_size: pageSize,
          search,
          visibility,
          status,
          sort_field: poolSortField,
          sort_order: poolSortAsc ? 'asc' : 'desc'
        }}));
        poolStatsData = d;
        document.getElementById('poolTotalTokens').textContent = d.total || 0;
        document.getElementById('poolActiveTokens').textContent = d.active || 0;
        document.getElementById('poolPublicTokens').textContent = d.public || 0;
        document.getElementById('poolAvgSuccessRate').textContent =
          d.avg_success_rate === undefined || d.avg_success_rate === null ? '-' : formatSuccessRate(d.avg_success_rate, 1);
        allPoolTokens = (d.tokens || []).map(t => ({{
          ...t,
          success_rate: t.success_rate || 0,
          use_count: (t.success_count || 0) + (t.fail_count || 0)
        }}));
        const total = d.pagination?.total ?? allPoolTokens.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && poolCurrentPage > totalPages) {{
          poolCurrentPage = totalPages;
          return refreshDonatedTokens();
        }}
        selectedPoolTokens.clear();
        document.getElementById('selectAllPool').checked = false;
        renderPoolTable(allPoolTokens);
        renderPoolPagination(total, pageSize, totalPages);
      }} catch (e) {{ console.error(e); }}
    }}

    function filterPoolTokens() {{
      poolCurrentPage = 1;
      refreshDonatedTokens();
    }}

    function applyPoolQuickFilter(type) {{
      const visibilityEl = document.getElementById('poolVisibilityFilter');
      const statusEl = document.getElementById('poolStatusFilter');
      if (!visibilityEl || !statusEl) return;
      if (type === 'active') {{
        visibilityEl.value = '';
        statusEl.value = 'active';
      }} else if (type === 'public') {{
        visibilityEl.value = 'public';
        statusEl.value = '';
      }} else {{
        visibilityEl.value = '';
        statusEl.value = '';
      }}
      poolCurrentPage = 1;
      refreshDonatedTokens();
    }}

    function sortPoolTokens(field) {{
      if (poolSortField === field) {{
        poolSortAsc = !poolSortAsc;
      }} else {{
        poolSortField = field;
        poolSortAsc = false;
      }}
      poolCurrentPage = 1;
      refreshDonatedTokens();
    }}

    function goPoolPage(page) {{
      poolCurrentPage = page;
      refreshDonatedTokens();
    }}

    function toggleSelectAllPool(checked) {{
      const checkboxes = document.querySelectorAll('#donatedTokensTable input[type="checkbox"]');
      checkboxes.forEach(cb => {{
        cb.checked = checked;
        if (checked) selectedPoolTokens.add(parseInt(cb.value));
        else selectedPoolTokens.delete(parseInt(cb.value));
      }});
    }}

    function togglePoolSelection(id, checked) {{
      if (checked) selectedPoolTokens.add(id);
      else selectedPoolTokens.delete(id);
    }}

    async function batchDeletePoolTokens() {{
      if (selectedPoolTokens.size === 0) {{ alert('Please select tokens to delete first.'); return; }}
      if (!confirm(`Delete the selected ${{selectedPoolTokens.size}} tokens?`)) return;
      for (const id of selectedPoolTokens) {{
        const fd = new FormData();
        fd.append('token_id', id);
        await fetch('/admin/api/donated-tokens/delete', {{ method: 'POST', body: fd }});
      }}
      selectedPoolTokens.clear();
      refreshDonatedTokens();
    }}

    function renderPoolTable(tokens) {{
      const tb = document.getElementById('donatedTokensTable');
      if (!tokens.length) {{
        tb.innerHTML = '<tr><td colspan="9" class="py-6 text-center" style="color: var(--text-muted);">No donated tokens</td></tr>';
        return;
      }}
      tb.innerHTML = tokens.map(t => {{
        const username = escapeHtml(t.username || 'Unknown');
        return `
        <tr class="table-row">
          <td class="py-3 px-3">
            <input type="checkbox" value="${{t.id}}" ${{selectedPoolTokens.has(t.id) ? 'checked' : ''}} onchange="togglePoolSelection(${{t.id}}, this.checked)">
          </td>
          <td class="py-3 px-3">#${{t.id}}</td>
          <td class="py-3 px-3">${{username}}</td>
          <td class="py-3 px-3">${{t.visibility === 'public' ? '<span class="text-green-400">Public</span>' : '<span class="text-blue-400">Private</span>'}}</td>
          <td class="py-3 px-3">${{renderTokenStatus(t.status)}}</td>
          <td class="py-3 px-3">${{formatSuccessRate(t.success_rate, 1)}}</td>
          <td class="py-3 px-3">${{t.use_count}}</td>
          <td class="py-3 px-3">${{t.last_used ? new Date(t.last_used).toLocaleString() : '-'}}</td>
          <td class="py-3 px-3">
            <button onclick="toggleTokenVisibility(${{t.id}}, '${{t.visibility === 'public' ? 'private' : 'public'}}')" class="text-xs px-2 py-1 rounded bg-indigo-500/20 text-indigo-400 hover:bg-indigo-500/30 mr-1">Toggle</button>
            <button onclick="deleteDonatedToken(${{t.id}})" class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-400 hover:bg-red-500/30">Delete</button>
          </td>
        </tr>
      `;
      }}).join('');
    }}

    function renderPoolPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('poolPagination');
      const info = document.getElementById('poolInfo');
      const pages = document.getElementById('poolPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (poolCurrentPage - 1) * pageSize + 1;
      const end = Math.min(poolCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} tokens`;

      let html = '';
      if (poolCurrentPage > 1) html += `<button onclick="goPoolPage(${{poolCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= poolCurrentPage - 1 && i <= poolCurrentPage + 1)) {{
          html += `<button onclick="goPoolPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === poolCurrentPage ? 'text-white' : ''}}" style="background: ${{i === poolCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === 2 || i === totalPages - 1) {{
          html += `<span class="px-2">...</span>`;
        }}
      }}

      if (poolCurrentPage < totalPages) html += `<button onclick="goPoolPage(${{poolCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    async function toggleTokenVisibility(tokenId, newVisibility) {{
      const fd = new FormData();
      fd.append('token_id', tokenId);
      fd.append('visibility', newVisibility);
      await fetch('/admin/api/donated-tokens/visibility', {{ method: 'POST', body: fd }});
      refreshDonatedTokens();
    }}

    async function deleteDonatedToken(tokenId) {{
      if (!confirm('Delete this token?')) return;
      const fd = new FormData();
      fd.append('token_id', tokenId);
      await fetch('/admin/api/donated-tokens/delete', {{ method: 'POST', body: fd }});
      refreshDonatedTokens();
    }}

    refreshStats();
    refreshAnnouncement();
    refreshProxyApiKey();
    loadDbInfo();
    resetDbImportState('Please upload and parse an export file first.');
    const dbImportFile = document.getElementById('dbImportFile');
    if (dbImportFile) {{
      dbImportFile.addEventListener('change', () => {{
        resetDbImportState('New file selected. Please parse it first.');
      }});
    }}
    setInterval(refreshStats, 10000);

    // Theme management
    function initTheme() {{
      const saved = localStorage.getItem('theme');
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      const isDark = saved === 'dark' || (!saved && prefersDark);
      document.documentElement.classList.toggle('dark', isDark);
      document.getElementById('themeIcon').textContent = isDark ? '☀️' : '🌙';
    }}
    function toggleTheme() {{
      const isDark = document.documentElement.classList.toggle('dark');
      localStorage.setItem('theme', isDark ? 'dark' : 'light');
      document.getElementById('themeIcon').textContent = isDark ? '☀️' : '🌙';
    }}
    initTheme();
  </script>
  {COMMON_FOOTER}
</body>
</html>'''


def render_user_page(user) -> str:
    """Render the user dashboard page."""
    from kiro_gateway.metrics import metrics

    self_use_enabled = metrics.is_self_use_enabled()
    body_self_use_attr = "true" if self_use_enabled else "false"

    display_name_raw = user.username or "User"
    display_name = html.escape(display_name_raw)
    avatar_initial = html.escape(display_name_raw[0].upper() if display_name_raw else "👤")
    avatar_url = (user.avatar_url or "").strip()
    avatar_url_safe = ""
    if avatar_url.startswith(("http://", "https://")):
        avatar_url_safe = html.escape(avatar_url, quote=True)
    # Determine avatar display
    if avatar_url_safe:
        avatar_html = f'<img src="{avatar_url_safe}" class="w-16 h-16 rounded-full object-cover" alt="{display_name}">'
    else:
        avatar_html = f'<div class="w-16 h-16 rounded-full bg-indigo-500/20 flex items-center justify-center text-2xl">{avatar_initial}</div>'

    # Determine user info display based on login provider
    if user.github_id:
        user_info = '<span class="text-sm px-2 py-1 rounded bg-gray-700 text-white">GitHub user</span>'
    elif user.linuxdo_id:
        user_info = f'<span style="color: var(--text-muted);">Trust level: Lv.{user.trust_level}</span>'
    else:
        user_info = ''
    user_info_html = f'<div class="mt-1">{user_info}</div>' if user_info else ''

    page_template = '''<!DOCTYPE html>
<html lang="en">
<head>__COMMON_HEAD__</head>
<body data-self-use="__BODY_SELF_USE_ATTR__">
  __COMMON_NAV__
  <main class="max-w-6xl mx-auto px-4 py-8">
    <div class="card mb-6 user-hero">
      <div class="flex flex-col sm:flex-row sm:items-center gap-4">
        __AVATAR_HTML__
        <div class="flex-1">
          <div class="flex items-center gap-2 flex-wrap">
            <h1 class="text-2xl font-bold">Hello, __DISPLAY_NAME__</h1>
          </div>
          <p id="greetingText" class="text-sm" style="color: var(--text-muted);">Welcome back, what would you like to do today?</p>
          __USER_INFO_HTML__
          <div class="flex flex-wrap gap-2 mt-3">
            <button type="button" onclick="showTab('tokens'); showTokenSubTab('mine'); showDonateModal();" class="btn-primary text-sm px-3 py-1.5">+ Add token</button>
            <button type="button" onclick="showTab('keys'); generateKey();" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Generate API key</button>
            <a href="/playground" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Open playground</a>
          </div>
        </div>
        <div class="sm:ml-auto">
          <a href="/oauth2/logout" class="btn-primary">Log out</a>
        </div>
      </div>
    </div>
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
      <div class="card text-center">
        <div class="text-3xl font-bold text-indigo-400" id="tokenCount">-</div>
        <div class="text-sm" style="color: var(--text-muted);">My tokens</div>
      </div>
      <div class="card text-center public-only">
        <div class="text-3xl font-bold text-green-400" id="publicTokenCount">-</div>
        <div class="text-sm" style="color: var(--text-muted);">Public tokens</div>
      </div>
      <div class="card text-center">
        <div class="text-3xl font-bold text-amber-400" id="apiKeyCount">-</div>
        <div class="text-sm" style="color: var(--text-muted);">API Keys</div>
      </div>
      <div class="card text-center">
        <div class="text-3xl font-bold text-purple-400" id="requestCount">-</div>
        <div class="text-sm" style="color: var(--text-muted);">Total requests</div>
      </div>
    </div>
    <div id="userGuide" class="card mb-6">
      <div class="flex items-start gap-3">
        <div class="text-2xl">🧭</div>
        <div>
          <h2 id="guideTitle" class="font-bold">Welcome to KiroGate</h2>
          <p id="guideText" class="text-sm mt-1" style="color: var(--text-muted);">Get started in two steps: add a token, then generate an API key.</p>
          <div id="guideActions" class="flex flex-wrap gap-2 mt-3">
            <button type="button" onclick="showTab('tokens'); showTokenSubTab('mine'); showDonateModal();" class="btn-primary text-sm px-3 py-1.5">Add token</button>
            <button type="button" onclick="showTab('keys'); generateKey();" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Generate API key</button>
            <a href="/docs" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">View docs</a>
          </div>
        </div>
      </div>
    </div>
    <div class="card mb-6 self-use-only">
      <div class="flex items-start gap-3">
        <div class="text-2xl">🔒</div>
        <div>
          <h2 class="font-bold">Self-use mode enabled</h2>
          <p class="text-sm mt-1" style="color: var(--text-muted);">Public token pool and contributions are disabled; new registrations are closed.</p>
        </div>
      </div>
    </div>
    <div class="flex gap-2 mb-4 border-b" style="border-color: var(--border);">
      <button class="tab px-4 py-2 font-medium" onclick="showTab('tokens')" id="tab-tokens">🔑 Token management</button>
      <button class="tab px-4 py-2 font-medium" onclick="showTab('keys')" id="tab-keys">🗝️ API Keys</button>
    </div>
    <div id="panel-tokens" class="tab-panel">
      <div class="card">
        <!-- Collapsible token instructions -->
        <details class="mb-6 rounded-lg" style="background: linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(34, 211, 238, 0.08)); border: 1px solid var(--primary);">
          <summary class="p-4 cursor-pointer font-bold flex items-center gap-2 select-none">
            <span>💡</span> How to get a refresh token
            <svg class="w-4 h-4 ml-auto transition-transform details-arrow" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
          </summary>
          <div class="px-4 pb-4">
            <ol class="text-sm space-y-2" style="color: var(--text-muted);">
              <li><span class="font-medium" style="color: var(--text);">1.</span> Open <a href="https://app.kiro.dev/account/usage" target="_blank" class="text-indigo-400 hover:underline">https://app.kiro.dev/account/usage</a> and sign in.</li>
              <li><span class="font-medium" style="color: var(--text);">2.</span> Press <kbd class="px-1.5 py-0.5 rounded text-xs" style="background: var(--bg-input); border: 1px solid var(--border);">F12</kbd> to open Developer Tools.</li>
              <li><span class="font-medium" style="color: var(--text);">3.</span> Click the <strong>Application</strong> tab.</li>
              <li><span class="font-medium" style="color: var(--text);">4.</span> In the left sidebar, expand <strong>Storage</strong> → <strong>Cookies</strong>.</li>
              <li><span class="font-medium" style="color: var(--text);">5.</span> Select <code class="px-1 rounded" style="background: var(--bg-input);">https://app.kiro.dev</code>.</li>
              <li><span class="font-medium" style="color: var(--text);">6.</span> Find the entry named <code class="px-1 rounded text-green-400" style="background: var(--bg-input);">RefreshToken</code> and copy its <strong>Value</strong>.</li>
            </ol>
          </div>
        </details>

        <!-- Sub-tabs: My tokens / Public token pool -->
        <div class="flex gap-1 mb-4 p-1 rounded-lg" style="background: var(--bg-input);">
          <button onclick="showTokenSubTab('mine')" id="subtab-mine" class="subtab flex-1 px-4 py-2 rounded-md text-sm font-medium transition-all">🔐 My tokens</button>
          <button onclick="showTokenSubTab('public')" id="subtab-public" class="subtab flex-1 px-4 py-2 rounded-md text-sm font-medium transition-all public-only">🌐 Public token pool</button>
        </div>

        <!-- My tokens panel -->
        <div id="subtab-panel-mine">
          <div class="flex flex-wrap items-center gap-3 mb-3 toolbar">
            <h2 class="text-lg font-bold">My tokens</h2>
            <div class="flex-1 flex items-center gap-2 flex-wrap">
              <input type="text" id="tokensSearch" placeholder="Search by ID or status..." oninput="filterTokens()" class="px-3 py-1.5 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); min-width: 160px;">
              <select id="tokenVisibilityFilter" onchange="filterTokens()" class="px-3 py-1.5 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border);">
                <option value="">All visibility</option>
                <option value="public" class="public-only">Public</option>
                <option value="private">Private</option>
              </select>
              <select id="tokenStatusFilter" onchange="filterTokens()" class="px-3 py-1.5 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border);">
                <option value="">All statuses</option>
                <option value="active">Active</option>
                <option value="invalid">Invalid</option>
                <option value="expired">Expired</option>
              </select>
              <select id="tokensPageSize" onchange="filterTokens()" class="px-3 py-1.5 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border);">
                <option value="10">10 / page</option>
                <option value="20">20 / page</option>
                <option value="50">50 / page</option>
              </select>
              <button onclick="refreshTokens()" class="btn btn-primary text-sm px-3 py-1.5 rounded-lg" style="background: var(--primary); color: white;">Refresh</button>
              <button onclick="batchDeleteTokens()" id="batchDeleteTokensBtn" class="btn btn-danger text-sm px-3 py-1.5 rounded-lg" style="background: #ef4444; color: white; display: none;">Delete selected</button>
            </div>
            <button onclick="showDonateModal()" class="btn-primary">+ Add token</button>
          </div>
          <div class="flex flex-wrap items-center gap-2 mb-4 text-xs">
            <span style="color: var(--text-muted);">Visibility</span>
            <button type="button" class="filter-chip" data-group="visibility" data-value="" onclick="setTokenVisibility('')">All</button>
            <button type="button" class="filter-chip public-only" data-group="visibility" data-value="public" onclick="setTokenVisibility('public')">Public</button>
            <button type="button" class="filter-chip" data-group="visibility" data-value="private" onclick="setTokenVisibility('private')">Private</button>
            <span class="ml-2" style="color: var(--text-muted);">Status</span>
            <button type="button" class="filter-chip" data-group="status" data-value="" onclick="setTokenStatus('')">All</button>
            <button type="button" class="filter-chip" data-group="status" data-value="active" onclick="setTokenStatus('active')">Active</button>
            <button type="button" class="filter-chip" data-group="status" data-value="invalid" onclick="setTokenStatus('invalid')">Invalid</button>
            <button type="button" class="filter-chip" data-group="status" data-value="expired" onclick="setTokenStatus('expired')">Expired</button>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-sm data-table">
              <thead>
                <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                  <th class="text-left py-3 px-3" style="width: 40px;">
                    <input type="checkbox" id="selectAllTokens" onchange="toggleAllTokens(this.checked)" class="cursor-pointer">
                  </th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortTokens('id')">ID ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortTokens('visibility')">Visibility ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortTokens('status')">Status ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortTokens('success_rate')">Success rate ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortTokens('last_used')">Last used ↕</th>
                  <th class="text-left py-3 px-3">Actions</th>
                </tr>
              </thead>
              <tbody id="tokenTable">
                <tr><td colspan="7" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
              </tbody>
            </table>
          </div>
          <div id="tokensPagination" class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border); display: none;">
            <span id="tokensInfo" class="text-sm" style="color: var(--text-muted);"></span>
            <div id="tokensPages" class="flex gap-1"></div>
          </div>
        </div>

        <!-- Public token pool panel -->
        <div id="subtab-panel-public" class="public-only" style="display: none;">
          <div class="flex flex-wrap items-center gap-3 mb-4 toolbar">
            <h2 class="text-lg font-bold">Public token pool</h2>
            <div class="flex-1 flex items-center gap-2 flex-wrap">
              <input type="text" id="publicTokenSearch" placeholder="Search contributors..." oninput="filterPublicTokens()" class="px-3 py-1.5 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); min-width: 140px;">
              <select id="publicTokenPageSize" onchange="filterPublicTokens()" class="px-3 py-1.5 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border);">
                <option value="10">10 / page</option>
                <option value="20" selected>20 / page</option>
                <option value="50">50 / page</option>
              </select>
              <button onclick="loadPublicTokens()" class="btn btn-primary text-sm px-3 py-1.5 rounded-lg" style="background: var(--primary); color: white;">Refresh</button>
            </div>
            <div class="flex items-center gap-4 text-sm">
              <span style="color: var(--text-muted);">Total <strong id="publicPoolCount" class="text-green-400">-</strong></span>
              <span style="color: var(--text-muted);">Average success rate <strong id="publicPoolAvgRate" class="text-indigo-400">-</strong></span>
            </div>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-sm data-table">
              <thead>
                <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                  <th class="text-left py-3 px-3">#</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPublicTokens('username')">Contributor ↕</th>
                  <th class="text-left py-3 px-3">Status</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPublicTokens('success_rate')">Success rate ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPublicTokens('use_count')">Usage count ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortPublicTokens('last_used')">Last used ↕</th>
                </tr>
              </thead>
              <tbody id="publicTokenTable">
                <tr><td colspan="6" class="py-6 text-center" style="color: var(--text-muted);">Loading...</td></tr>
              </tbody>
            </table>
          </div>
          <div id="publicTokenPagination" class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border); display: none;">
            <span id="publicTokenInfo" class="text-sm" style="color: var(--text-muted);"></span>
            <div id="publicTokenPages" class="flex gap-1"></div>
          </div>
          <p class="mt-4 text-sm public-only" style="color: var(--text-muted);">
            💡 The public token pool is contributed by community members and shared by all users. You can also switch to "My tokens" to add your own tokens.
          </p>
        </div>
      </div>
    </div>
    <div id="panel-keys" class="tab-panel" style="display: none;">
      <div class="card">
        <div class="flex flex-wrap justify-between items-center gap-4 mb-3 toolbar">
          <h2 class="text-lg font-bold">My API keys</h2>
          <div class="flex items-center gap-2">
            <input type="text" id="keysSearch" placeholder="Search key or name..." oninput="filterKeys()"
              class="px-3 py-2 rounded-lg text-sm w-40" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
            <select id="keysActiveFilter" onchange="filterKeys()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="">All statuses</option>
              <option value="true">Enabled</option>
              <option value="false">Disabled</option>
            </select>
            <select id="keysPageSize" onchange="filterKeys()" class="px-3 py-2 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
              <option value="10" selected>10 / page</option>
              <option value="20">20 / page</option>
              <option value="50">50 / page</option>
            </select>
            <button onclick="refreshKeys()" class="btn btn-primary text-sm">Refresh</button>
            <button onclick="generateKey()" class="btn-primary text-sm">+ Generate new key</button>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2 mb-4 text-xs">
          <span style="color: var(--text-muted);">Status</span>
          <button type="button" class="filter-chip" data-group="keys-active" data-value="" onclick="setKeysActive('')">All</button>
          <button type="button" class="filter-chip" data-group="keys-active" data-value="true" onclick="setKeysActive('true')">Enabled</button>
          <button type="button" class="filter-chip" data-group="keys-active" data-value="false" onclick="setKeysActive('false')">Disabled</button>
        </div>
        <div class="overflow-x-auto">
            <table class="w-full text-sm data-table">
              <thead>
                <tr style="color: var(--text-muted); border-bottom: 1px solid var(--border);">
                  <th class="text-left py-3 px-3">
                    <input type="checkbox" id="selectAllKeys" onchange="toggleSelectAllKeys()" style="cursor: pointer;">
                  </th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortKeys('key_prefix')">Key ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortKeys('name')">Name ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortKeys('is_active')">Status ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortKeys('request_count')">Requests ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortKeys('last_used')">Last used ↕</th>
                  <th class="text-left py-3 px-3 cursor-pointer hover:text-indigo-400" onclick="sortKeys('created_at')">Created at ↕</th>
                  <th class="text-left py-3 px-3">Actions</th>
                </tr>
            </thead>
            <tbody id="keyTable"></tbody>
          </table>
        </div>
        <div class="flex items-center justify-between mt-4 pt-4" style="border-top: 1px solid var(--border);">
          <div class="flex items-center gap-2">
            <button onclick="batchSetKeysActive(true)" class="text-xs px-3 py-1.5 rounded bg-emerald-500/20 text-emerald-400 hover:bg-emerald-500/30" id="batchEnableKeysBtn" style="display: none;">Enable selected</button>
            <button onclick="batchSetKeysActive(false)" class="text-xs px-3 py-1.5 rounded bg-amber-500/20 text-amber-400 hover:bg-amber-500/30" id="batchDisableKeysBtn" style="display: none;">Disable selected</button>
            <button onclick="batchDeleteKeys()" class="text-xs px-3 py-1.5 rounded bg-red-500/20 text-red-400 hover:bg-red-500/30" id="batchDeleteKeysBtn" style="display: none;">Delete selected</button>
            <span id="selectedKeysCount" class="text-sm" style="color: var(--text-muted); display: none;"></span>
          </div>
          <div id="keysPagination" style="display: none;">
            <span id="keysInfo" class="text-sm mr-4" style="color: var(--text-muted);"></span>
            <div id="keysPages" class="inline-flex gap-1"></div>
          </div>
        </div>
          <p class="mt-4 text-sm" style="color: var(--text-muted);">
          💡 API keys are shown only once when created. Please store them safely. Usage: <code class="bg-black/20 px-1 rounded">Authorization: Bearer sk-xxx</code><br>
          ⚠️ Each account can create at most <strong>10</strong> API keys
        </p>
      </div>
    </div>
  </main>
  <div id="donateModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50" style="display: none;">
    <div class="card w-full max-w-md mx-4">
      <h3 class="text-lg font-bold mb-4">🎁 Bulk add refresh tokens</h3>

      <!-- Token input area -->
      <div class="mb-3">
        <label class="text-sm font-medium mb-2 block">📝 Paste tokens</label>
        <textarea id="donateTokens" class="w-full h-32 p-3 rounded-lg text-sm" style="background: var(--bg-input); border: 1px solid var(--border);" placeholder="Supported formats:&#10;• One token per line&#10;• Comma separated: token1, token2, token3&#10;• Mixed formats"></textarea>
        <p class="text-xs mt-1" style="color: var(--text-muted);">💡 Supports multiple lines or comma-separated tokens, automatically removing empty lines and duplicates.</p>
      </div>

      <!-- File upload -->
      <div class="mb-4">
        <label class="text-sm font-medium mb-2 block">📁 Or upload JSON file</label>
        <input id="donateFile" type="file" accept=".json" class="w-full text-sm p-2 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">
        <p class="text-xs mt-1" style="color: var(--text-muted);">Supports JSON files exported from Kiro Account Manager.</p>
      </div>

      <!-- Visibility selection -->
      <div class="mb-3">
        <label class="text-sm font-medium mb-2 block">🔒 Visibility</label>
        <div class="flex gap-2">
          <button onclick="setDonateMode('private')" id="donateMode-private" class="donate-mode-btn flex-1 px-4 py-2 rounded-lg text-sm font-medium transition-all" style="background: var(--bg-input); border: 1px solid var(--border);">
            🔐 Private
          </button>
          <button onclick="setDonateMode('public')" id="donateMode-public" class="donate-mode-btn flex-1 px-4 py-2 rounded-lg text-sm font-medium transition-all public-only" style="background: var(--bg-input); border: 1px solid var(--border);">
            🌐 Public
          </button>
        </div>
      </div>

      <!-- Anonymous option (shown only in public mode) -->
      <div id="anonymousOption" class="mb-4 p-3 rounded-lg public-only" style="background: var(--bg-input); border: 1px solid var(--border); display: none;">
        <label class="flex items-center gap-2 cursor-pointer">
          <input type="checkbox" id="donateAnonymous" class="w-4 h-4 rounded">
          <div class="text-sm">
            <span class="font-medium">Anonymous contribution</span>
            <p class="text-xs mt-0.5" style="color: var(--text-muted);">Your username will not be shown.</p>
          </div>
        </label>
      </div>

      <input type="hidden" id="donateVisibility" value="private">

      <div class="flex justify-end gap-2 mt-4">
        <button onclick="hideDonateModal()" class="px-4 py-2 rounded-lg" style="background: var(--bg-input);">Cancel</button>
        <button onclick="submitTokens()" class="btn-primary">Submit and import</button>
      </div>
    </div>
  </div>
  <!-- API key display modal -->
  <div id="keyModal" style="display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.5); z-index: 100; align-items: center; justify-content: center;">
    <div class="card" style="max-width: 500px; width: 90%; margin: 20px;">
      <h3 class="text-lg font-bold mb-4">🔑 API key generated</h3>
      <p class="text-sm mb-4" style="color: var(--text-muted);">Please copy and save now; this key <strong class="text-red-400">is shown only once</strong>:</p>
      <div id="tokenSourceInfo" class="mb-4 p-3 rounded-lg text-sm" style="display: none;"></div>
      <div class="flex items-center gap-2 p-3 rounded-lg" style="background: var(--bg-input);">
        <code id="generatedKey" class="flex-1 font-mono text-sm break-all" style="word-break: break-all;"></code>
        <button onclick="copyKey()" class="btn-primary text-sm px-3 py-1 flex-shrink-0">Copy</button>
      </div>
      <p id="copyStatus" class="text-sm mt-2 text-green-400" style="display: none;">✓ Copied to clipboard</p>
      <div class="flex justify-end mt-4">
        <button onclick="hideKeyModal()" class="btn-primary">OK</button>
      </div>
    </div>
  </div>
  <!-- Key name input modal -->
  <div id="keyNameModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50" style="display: none;">
    <div class="card w-full max-w-sm mx-4">
      <h3 class="text-lg font-bold mb-2">Key name</h3>
      <p class="text-sm mb-4" style="color: var(--text-muted);">Optional, for easier identification</p>
      <input id="keyNameInput" type="text" placeholder="For example: My desktop client" class="w-full rounded px-3 py-2" style="background: var(--bg-input); border: 1px solid var(--border); color: var(--text);">
      <div class="flex justify-end gap-2 mt-4">
        <button onclick="handleKeyName(false)" class="px-4 py-2 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Cancel</button>
        <button onclick="handleKeyName(true)" class="btn-primary px-4 py-2">OK</button>
      </div>
    </div>
  </div>
  <!-- Custom confirm dialog -->
  <div id="confirmModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50" style="display: none;">
    <div class="card w-full max-w-sm mx-4 text-center">
      <div id="confirmIcon" class="text-4xl mb-4">⚠️</div>
      <h3 id="confirmTitle" class="text-lg font-bold mb-2">Confirm action</h3>
      <p id="confirmMessage" class="text-sm mb-6" style="color: var(--text-muted);"></p>
      <div class="flex justify-center gap-3">
        <button onclick="handleConfirm(false)" class="px-4 py-2 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Cancel</button>
        <button onclick="handleConfirm(true)" id="confirmBtn" class="px-4 py-2 rounded-lg text-white" style="background: #ef4444;">Confirm</button>
      </div>
    </div>
  </div>
  __COMMON_FOOTER__
  <style>
    .user-hero {{
      border: 1px solid rgba(56, 189, 248, 0.25);
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(34, 211, 238, 0.08));
      position: relative;
      overflow: hidden;
    }}
    .user-hero::after {{
      content: '';
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at 85% 10%, rgba(163, 230, 53, 0.18), transparent 45%);
      opacity: 0.6;
      pointer-events: none;
    }}
    .kpi-grid .card {{
      position: relative;
      overflow: hidden;
    }}
    .kpi-grid .card::after {{
      content: '';
      position: absolute;
      top: -40%;
      right: -30%;
      width: 120px;
      height: 120px;
      background: radial-gradient(circle, rgba(56, 189, 248, 0.25), transparent 60%);
      opacity: 0.6;
      pointer-events: none;
    }}
    .tab {{
      color: var(--text-muted);
      border-bottom: 2px solid transparent;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      font-size: 0.85rem;
    }}
    .tab.active {{
      color: var(--primary);
      border-bottom-color: var(--primary);
      text-shadow: 0 0 14px rgba(56, 189, 248, 0.45);
    }}
    .table-row:hover {{ background: var(--bg-hover); }}
    .subtab {{ color: var(--text-muted); }}
    .subtab.active {{
      background: linear-gradient(135deg, var(--primary), var(--accent));
      color: white;
      box-shadow: 0 12px 24px rgba(56, 189, 248, 0.25);
    }}
    .donate-mode-btn {{ color: var(--text-muted); }}
    .donate-mode-btn.active {{
      background: linear-gradient(135deg, var(--primary), var(--accent));
      color: white;
    }}
    .filter-chip {{
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 0.25rem 0.7rem;
      background: rgba(15, 23, 42, 0.04);
      color: var(--text-muted);
      transition: all 0.2s ease;
      backdrop-filter: blur(10px);
    }}
    [data-theme="dark"] .filter-chip {{
      background: rgba(15, 23, 42, 0.4);
    }}
    .filter-chip:hover {{ color: var(--text); border-color: var(--border-dark); }}
    .filter-chip.active {{
      background: linear-gradient(135deg, var(--primary), var(--accent));
      color: white;
      border-color: transparent;
      box-shadow: 0 10px 22px rgba(56, 189, 248, 0.25);
    }}
    details[open] .details-arrow {{ transform: rotate(180deg); }}
  </style>
  <script>
    let currentTab = 'tokens';
    let confirmCallback = null;
    let keyNameCallback = null;
    let userHasTokens = false;
    const SELF_USE_MODE = __SELF_USE_MODE__;

    // Token table state
    let allTokens = [];
    let tokensCurrentPage = 1;
    let tokensSortField = 'id';
    let tokensSortAsc = false;
    let selectedTokenIds = new Set();

    function buildQuery(params) {{
      const qs = new URLSearchParams();
      Object.entries(params).forEach(([key, value]) => {{
        if (value === undefined || value === null || value === '') return;
        qs.append(key, String(value));
      }});
      const str = qs.toString();
      return str ? `?${{str}}` : '';
    }}

    async function fetchJson(url, options = {{}}) {{
      const r = await fetch(url, options);
      const text = await r.text();
      let data = {{}};
      try {{ data = text ? JSON.parse(text) : {{}}; }} catch (e) {{ data = {{}}; }}
      if (!r.ok) throw data;
      return data;
    }}

    function renderTokenStatus(status) {{
      if (status === 'active') return '<span class="text-green-400">Active</span>';
      if (status === 'invalid') return '<span class="text-red-400">Invalid</span>';
      if (status === 'expired') return '<span class="text-red-400">Expired</span>';
      return `<span class="text-red-400">${{status || '-'}}</span>`;
    }}

    function normalizeSuccessRate(rate) {{
      const value = Number(rate);
      if (!Number.isFinite(value)) return null;
      return value <= 1 ? value * 100 : value;
    }}

    function formatSuccessRate(rate, digits = 1) {{
      const percent = normalizeSuccessRate(rate);
      if (percent === null) return '-';
      return percent.toFixed(digits) + '%';
    }}

    function applySelfUseMode() {{
      if (!SELF_USE_MODE) return;
      const publicOption = document.querySelector('#tokenVisibilityFilter option[value="public"]');
      if (publicOption) publicOption.remove();
      const visibilityFilter = document.getElementById('tokenVisibilityFilter');
      if (visibilityFilter && visibilityFilter.value === 'public') visibilityFilter.value = '';
    }}

    function setTokenVisibility(value) {{
      const select = document.getElementById('tokenVisibilityFilter');
      if (!select) return;
      select.value = value;
      updateTokenChips();
      filterTokens();
    }}

    function setTokenStatus(value) {{
      const select = document.getElementById('tokenStatusFilter');
      if (!select) return;
      select.value = value;
      updateTokenChips();
      filterTokens();
    }}

    function updateTokenChips() {{
      const visibility = document.getElementById('tokenVisibilityFilter')?.value ?? '';
      const status = document.getElementById('tokenStatusFilter')?.value ?? '';
      document.querySelectorAll('.filter-chip[data-group="visibility"]').forEach(chip => {{
        chip.classList.toggle('active', chip.dataset.value === visibility);
      }});
      document.querySelectorAll('.filter-chip[data-group="status"]').forEach(chip => {{
        chip.classList.toggle('active', chip.dataset.value === status);
      }});
    }}

    function setKeysActive(value) {{
      const select = document.getElementById('keysActiveFilter');
      if (!select) return;
      select.value = value;
      updateKeysChips();
      filterKeys();
    }}

    function updateKeysChips() {{
      const activeValue = document.getElementById('keysActiveFilter')?.value ?? '';
      document.querySelectorAll('.filter-chip[data-group="keys-active"]').forEach(chip => {{
        chip.classList.toggle('active', chip.dataset.value === activeValue);
      }});
    }}

    function setGreeting() {{
      const el = document.getElementById('greetingText');
      if (!el) return;
      const hour = new Date().getHours();
      let text = 'Hello, what would you like to do first today?';
      if (hour < 6) text = 'It is late, remember to rest. What would you like to do?';
      else if (hour < 12) text = 'Good morning, what would you like to do first today?';
      else if (hour < 18) text = 'Good afternoon, what would you like to do today?';
      else text = 'Good evening, what would you like to do today?';
      el.textContent = text;
    }}

    function updateUserGuide(profile) {{
      const tokenCount = profile.token_count || 0;
      const keyCount = profile.api_key_count || 0;
      const guideTitle = document.getElementById('guideTitle');
      const guideText = document.getElementById('guideText');
      const guideActions = document.getElementById('guideActions');
      if (!guideTitle || !guideText || !guideActions) return;

      if (tokenCount === 0 && keyCount === 0) {{
        guideTitle.textContent = 'Quick start: two steps';
        guideText.textContent = 'First add a refresh token, then generate an API key to start calling.';
        guideActions.innerHTML = `
          <button type="button" onclick="showTab('tokens'); showTokenSubTab('mine'); showDonateModal();" class="btn-primary text-sm px-3 py-1.5">Add token</button>
          <button type="button" onclick="showTab('keys'); generateKey();" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Generate API key</button>
          <a href="/docs" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">View docs</a>
        `;
        return;
      }}

      if (tokenCount === 0) {{
        guideTitle.textContent = SELF_USE_MODE ? 'Add a token to use self-use mode' : 'Add tokens for a more stable experience';
        guideText.textContent = SELF_USE_MODE
          ? 'In self-use mode you must add private tokens before generating an API key.'
          : 'The current API key will use the public token pool; adding your own tokens is recommended.';
        guideActions.innerHTML = `
          <button type="button" onclick="showTab('tokens'); showTokenSubTab('mine'); showDonateModal();" class="btn-primary text-sm px-3 py-1.5">Add token</button>
          ${{SELF_USE_MODE ? '' : '<button type="button" onclick="showTab(\\'tokens\\'); showTokenSubTab(\\'public\\');" class="text-sm px-3 py-1.5 rounded-lg public-only" style="background: var(--bg-input); border: 1px solid var(--border);">View public token pool</button>'}}
        `;
        return;
      }}

      if (keyCount === 0) {{
        guideTitle.textContent = 'One more step: generate an API key';
        guideText.textContent = 'You have added tokens; generate a key to start calling the API.';
        guideActions.innerHTML = `
          <button type="button" onclick="showTab('keys'); generateKey();" class="btn-primary text-sm px-3 py-1.5">Generate API key</button>
          <a href="/playground" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Open playground</a>
        `;
        return;
      }}

      guideTitle.textContent = 'All set';
      guideText.textContent = 'You are ready to call the API. You can test or manage tokens.';
      guideActions.innerHTML = `
        <a href="/playground" class="btn-primary text-sm px-3 py-1.5">Open playground</a>
        <button type="button" onclick="showTab('tokens'); showTokenSubTab('mine');" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Manage tokens</button>
        <a href="/docs" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">View docs</a>
      `;
    }}

    function showTab(tab) {{
      currentTab = tab;
      document.querySelectorAll('.tab-panel').forEach(p => p.style.display = 'none');
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.getElementById('panel-' + tab).style.display = 'block';
      document.getElementById('tab-' + tab).classList.add('active');
    }}

    // Custom confirmation dialog
    function showConfirmModal(options) {{
      return new Promise((resolve) => {{
        document.getElementById('confirmIcon').textContent = options.icon || '⚠️';
        document.getElementById('confirmTitle').textContent = options.title || 'Confirm action';
        document.getElementById('confirmMessage').textContent = options.message || '';
        const btn = document.getElementById('confirmBtn');
        btn.textContent = options.confirmText || 'Confirm';
        btn.style.background = options.danger ? '#ef4444' : '#6366f1';
        confirmCallback = resolve;
        document.getElementById('confirmModal').style.display = 'flex';
      }});
    }}

    function handleConfirm(result) {{
      document.getElementById('confirmModal').style.display = 'none';
      if (confirmCallback) {{
        confirmCallback(result);
        confirmCallback = null;
      }}
    }}

    function showKeyNameModal(defaultValue) {{
      return new Promise((resolve) => {{
        keyNameCallback = resolve;
        const input = document.getElementById('keyNameInput');
        input.value = defaultValue || '';
        document.getElementById('keyNameModal').style.display = 'flex';
        input.focus();
        input.select();
      }});
    }}

    function handleKeyName(confirmed) {{
      document.getElementById('keyNameModal').style.display = 'none';
      if (keyNameCallback) {{
        if (!confirmed) {{
          keyNameCallback(null);
        }} else {{
          keyNameCallback(document.getElementById('keyNameInput').value.trim());
        }}
        keyNameCallback = null;
      }}
    }}

    async function loadProfile() {{
      try {{
        const r = await fetch('/user/api/profile');
        const d = await r.json();
        document.getElementById('tokenCount').textContent = d.token_count || 0;
        document.getElementById('publicTokenCount').textContent = d.public_token_count || 0;
        document.getElementById('apiKeyCount').textContent = d.api_key_count || 0;
        document.getElementById('requestCount').textContent = '-';
        userHasTokens = (d.token_count || 0) > 0;
        updateUserGuide(d);
      }} catch (e) {{ console.error(e); }}
    }}

    async function loadTokens() {{
      try {{
        const pageSize = parseInt(document.getElementById('tokensPageSize').value);
        const search = document.getElementById('tokensSearch').value.trim();
        const visibility = document.getElementById('tokenVisibilityFilter').value;
        const status = document.getElementById('tokenStatusFilter').value;
        const d = await fetchJson('/user/api/tokens' + buildQuery({{
          page: tokensCurrentPage,
          page_size: pageSize,
          search,
          visibility,
          status,
          sort_field: tokensSortField,
          sort_order: tokensSortAsc ? 'asc' : 'desc'
        }}));
        allTokens = d.tokens || [];
        const total = d.pagination?.total ?? allTokens.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && tokensCurrentPage > totalPages) {{
          tokensCurrentPage = totalPages;
          return loadTokens();
        }}
        selectedTokenIds.clear();
        renderTokenTable(allTokens);
        renderTokensPagination(total, pageSize, totalPages);
        updateBatchDeleteTokenBtn();
        updateTokenChips();
      }} catch (e) {{ console.error(e); }}
    }}

    async function refreshTokens() {{
      await loadTokens();
    }}

    function filterTokens() {{
      tokensCurrentPage = 1;
      updateTokenChips();
      loadTokens();
    }}

    function sortTokens(field) {{
      if (tokensSortField === field) {{
        tokensSortAsc = !tokensSortAsc;
      }} else {{
        tokensSortField = field;
        tokensSortAsc = true;
      }}
      tokensCurrentPage = 1;
      loadTokens();
    }}

    function goTokensPage(page) {{
      tokensCurrentPage = page;
      loadTokens();
    }}

    function renderTokenTable(tokens) {{
      const tb = document.getElementById('tokenTable');
      if (!tokens || !tokens.length) {{
        tb.innerHTML = '<tr><td colspan="7" class="py-8 text-center" style="color: var(--text-muted);"><div class="mb-3">No tokens yet, add one to get started.</div><button type="button" onclick="showDonateModal()" class="btn-primary text-sm px-3 py-1.5">+ Add token</button></td></tr>';
        document.getElementById('tokensPagination').style.display = 'none';
        document.getElementById('selectAllTokens').checked = false;
        return;
      }}
      tb.innerHTML = tokens.map(t => {{
        const canToggle = !SELF_USE_MODE || t.visibility === 'public';
        const toggleTarget = t.visibility === 'public' ? 'private' : 'public';
        const toggleLabel = SELF_USE_MODE ? 'Set to private' : 'Toggle';
        const toggleBtn = canToggle
          ? `<button onclick="toggleVisibility(${{t.id}}, '${{toggleTarget}}')" class="text-xs px-2 py-1 rounded bg-indigo-500/20 text-indigo-400 mr-1">${{toggleLabel}}</button>`
          : '';
        return `
          <tr class="table-row">
            <td class="py-3 px-3">
              <input type="checkbox" class="token-checkbox" data-token-id="${{t.id}}" onchange="toggleTokenSelection(${{t.id}}, this.checked)" ${{selectedTokenIds.has(t.id) ? 'checked' : ''}} style="cursor: pointer;">
            </td>
            <td class="py-3 px-3">#${{t.id}}</td>
            <td class="py-3 px-3"><span class="${{t.visibility === 'public' ? 'text-green-400' : 'text-blue-400'}}">${{t.visibility === 'public' ? 'Public' : 'Private'}}</span></td>
            <td class="py-3 px-3">${{renderTokenStatus(t.status)}}</td>
            <td class="py-3 px-3">${{formatSuccessRate(t.success_rate)}}</td>
            <td class="py-3 px-3">${{t.last_used ? new Date(t.last_used).toLocaleString() : '-'}}</td>
            <td class="py-3 px-3">
              ${{toggleBtn}}
              <button onclick="deleteToken(${{t.id}})" class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-400">Delete</button>
            </td>
          </tr>
        `;
      }}).join('');

      const allChecked = tokens.length > 0 && tokens.every(t => selectedTokenIds.has(t.id));
      document.getElementById('selectAllTokens').checked = allChecked;
    }}

    function renderTokensPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('tokensPagination');
      const info = document.getElementById('tokensInfo');
      const pages = document.getElementById('tokensPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (tokensCurrentPage - 1) * pageSize + 1;
      const end = Math.min(tokensCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} items`;

      let html = '';
      if (tokensCurrentPage > 1) html += `<button onclick="goTokensPage(${{tokensCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= tokensCurrentPage - 1 && i <= tokensCurrentPage + 1)) {{
          html += `<button onclick="goTokensPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === tokensCurrentPage ? 'text-white' : ''}}" style="background: ${{i === tokensCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === tokensCurrentPage - 2 || i === tokensCurrentPage + 2) {{
          html += '<span class="px-2">...</span>';
        }}
      }}

      if (tokensCurrentPage < totalPages) html += `<button onclick="goTokensPage(${{tokensCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    function toggleTokenSelection(tokenId, checked) {{
      if (checked) {{
        selectedTokenIds.add(tokenId);
      }} else {{
        selectedTokenIds.delete(tokenId);
      }}
      updateBatchDeleteTokenBtn();

      const allCheckboxes = document.querySelectorAll('.token-checkbox');
      const allChecked = allCheckboxes.length > 0 && Array.from(allCheckboxes).every(cb => cb.checked);
      document.getElementById('selectAllTokens').checked = allChecked;
    }}

    function toggleAllTokens(checked) {{
      document.querySelectorAll('.token-checkbox').forEach(cb => {{
        cb.checked = checked;
        const tokenId = parseInt(cb.dataset.tokenId);
        if (checked) {{
          selectedTokenIds.add(tokenId);
        }} else {{
          selectedTokenIds.delete(tokenId);
        }}
      }});
      updateBatchDeleteTokenBtn();
    }}

    function updateBatchDeleteTokenBtn() {{
      const btn = document.getElementById('batchDeleteTokensBtn');
      if (selectedTokenIds.size > 0) {{
        btn.style.display = 'inline-block';
        btn.textContent = `Batch delete (${{selectedTokenIds.size}})`;
      }} else {{
        btn.style.display = 'none';
      }}
    }}

    async function batchDeleteTokens() {{
      if (selectedTokenIds.size === 0) return;
      const confirmed = await showConfirmModal({{
        icon: '🗑️',
        title: 'Batch delete',
        message: `Are you sure you want to delete the selected ${{selectedTokenIds.size}} tokens? This action cannot be undone.`,
        confirmText: 'Delete',
        danger: true
      }});
      if (!confirmed) return;

      for (const tokenId of selectedTokenIds) {{
        await fetch('/user/api/tokens/' + tokenId, {{ method: 'DELETE' }});
      }}
      selectedTokenIds.clear();
      loadTokens();
      loadProfile();
    }}

    // API keys list data and state
    let allKeys = [];
    let keysCurrentPage = 1;
    let keysSortField = 'created_at';
    let keysSortAsc = false;
    let selectedKeys = new Set();

    async function loadKeys() {{
      try {{
        const pageSize = parseInt(document.getElementById('keysPageSize').value);
        const search = document.getElementById('keysSearch').value.trim();
        const activeValue = document.getElementById('keysActiveFilter').value;
        const isActive = activeValue === 'true' ? true : activeValue === 'false' ? false : undefined;
        const d = await fetchJson('/user/api/keys' + buildQuery({{
          page: keysCurrentPage,
          page_size: pageSize,
          search,
          is_active: isActive,
          sort_field: keysSortField,
          sort_order: keysSortAsc ? 'asc' : 'desc'
        }}));
        allKeys = d.keys || [];
        const total = d.pagination?.total ?? allKeys.length;
        const totalPages = Math.ceil(total / pageSize) || 1;
        if (totalPages > 0 && keysCurrentPage > totalPages) {{
          keysCurrentPage = totalPages;
          return loadKeys();
        }}
        selectedKeys.clear();
        renderKeysTable(allKeys);
        renderKeysPagination(total, pageSize, totalPages);
        updateBatchDeleteUI();
        updateSelectAllCheckbox();
        updateKeysChips();
      }} catch (e) {{ console.error(e); }}
    }}

    async function refreshKeys() {{
      await loadKeys();
    }}

    function filterKeys() {{
      keysCurrentPage = 1;
      updateKeysChips();
      loadKeys();
    }}

    function sortKeys(field) {{
      if (keysSortField === field) {{
        keysSortAsc = !keysSortAsc;
      }} else {{
        keysSortField = field;
        keysSortAsc = true;
      }}
      keysCurrentPage = 1;
      loadKeys();
    }}

    function goKeysPage(page) {{
      keysCurrentPage = page;
      loadKeys();
    }}

    function renderKeysTable(keys) {{
      const tb = document.getElementById('keyTable');
      if (!keys || !keys.length) {{
        tb.innerHTML = '<tr><td colspan="8" class="py-8 text-center" style="color: var(--text-muted);"><div class="mb-3">No API keys yet, generate one to get started.</div><button type="button" onclick="generateKey()" class="btn-primary text-sm px-3 py-1.5">+ Generate API key</button></td></tr>';
        document.getElementById('keysPagination').style.display = 'none';
        return;
      }}
      tb.innerHTML = keys.map(k => {{
        const keyPrefix = escapeHtml(k.key_prefix || '');
        const name = escapeHtml(k.name || '-');
        const nameTitle = escapeHtml(k.name || '');
        const isActive = Boolean(k.is_active);
        const statusBadge = isActive
          ? '<span class="text-green-400">Enabled</span>'
          : '<span class="text-gray-400">Disabled</span>';
        const nextActive = isActive ? 'false' : 'true';
        const toggleLabel = isActive ? 'Disable' : 'Enable';
        const toggleClass = isActive
          ? 'bg-amber-500/20 text-amber-400 hover:bg-amber-500/30'
          : 'bg-emerald-500/20 text-emerald-400 hover:bg-emerald-500/30';
        return `
        <tr class="table-row">
          <td class="py-3 px-3">
            <input type="checkbox" class="key-checkbox" data-key-id="${{k.id}}" onchange="toggleKeySelection(${{k.id}}, this.checked)" ${{selectedKeys.has(k.id) ? 'checked' : ''}} style="cursor: pointer;">
          </td>
          <td class="py-3 px-3 font-mono">${{keyPrefix}}</td>
          <td class="py-3 px-3">
            <span title="${{nameTitle}}" style="display: inline-block; max-width: 120px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; vertical-align: middle;">${{name}}</span>
          </td>
          <td class="py-3 px-3">${{statusBadge}}</td>
          <td class="py-3 px-3">${{k.request_count}}</td>
          <td class="py-3 px-3">${{k.last_used ? new Date(k.last_used).toLocaleString() : '-'}}</td>
          <td class="py-3 px-3">${{k.created_at ? new Date(k.created_at).toLocaleString() : '-'}}</td>
          <td class="py-3 px-3">
            <button onclick="setKeyActive(${{k.id}}, ${{nextActive}})" class="text-xs px-2 py-1 rounded ${{toggleClass}} mr-1">${{toggleLabel}}</button>
            <button onclick="deleteKey(${{k.id}})" class="text-xs px-2 py-1 rounded bg-red-500/20 text-red-400 hover:bg-red-500/30">Delete</button>
          </td>
        </tr>
      `;
      }}).join('');
    }}

    function renderKeysPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('keysPagination');
      const info = document.getElementById('keysInfo');
      const pages = document.getElementById('keysPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (keysCurrentPage - 1) * pageSize + 1;
      const end = Math.min(keysCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} items`;

      let html = '';
      if (keysCurrentPage > 1) html += `<button onclick="goKeysPage(${{keysCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= keysCurrentPage - 1 && i <= keysCurrentPage + 1)) {{
          html += `<button onclick="goKeysPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === keysCurrentPage ? 'text-white' : ''}}" style="background: ${{i === keysCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === keysCurrentPage - 2 || i === keysCurrentPage + 2) {{
          html += '<span class="px-2">...</span>';
        }}
      }}

      if (keysCurrentPage < totalPages) html += `<button onclick="goKeysPage(${{keysCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    function toggleKeySelection(keyId, checked) {{
      if (checked) {{
        selectedKeys.add(keyId);
      }} else {{
        selectedKeys.delete(keyId);
      }}
      updateBatchDeleteUI();
      updateSelectAllCheckbox();
    }}

    function toggleSelectAllKeys() {{
      const selectAll = document.getElementById('selectAllKeys');
      const checkboxes = document.querySelectorAll('.key-checkbox');
      checkboxes.forEach(cb => {{
        const keyId = parseInt(cb.dataset.keyId);
        if (selectAll.checked) {{
          selectedKeys.add(keyId);
          cb.checked = true;
        }} else {{
          selectedKeys.delete(keyId);
          cb.checked = false;
        }}
      }});
      updateBatchDeleteUI();
    }}

    function updateSelectAllCheckbox() {{
      const selectAll = document.getElementById('selectAllKeys');
      const checkboxes = document.querySelectorAll('.key-checkbox');
      if (checkboxes.length === 0) {{
        selectAll.checked = false;
        selectAll.indeterminate = false;
        return;
      }}
      const allChecked = Array.from(checkboxes).every(cb => cb.checked);
      const someChecked = Array.from(checkboxes).some(cb => cb.checked);
      selectAll.checked = allChecked;
      selectAll.indeterminate = someChecked && !allChecked;
    }}

    function updateBatchDeleteUI() {{
      const count = selectedKeys.size;
      const btn = document.getElementById('batchDeleteKeysBtn');
      const enableBtn = document.getElementById('batchEnableKeysBtn');
      const disableBtn = document.getElementById('batchDisableKeysBtn');
      const countSpan = document.getElementById('selectedKeysCount');
      if (count > 0) {{
        btn.style.display = 'inline-block';
        if (enableBtn) enableBtn.style.display = 'inline-block';
        if (disableBtn) disableBtn.style.display = 'inline-block';
        countSpan.style.display = 'inline';
        countSpan.textContent = `Selected ${{count}} items`;
      }} else {{
        btn.style.display = 'none';
        if (enableBtn) enableBtn.style.display = 'none';
        if (disableBtn) disableBtn.style.display = 'none';
        countSpan.style.display = 'none';
      }}
    }}

    async function setKeyActive(keyId, isActive) {{
      const fd = new FormData();
      fd.append('is_active', isActive ? 'true' : 'false');
      try {{
        await fetchJson('/user/api/keys/' + keyId, {{ method: 'PUT', body: fd }});
        loadKeys();
        loadProfile();
      }} catch (e) {{
        showConfirmModal({{
          title: 'Failed',
          message: e.error || e.message || 'Update failed, please try again later.',
          icon: '❌',
          confirmText: 'OK',
          danger: false
        }});
      }}
    }}

    async function batchSetKeysActive(isActive) {{
      if (selectedKeys.size === 0) return;
      const actionLabel = isActive ? 'Enable' : 'Disable';
      const confirmed = await showConfirmModal({{
        title: `Batch ${{actionLabel}} API keys`,
        message: `Are you sure you want to ${{actionLabel.toLowerCase()}} the selected ${{selectedKeys.size}} API keys?`,
        icon: isActive ? '✅' : '⏸️',
        confirmText: actionLabel,
        danger: !isActive
      }});
      if (!confirmed) return;

      const promises = Array.from(selectedKeys).map(keyId => {{
        const fd = new FormData();
        fd.append('is_active', isActive ? 'true' : 'false');
        return fetch('/user/api/keys/' + keyId, {{ method: 'PUT', body: fd }});
      }});
      await Promise.all(promises);
      selectedKeys.clear();
      loadKeys();
      loadProfile();
    }}

    async function batchDeleteKeys() {{
      if (selectedKeys.size === 0) return;
      const confirmed = await showConfirmModal({{
        title: 'Batch delete API keys',
        message: `Are you sure you want to delete the selected ${{selectedKeys.size}} API keys? All applications using these keys will lose access.`,
        icon: '🗑️',
        confirmText: 'Confirm delete',
        danger: true
      }});
      if (!confirmed) return;

      const promises = Array.from(selectedKeys).map(keyId =>
        fetch('/user/api/keys/' + keyId, {{ method: 'DELETE' }})
      );
      await Promise.all(promises);
      selectedKeys.clear();
      loadKeys();
      loadProfile();
    }}

    function showDonateModal() {{
      document.getElementById('donateModal').style.display = 'flex';
      if (SELF_USE_MODE) setDonateMode('private');
    }}

    function hideDonateModal() {{
      document.getElementById('donateModal').style.display = 'none';
      setDonateMode('private');
      document.getElementById('donateTokens').value = '';
      document.getElementById('donateFile').value = '';
      document.getElementById('donateAnonymous').checked = false;
    }}

    function setDonateMode(mode) {{
      if (SELF_USE_MODE && mode === 'public') mode = 'private';
      const privateBtn = document.getElementById('donateMode-private');
      const publicBtn = document.getElementById('donateMode-public');
      const anonOption = document.getElementById('anonymousOption');

      if (mode === 'private') {{
        privateBtn.classList.add('active');
        if (publicBtn) publicBtn.classList.remove('active');
        anonOption.style.display = 'none';
      }} else {{
        privateBtn.classList.remove('active');
        if (publicBtn) publicBtn.classList.add('active');
        anonOption.style.display = 'block';
      }}
      document.getElementById('donateVisibility').value = mode;
    }}

    function showKeyModal(key, usePublicPool) {{
      document.getElementById('generatedKey').textContent = key;
      document.getElementById('copyStatus').style.display = 'none';
      const infoEl = document.getElementById('tokenSourceInfo');
      if (usePublicPool && !SELF_USE_MODE) {{
        infoEl.innerHTML = '💡 <strong>Tip:</strong> You have not added any tokens yet. This key will use the public token pool. Adding your own tokens can provide more stable service.';
        infoEl.style.display = 'block';
        infoEl.style.background = 'rgba(245, 158, 11, 0.15)';
        infoEl.style.color = '#f59e0b';
      }} else {{
        infoEl.innerHTML = '✅ <strong>Tip:</strong> This key will preferentially use the private tokens you have added.';
        infoEl.style.display = 'block';
        infoEl.style.background = 'rgba(34, 197, 94, 0.15)';
        infoEl.style.color = '#22c55e';
      }}
      document.getElementById('keyModal').style.display = 'flex';
    }}

    function hideKeyModal() {{ document.getElementById('keyModal').style.display = 'none'; }}

    async function copyKey() {{
      const key = document.getElementById('generatedKey').textContent;
      try {{
        await navigator.clipboard.writeText(key);
        document.getElementById('copyStatus').style.display = 'block';
      }} catch (e) {{
        const range = document.createRange();
        range.selectNode(document.getElementById('generatedKey'));
        window.getSelection().removeAllRanges();
        window.getSelection().addRange(range);
        document.execCommand('copy');
        document.getElementById('copyStatus').style.display = 'block';
      }}
    }}

    async function submitTokens() {{
      // Get input
      const tokensText = document.getElementById('donateTokens').value.trim();
      const fileInput = document.getElementById('donateFile');
      const file = fileInput?.files?.[0] || null;

      // Validate at least one input
      if (!tokensText && !file) {{
        return showConfirmModal({{
          title: 'Tip',
          message: 'Please paste tokens or upload a JSON file.',
          icon: '💡',
          confirmText: 'OK',
          danger: false
        }});
      }}

      // Get settings
      const visibility = document.getElementById('donateVisibility').value;
      if (SELF_USE_MODE && visibility === 'public') {{
        return showConfirmModal({{
          title: 'Tip',
          message: 'Public tokens are not allowed in self-use mode. Please choose private use.',
          icon: '🔒',
          confirmText: 'OK',
          danger: false
        }});
      }}
      const anonymous = document.getElementById('donateAnonymous').checked;

      // Build request
      const fd = new FormData();
      if (file) {{
        fd.append('file', file);
      }} else {{
        fd.append('tokens_text', tokensText);
      }}
      fd.append('visibility', visibility);
      if (visibility === 'public' && anonymous) fd.append('anonymous', 'true');

      // Submit
      try {{
        const r = await fetch('/user/api/tokens/import', {{ method: 'POST', body: fd }});
        const d = await r.json();
        if (r.ok && d.success) {{
          await showConfirmModal({{
            title: 'Import complete',
            message: d.message || 'Import successful.',
            icon: '🎉',
            confirmText: 'OK',
            danger: false
          }});
          hideDonateModal();
          loadTokens();
          loadProfile();
        }} else {{
          showConfirmModal({{
            title: 'Import failed',
            message: d.error || d.message || 'Import failed.',
            icon: '❌',
            confirmText: 'OK',
            danger: false
          }});
        }}
      }} catch (e) {{
        showConfirmModal({{
          title: 'Error',
          message: 'Request failed, please try again later.',
          icon: '❌',
          confirmText: 'OK',
          danger: false
        }});
      }}
    }}

    async function toggleVisibility(tokenId, newVisibility) {{
      if (SELF_USE_MODE && newVisibility === 'public') {{
        await showConfirmModal({{
          title: 'Self-use mode',
          message: 'In self-use mode, tokens cannot be set to public.',
          icon: '🔒',
          confirmText: 'OK',
          danger: false
        }});
        return;
      }}
      const confirmed = await showConfirmModal({{
        title: 'Change visibility',
        message: `Are you sure you want to change this token to be ${{newVisibility === 'public' ? 'public' : 'private'}}?${{newVisibility === 'public' ? '\\nIf set to public, it will join the public pool and be available to all users.' : ''}}`,
        icon: '🔄',
        confirmText: 'Confirm change',
        danger: false
      }});
      if (!confirmed) return;
      const fd = new FormData();
      fd.append('visibility', newVisibility);
      await fetch('/user/api/tokens/' + tokenId, {{ method: 'PUT', body: fd }});
      loadTokens();
      loadProfile();
    }}

    async function deleteToken(tokenId) {{
      const confirmed = await showConfirmModal({{
        title: 'Delete token',
        message: 'Are you sure you want to delete this token? This action cannot be undone.',
        icon: '🗑️',
        confirmText: 'Confirm delete',
        danger: true
      }});
      if (!confirmed) return;
      await fetch('/user/api/tokens/' + tokenId, {{ method: 'DELETE' }});
      loadTokens();
      loadProfile();
    }}

    async function generateKey() {{
      // Check if limit is reached
      if (allKeys.length >= 10) {{
        showConfirmModal({{
          title: 'Limit reached',
          message: 'Each account can create up to 10 API keys.\\nPlease delete unused keys and try again.',
          icon: '⚠️',
          confirmText: 'OK',
          danger: false
        }});
        return;
      }}

      // If the user has no tokens, show a notice first
      if (!userHasTokens) {{
        if (SELF_USE_MODE) {{
          await showConfirmModal({{
            title: 'Tip',
            message: 'In self-use mode you must add private tokens before generating an API key.',
            icon: '🔒',
            confirmText: 'OK',
            danger: false
          }});
          return;
        }}
        const proceed = await showConfirmModal({{
          title: 'Tip',
          message: 'You have not added any tokens. The generated API key will use the public token pool and may be subject to quota limits.\\n\\nAdding your own tokens is recommended for a better experience.\\n\\nDo you want to continue?',
          icon: '💡',
          confirmText: 'Generate anyway',
          danger: false
        }});
        if (!proceed) return;
      }}

      // Show dialog for entering a name
      const name = await showKeyNameModal('');
      if (name === null) return; // User cancelled

      const fd = new FormData();
      fd.append('name', name);
      try {{
        const r = await fetch('/user/api/keys', {{ method: 'POST', body: fd }});
        const d = await r.json();
        if (d.success) {{
          showKeyModal(d.key, d.uses_public_pool);
          loadKeys();
          loadProfile();
        }} else {{
          showConfirmModal({{ title: 'Failed', message: d.error || d.message || 'Generation failed.', icon: '❌', confirmText: 'OK', danger: false }});
        }}
      }} catch (e) {{
        showConfirmModal({{ title: 'Error', message: 'Request failed, please try again later.', icon: '❌', confirmText: 'OK', danger: false }});
      }}
    }}

    async function deleteKey(keyId) {{
      const confirmed = await showConfirmModal({{
        title: 'Delete API key',
        message: 'Are you sure you want to delete this API key? All applications using this key will lose access.',
        icon: '🗑️',
        confirmText: 'Confirm delete',
        danger: true
      }});
      if (!confirmed) return;
      await fetch('/user/api/keys/' + keyId, {{ method: 'DELETE' }});
      loadKeys();
      loadProfile();
    }}

    // Public token pool state
    let allPublicTokens = [];
    let publicTokenCurrentPage = 1;
    let publicTokenSortField = 'success_rate';
    let publicTokenSortAsc = false;

    function showTokenSubTab(tab) {{
      const mineBtn = document.getElementById('subtab-mine');
      const publicBtn = document.getElementById('subtab-public');
      const minePanel = document.getElementById('subtab-panel-mine');
      const publicPanel = document.getElementById('subtab-panel-public');

      if (tab === 'mine') {{
        mineBtn.classList.add('active');
        if (publicBtn) publicBtn.classList.remove('active');
        minePanel.style.display = 'block';
        if (publicPanel) publicPanel.style.display = 'none';
      }} else {{
        if (SELF_USE_MODE || !publicBtn || !publicPanel) return;
        mineBtn.classList.remove('active');
        publicBtn.classList.add('active');
        minePanel.style.display = 'none';
        publicPanel.style.display = 'block';
        if (allPublicTokens.length === 0) loadPublicTokens();
      }}
    }}

    async function loadPublicTokens() {{
      try {{
        if (SELF_USE_MODE) return;
        const r = await fetch('/api/public-tokens');
        if (!r.ok) {{
          const tb = document.getElementById('publicTokenTable');
          if (tb) {{
            tb.innerHTML = '<tr><td colspan="6" class="py-6 text-center" style="color: var(--text-muted);">The public token pool is not available in self-use mode.</td></tr>';
          }}
          return;
        }}
        const d = await r.json();
        allPublicTokens = (d.tokens || []).map(t => ({{
          ...t,
          use_count: (t.success_count || 0) + (t.fail_count || 0)
        }}));
        document.getElementById('publicPoolCount').textContent = d.count || 0;
        if (allPublicTokens.length > 0) {{
          const avgRate = allPublicTokens.reduce((sum, t) => sum + (normalizeSuccessRate(t.success_rate) ?? 0), 0) / allPublicTokens.length;
          document.getElementById('publicPoolAvgRate').textContent = formatSuccessRate(avgRate, 1);
        }} else {{
          document.getElementById('publicPoolAvgRate').textContent = '-';
        }}
        publicTokenCurrentPage = 1;
        filterPublicTokens();
      }} catch (e) {{ console.error(e); }}
    }}

    function filterPublicTokens() {{
      const search = document.getElementById('publicTokenSearch').value.toLowerCase();
      const pageSize = parseInt(document.getElementById('publicTokenPageSize').value);

      let filtered = allPublicTokens.filter(t =>
        (t.username || '').toLowerCase().includes(search)
      );

      filtered.sort((a, b) => {{
        let va = a[publicTokenSortField], vb = b[publicTokenSortField];
        if (publicTokenSortField === 'last_used') {{
          va = va ? new Date(va).getTime() : 0;
          vb = vb ? new Date(vb).getTime() : 0;
        }}
        if (va < vb) return publicTokenSortAsc ? -1 : 1;
        if (va > vb) return publicTokenSortAsc ? 1 : -1;
        return 0;
      }});

      const totalPages = Math.ceil(filtered.length / pageSize) || 1;
      if (publicTokenCurrentPage > totalPages) publicTokenCurrentPage = totalPages;
      const start = (publicTokenCurrentPage - 1) * pageSize;
      const paged = filtered.slice(start, start + pageSize);

      renderPublicTokenTable(paged);
      renderPublicTokenPagination(filtered.length, pageSize, totalPages);
    }}

    function sortPublicTokens(field) {{
      if (publicTokenSortField === field) {{
        publicTokenSortAsc = !publicTokenSortAsc;
      }} else {{
        publicTokenSortField = field;
        publicTokenSortAsc = false;
      }}
      filterPublicTokens();
    }}

    function goPublicTokensPage(page) {{
      publicTokenCurrentPage = page;
      filterPublicTokens();
    }}

    function renderPublicTokenTable(tokens) {{
      const tb = document.getElementById('publicTokenTable');
      if (!tokens.length) {{
        tb.innerHTML = `<tr><td colspan="6" class="py-8 text-center" style="color: var(--text-muted);"><div class="mb-3">No public tokens yet. Contributions are welcome!</div><button type="button" onclick="showTokenSubTab('mine'); showDonateModal();" class="text-sm px-3 py-1.5 rounded-lg" style="background: var(--bg-input); border: 1px solid var(--border);">Add tokens</button></td></tr>`;
        return;
      }}
      tb.innerHTML = tokens.map((t, i) => {{
        const username = escapeHtml(t.username || 'Anonymous');
        const rate = normalizeSuccessRate(t.success_rate) ?? 0;
        const rateClass = rate >= 80 ? 'text-green-400' : rate >= 50 ? 'text-yellow-400' : 'text-red-400';
        return `
        <tr class="table-row">
          <td class="py-3 px-3">${{(publicTokenCurrentPage - 1) * parseInt(document.getElementById('publicTokenPageSize').value) + i + 1}}</td>
          <td class="py-3 px-3">${{username}}</td>
          <td class="py-3 px-3">${{renderTokenStatus(t.status)}}</td>
          <td class="py-3 px-3"><span class="${{rateClass}}">${{formatSuccessRate(rate, 1)}}</span></td>
          <td class="py-3 px-3">${{t.use_count || 0}}</td>
          <td class="py-3 px-3">${{t.last_used ? new Date(t.last_used).toLocaleString() : '-'}}</td>
        </tr>
      `;
      }}).join('');
    }}

    function renderPublicTokenPagination(total, pageSize, totalPages) {{
      const pagination = document.getElementById('publicTokenPagination');
      const info = document.getElementById('publicTokenInfo');
      const pages = document.getElementById('publicTokenPages');

      if (total === 0) {{
        pagination.style.display = 'none';
        return;
      }}

      pagination.style.display = 'flex';
      const start = (publicTokenCurrentPage - 1) * pageSize + 1;
      const end = Math.min(publicTokenCurrentPage * pageSize, total);
      info.textContent = `Showing ${{start}}-${{end}} of ${{total}} items`;

      let html = '';
      if (publicTokenCurrentPage > 1) html += `<button onclick="goPublicTokensPage(${{publicTokenCurrentPage - 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Previous</button>`;

      for (let i = 1; i <= totalPages; i++) {{
        if (i === 1 || i === totalPages || (i >= publicTokenCurrentPage - 1 && i <= publicTokenCurrentPage + 1)) {{
          html += `<button onclick="goPublicTokensPage(${{i}})" class="px-3 py-1 rounded text-sm ${{i === publicTokenCurrentPage ? 'text-white' : ''}}" style="background: ${{i === publicTokenCurrentPage ? 'var(--primary)' : 'var(--bg-input)'}};">${{i}}</button>`;
        }} else if (i === publicTokenCurrentPage - 2 || i === publicTokenCurrentPage + 2) {{
          html += '<span class="px-2">...</span>';
        }}
      }}

      if (publicTokenCurrentPage < totalPages) html += `<button onclick="goPublicTokensPage(${{publicTokenCurrentPage + 1}})" class="px-3 py-1 rounded text-sm" style="background: var(--bg-input);">Next</button>`;
      pages.innerHTML = html;
    }}

    applySelfUseMode();
    showTab('tokens');
    showTokenSubTab('mine');
    setGreeting();
    const keyNameInput = document.getElementById('keyNameInput');
    keyNameInput.addEventListener('keydown', (e) => {{
      if (e.key === 'Enter') handleKeyName(true);
      if (e.key === 'Escape') handleKeyName(false);
    }});
    loadProfile();
    loadTokens();
    loadKeys();
  </script>
</body>
</html>'''

    # Unescape doubled braces from the original f-string so JS/CSS renders correctly.
    page_template = page_template.replace("{{", "{").replace("}}", "}")
    replacements = {
        "__COMMON_HEAD__": _render_common_head(),
        "__BODY_SELF_USE_ATTR__": body_self_use_attr,
        "__COMMON_NAV__": COMMON_NAV,
        "__AVATAR_HTML__": avatar_html,
        "__DISPLAY_NAME__": display_name,
        "__USER_INFO_HTML__": user_info_html,
        "__COMMON_FOOTER__": COMMON_FOOTER,
        "__SELF_USE_MODE__": str(self_use_enabled).lower(),
    }
    for placeholder, value in replacements.items():
        page_template = page_template.replace(placeholder, value)
    return page_template


def render_tokens_page(user=None) -> str:
    """Render the public token pool page."""
    from kiro_gateway.metrics import metrics

    self_use_enabled = metrics.is_self_use_enabled()
    body_self_use_attr = "true" if self_use_enabled else "false"
    login_section = '<a href="/user" class="btn-primary">User center</a>' if user else '<a href="/login" class="btn-primary">Log in to add</a>'
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}</head>
<body data-self-use="{body_self_use_attr}">
  {COMMON_NAV}
  <main class="max-w-4xl mx-auto px-4 py-8">
    <div class="card mb-6 self-use-only">
      <div class="flex items-start gap-3">
        <div class="text-2xl">🔒</div>
        <div>
          <h2 class="font-bold">Self-use mode enabled</h2>
          <p class="text-sm mt-1" style="color: var(--text-muted);">The public token pool is temporarily unavailable. Please use private tokens.</p>
        </div>
      </div>
    </div>
    <div class="text-center mb-8 public-only">
      <h1 class="text-3xl font-bold mb-2">🌐 Public token pool</h1>
      <p style="color: var(--text-muted);">Refresh tokens contributed by the community and shared by all users.</p>
    </div>
    <div class="grid grid-cols-2 gap-4 mb-8 public-only">
      <div class="card text-center">
        <div class="text-4xl font-bold text-green-400" id="poolCount">-</div>
        <div style="color: var(--text-muted);">Available tokens</div>
      </div>
      <div class="card text-center">
        <div class="text-4xl font-bold text-indigo-400" id="avgRate">-</div>
        <div style="color: var(--text-muted);">Average success rate</div>
      </div>
    </div>
    <div class="card mb-6 public-only">
      <div class="flex items-center justify-between mb-4">
        <h2 class="text-lg font-bold">Token list</h2>
        {login_section}
      </div>
      <div class="table-responsive">
        <table class="w-full data-table">
          <thead>
            <tr style="border-bottom: 1px solid var(--border);">
              <th class="text-left py-3 px-3">#</th>
              <th class="text-left py-3 px-3">Contributor</th>
              <th class="text-left py-3 px-3">Success rate</th>
              <th class="text-left py-3 px-3">Last used</th>
            </tr>
          </thead>
          <tbody id="poolTable"></tbody>
        </table>
      </div>
    </div>
    <div class="card public-only">
      <h3 class="font-bold mb-3">💡 How to use</h3>
      <ol class="list-decimal list-inside space-y-2" style="color: var(--text-muted);">
        <li>Log in to this site via LinuxDo or GitHub.</li>
        <li>Add your refresh token in the user center.</li>
        <li>Select "Public" to join the public pool.</li>
        <li>Generate an API key (sk-xxx format).</li>
        <li>Use the API key to call this site&apos;s APIs.</li>
      </ol>
    </div>
  </main>
  {COMMON_FOOTER}
  <script>
    const SELF_USE_MODE = {str(self_use_enabled).lower()};
    function normalizeSuccessRate(rate) {{
      const value = Number(rate);
      if (!Number.isFinite(value)) return null;
      return value <= 1 ? value * 100 : value;
    }}
    function formatSuccessRate(rate, digits = 1) {{
      const percent = normalizeSuccessRate(rate);
      if (percent === null) return '-';
      return percent.toFixed(digits) + '%';
    }}
    async function loadPool() {{
      try {{
        if (SELF_USE_MODE) return;
        const r = await fetch('/api/public-tokens');
        if (!r.ok) {{
          const tb = document.getElementById('poolTable');
          if (tb) {{
            tb.innerHTML = '<tr><td colspan="4" class="py-6 text-center" style="color: var(--text-muted);">The public token pool is not available in self-use mode.</td></tr>';
          }}
          return;
        }}
        const d = await r.json();
        document.getElementById('poolCount').textContent = d.count || 0;
        const tokens = d.tokens || [];
        if (tokens.length > 0) {{
          const avgRate = tokens.reduce((sum, t) => sum + (normalizeSuccessRate(t.success_rate) ?? 0), 0) / tokens.length;
          document.getElementById('avgRate').textContent = avgRate.toFixed(1) + '%';
        }} else {{ document.getElementById('avgRate').textContent = '-'; }}
        const tb = document.getElementById('poolTable');
        if (!tokens.length) {{
          tb.innerHTML = '<tr><td colspan="4" class="py-6 text-center" style="color: var(--text-muted);">No public tokens yet.</td></tr>';
          return;
        }}
        tb.innerHTML = tokens.map((t, i) => {{
          const username = escapeHtml(t.username || 'Anonymous');
          const rate = normalizeSuccessRate(t.success_rate) ?? 0;
          const rateClass = rate >= 80 ? 'text-green-400' : rate >= 50 ? 'text-yellow-400' : 'text-red-400';
          return `
          <tr style="border-bottom: 1px solid var(--border);">
            <td class="py-3 px-3">${{i + 1}}</td>
            <td class="py-3 px-3">${{username}}</td>
            <td class="py-3 px-3"><span class="${{rateClass}}">${{formatSuccessRate(rate, 1)}}</span></td>
            <td class="py-3 px-3" style="color: var(--text-muted);">${{t.last_used ? new Date(t.last_used).toLocaleString() : '-'}}</td>
          </tr>
        `;
        }}).join('');
      }} catch (e) {{ console.error(e); }}
    }}
    loadPool();
    setInterval(loadPool, 30000);
  </script>
</body>
</html>'''


def render_login_page() -> str:
    """Render the login selection page with multiple OAuth2 providers."""
    from kiro_gateway.metrics import metrics
    from kiro_gateway.config import OAUTH_CLIENT_ID, GITHUB_CLIENT_ID

    self_use_enabled = metrics.is_self_use_enabled()
    body_self_use_attr = "true" if self_use_enabled else "false"

    # Check which login methods are configured
    linuxdo_enabled = bool(OAUTH_CLIENT_ID)
    github_enabled = bool(GITHUB_CLIENT_ID)

    # Generate login buttons HTML
    login_buttons = ""
    if linuxdo_enabled:
        login_buttons += '''
          <a href="/oauth2/login" class="btn-login btn-linuxdo">
            <img src="https://linux.do/uploads/default/optimized/4X/c/c/d/ccd8c210609d498cbeb3d5201d4c259348447562_2_32x32.png" width="24" height="24" alt="LinuxDo" style="border-radius: 6px; background: white; padding: 2px;">
            <span>Sign in with LinuxDo</span>
          </a>
        '''

    if github_enabled:
        login_buttons += '''
          <a href="/oauth2/github/login" class="btn-login btn-github">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
            <span>Sign in with GitHub</span>
          </a>
        '''

    # If no login methods are configured, show a notice
    if not login_buttons:
        login_buttons = '''
          <div class="p-6 rounded-lg text-center" style="background: rgba(245, 158, 11, 0.12); border: 1px solid rgba(245, 158, 11, 0.35);">
            <div class="text-3xl mb-3">⚠️</div>
            <p class="font-medium mb-2" style="color: #d97706;">OAuth2 login is not configured.</p>
            <p class="text-sm" style="color: var(--text-muted);">Please configure LinuxDo or GitHub OAuth2 credentials in the .env file.</p>
            <div class="mt-4 text-xs" style="color: var(--text-muted);">
              See the docs: <a href="/docs" class="text-indigo-400 hover:underline">Configuration guide</a>
            </div>
          </div>
        '''

    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}
  <style>
    .login-card {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 1.5rem;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
    }}
    .btn-login {{
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      width: 100%;
      padding: 14px 24px;
      border-radius: 12px;
      font-weight: 600;
      font-size: 1rem;
      transition: all 0.3s ease;
      text-decoration: none;
    }}
    .btn-login:hover {{ transform: translateY(-2px); box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.2); }}
    .btn-linuxdo {{ background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); color: white; }}
    .btn-linuxdo:hover {{ background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%); }}
    .btn-github {{ background: #24292f; color: white; }}
    .btn-github:hover {{ background: #1b1f23; }}
    .logo-bounce {{ animation: bounce 2s infinite; }}
    @keyframes bounce {{
      0%, 100% {{ transform: translateY(0); }}
      50% {{ transform: translateY(-10px); }}
    }}
  </style>
</head>
<body data-self-use="{body_self_use_attr}">
  {COMMON_NAV}

  <main class="flex-1 flex items-center justify-center py-12 px-4" style="min-height: calc(100vh - 200px);">
    <div class="w-full max-w-sm">
      <div class="login-card p-8">
        <div class="text-center mb-8">
          <div class="logo-bounce inline-block text-6xl mb-4">⚡</div>
          <h1 class="text-2xl font-bold mb-2">Welcome to KiroGate</h1>
          <p style="color: var(--text-muted);">Choose a sign-in method to get started.</p>
        </div>
        <div class="self-use-only mb-6 px-4 py-3 rounded-lg text-sm" style="background: rgba(245, 158, 11, 0.12); border: 1px solid rgba(245, 158, 11, 0.35); color: #d97706;">
          Self-use mode is enabled: only already registered users can sign in.
        </div>

        <div class="space-y-4">
          {login_buttons}
        </div>

        <div class="my-8 flex items-center">
          <div class="flex-1 h-px" style="background: var(--border);"></div>
          <span class="px-4 text-sm" style="color: var(--text-muted);">After signing in, you can</span>
          <div class="flex-1 h-px" style="background: var(--border);"></div>
        </div>

        <div class="grid grid-cols-2 gap-4 text-center text-sm">
          <div class="p-3 rounded-xl" style="background: var(--bg-main);">
            <div class="text-2xl mb-1">🎁</div>
            <div style="color: var(--text-muted);">Add tokens</div>
          </div>
          <div class="p-3 rounded-xl" style="background: var(--bg-main);">
            <div class="text-2xl mb-1">🔑</div>
            <div style="color: var(--text-muted);">Generate API keys</div>
          </div>
        </div>
      </div>
    </div>
  </main>

  {COMMON_FOOTER}
</body>
</html>'''


def render_404_page() -> str:
    """Render the 404 Not Found page."""
    common_head = _render_common_head()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>{common_head}</head>
<body>
  {COMMON_NAV}
  <main class="max-w-2xl mx-auto px-4 py-16 text-center">
    <div class="mb-8">
      <div class="text-9xl font-bold" style="background: linear-gradient(135deg, var(--primary) 0%, #ec4899 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">404</div>
    </div>
    <h1 class="text-3xl font-bold mb-4">Page not found</h1>
    <p class="text-lg mb-8" style="color: var(--text-muted);">
      Sorry, the page you are looking for does not exist or has been moved.
    </p>
    <div class="flex flex-col sm:flex-row gap-4 justify-center">
      <a href="/" class="btn-primary inline-flex items-center gap-2">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/>
        </svg>
        Back to home
      </a>
      <a href="/docs" class="inline-flex items-center gap-2 px-6 py-3 rounded-lg font-medium transition-all" style="background: var(--bg-card); border: 1px solid var(--border);">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/>
        </svg>
        View docs
      </a>
    </div>
    <div class="mt-12 p-6 rounded-lg" style="background: var(--bg-card); border: 1px solid var(--border);">
      <h3 class="font-bold mb-3">💡 Helpful links</h3>
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 text-sm">
        <a href="/playground" class="p-3 rounded-lg hover:bg-opacity-80 transition-all" style="background: var(--bg);">🎮 Playground</a>
        <a href="/status" class="p-3 rounded-lg hover:bg-opacity-80 transition-all" style="background: var(--bg);">📊 System status</a>
        <a href="/swagger" class="p-3 rounded-lg hover:bg-opacity-80 transition-all" style="background: var(--bg);">📚 API docs</a>
        <a href="/tokens" class="p-3 rounded-lg hover:bg-opacity-80 transition-all" style="background: var(--bg);">🌐 Token pool</a>
      </div>
    </div>
  </main>
  {COMMON_FOOTER}
</body>
</html>'''
