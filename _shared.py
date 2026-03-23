# Shared HTML snippets for all SurfaceTask pages

TAILWIND_CONFIG = '''
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
    tailwind.config = {
        theme: { extend: {
            colors: {
                primary:'#00B4D8', primaryHover:'#0077A8',
                dark:'#1A1A2E', lightCyan:'#E8F8FC',
                textMain:'#5E6472', neutral:'#F4F4F6'
            },
            fontFamily: { space:['"Space Grotesk"','sans-serif'], inter:['"Inter"','sans-serif'] },
            animation: {
                'blob':'blob 10s infinite',
                'text-shimmer':'text-shimmer 3s ease-out infinite alternate',
                'float':'float 6s ease-in-out infinite',
                'float-delayed':'float 6s ease-in-out 3s infinite'
            },
            keyframes: {
                blob:{'0%':{transform:'translate(0,0) scale(1)'},'33%':{transform:'translate(30px,-50px) scale(1.1)'},'66%':{transform:'translate(-20px,20px) scale(0.9)'},'100%':{transform:'translate(0,0) scale(1)'}},
                'text-shimmer':{'0%':{backgroundPosition:'0% 50%'},'100%':{backgroundPosition:'100% 50%'}},
                float:{'0%,100%':{transform:'translateY(0)'},'50%':{transform:'translateY(-15px)'}}
            }
        }}
    }
    </script>'''

SHARED_STYLES = '''
    <style>
    /* ── Auth + Onboarding modal styles ── */
    #st-ob-modal, #st-auth-modal {
        display: none;
        position: fixed; inset: 0; z-index: 9999;
        align-items: center; justify-content: center;
        padding: 1rem;
        background: rgba(26,26,46,.85);
        backdrop-filter: blur(18px);
        transition: opacity .26s;
    }
    .st-modal-card {
        background: #fff; border-radius: 2rem; width: 100%; overflow: hidden;
        box-shadow: 0 30px 80px rgba(0,0,0,.22);
    }
    /* Onboarding */
    .st-ob-slide { display: none; }
    .st-ob-slide.active { display: block; animation: stIn .32s ease; }
    @keyframes stIn { from { opacity:0; transform:translateX(24px) } to { opacity:1; transform:none } }
    .st-opt {
        display: block; width: 100%; text-align: left;
        padding: .75rem 1.1rem; margin-bottom: .5rem;
        border: 2px solid #e5e7eb; border-radius: 1rem;
        background: #fff; font-family: 'Inter',sans-serif;
        font-size: .95rem; color: #1A1A2E; cursor: pointer;
        transition: border-color .15s, background .15s;
    }
    .st-opt:hover { border-color: #00B4D8; background: #E8F8FC; }
    .st-opt.sel  { border-color: #00B4D8; background: #E8F8FC; font-weight: 600; }
    .st-next {
        width: 100%; padding: .85rem; margin-top: .6rem;
        border: none; border-radius: .875rem;
        font-family: 'Inter',sans-serif; font-weight: 600; font-size: 1rem;
        cursor: pointer; transition: background .18s, opacity .18s;
    }
    .st-next:disabled  { background: #d1d5db; color: #9ca3af; cursor: not-allowed; }
    .st-next:not(:disabled) { background: #00B4D8; color: #fff; }
    /* Auth tabs */
    .atab {
        flex: 1; padding: .85rem;
        font-family: 'Space Grotesk',sans-serif; font-weight: 700; font-size: .875rem;
        border: none; border-bottom: 2px solid transparent;
        background: transparent; cursor: pointer;
        transition: color .15s, border-color .15s;
        color: #5E6472;
    }
    .atab.on { color: #1A1A2E; border-bottom-color: #00B4D8; }
    .apanel { display: none; }
    .apanel.on { display: block; }
    /* Auth inputs */
    .ainp {
        width: 100%; border: 1.5px solid #e5e7eb; padding: .8rem 1rem;
        border-radius: .875rem; outline: none; box-sizing: border-box;
        background: #f9fafb; font-family: 'Inter',sans-serif;
        font-size: .9rem; color: #1A1A2E;
        transition: border-color .15s, box-shadow .15s;
    }
    .ainp:focus { border-color: #00B4D8; box-shadow: 0 0 0 3px rgba(0,180,216,.12); background: #fff; }
    .asub {
        width: 100%; padding: .85rem; border: none; border-radius: .875rem;
        font-family: 'Inter',sans-serif; font-weight: 600; font-size: .95rem;
        color: #fff; background: #1A1A2E; cursor: pointer;
        transition: background .18s, transform .15s;
    }
    .asub:hover   { background: #00B4D8; transform: translateY(-1px); }
    .asub:disabled { background: #9ca3af; cursor: not-allowed; transform: none; }
    /* Nav buttons */
    .st-nav-user {
        display: flex; align-items: center; gap: .45rem;
        text-decoration: none; padding: .3rem .75rem;
        border: 1px solid rgba(255,255,255,.2); border-radius: 50px;
        font-family: 'Inter',sans-serif; font-size: .85rem; color: rgba(255,255,255,.85);
        transition: background .15s;
    }
    .st-nav-user:hover { background: rgba(255,255,255,.1); }
    .st-nav-avatar {
        width: 26px; height: 26px; border-radius: 50%;
        background: #00B4D8; color: #fff;
        display: flex; align-items: center; justify-content: center;
        font-weight: 700; font-size: .7rem;
    }
    .st-nav-btn-order {
        padding: .45rem 1.1rem; border-radius: 50px; border: none;
        background: #00B4D8; color: #fff;
        font-family: 'Inter',sans-serif; font-weight: 600; font-size: .85rem;
        cursor: pointer; transition: background .15s;
    }
    .st-nav-btn-order:hover { background: #0077A8; }
    .st-nav-btn-out {
        padding: .4rem .75rem; border-radius: 50px;
        border: 1px solid rgba(255,255,255,.15); background: transparent;
        color: rgba(255,255,255,.5); font-family: 'Inter',sans-serif;
        font-size: .8rem; cursor: pointer; transition: color .15s;
    }
    .st-nav-btn-out:hover { color: #fff; }
    .st-nav-btn-login {
        padding: .45rem 1rem; border-radius: .75rem;
        border: 1px solid rgba(255,255,255,.2); background: transparent;
        color: rgba(255,255,255,.8); font-family: 'Inter',sans-serif;
        font-weight: 600; font-size: .875rem; cursor: pointer;
        transition: background .15s, color .15s;
    }
    .st-nav-btn-login:hover { background: rgba(255,255,255,.1); color: #fff; }
    .st-nav-btn-register {
        padding: .45rem 1.2rem; border-radius: 50px; border: none;
        background: #00B4D8; color: #fff;
        font-family: 'Inter',sans-serif; font-weight: 600; font-size: .875rem;
        cursor: pointer; box-shadow: 0 4px 12px rgba(0,180,216,.3);
        transition: background .15s, transform .15s;
    }
    .st-nav-btn-register:hover { background: #0077A8; transform: translateY(-1px); }
    @keyframes st-spin { to { transform: rotate(360deg); } }
    [x-cloak] { display: none !important; }
    </style>'''

MODALS_HTML = '''
<!-- ═══ ONBOARDING MODAL ═══ -->
<div id="st-ob-modal" aria-modal="true" role="dialog" aria-label="Bienvenida">
    <div class="st-modal-card" style="max-width:460px;padding:2.5rem">
        <div style="text-align:center;margin-bottom:1.5rem">
            <img src="../ASSETS/Icon.jpg" alt="" style="width:44px;height:44px;border-radius:.75rem;object-fit:cover;display:inline-block;margin-bottom:.5rem" onerror="this.style.display='none'">
            <h2 style="font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.4rem;color:#1A1A2E;margin:0 0 .6rem">Bienvenido a SurfaceTask</h2>
            <div style="display:flex;gap:.4rem;justify-content:center">
                <span id="ob-d0" style="width:8px;height:8px;border-radius:50%;background:#00B4D8;display:inline-block;transition:background .2s"></span>
                <span id="ob-d1" style="width:8px;height:8px;border-radius:50%;background:#e5e7eb;display:inline-block;transition:background .2s"></span>
            </div>
        </div>
        <div id="ob-s0" class="st-ob-slide active">
            <p style="font-family:'Inter',sans-serif;font-weight:600;font-size:1rem;color:#1A1A2E;margin-bottom:.9rem">¿Quién eres tú?</p>
            <button class="st-opt" onclick="OB_Pick(0,this)">🎓 Estudiante</button>
            <button class="st-opt" onclick="OB_Pick(0,this)">💼 Emprendedor</button>
            <button class="st-opt" onclick="OB_Pick(0,this)">👔 Profesional</button>
            <button class="st-opt" onclick="OB_Pick(0,this)">🎬 Creador de Contenido</button>
            <button id="ob-n0" class="st-next" disabled onclick="OB_Next(0)">Siguiente →</button>
        </div>
        <div id="ob-s1" class="st-ob-slide">
            <p style="font-family:'Inter',sans-serif;font-weight:600;font-size:1rem;color:#1A1A2E;margin-bottom:.9rem">¿Cómo nos encontraste?</p>
            <button class="st-opt" onclick="OB_Pick(1,this)">📸 Instagram</button>
            <button class="st-opt" onclick="OB_Pick(1,this)">🎵 TikTok</button>
            <button class="st-opt" onclick="OB_Pick(1,this)">🔍 Google</button>
            <button class="st-opt" onclick="OB_Pick(1,this)">🤝 Un amigo</button>
            <button class="st-opt" onclick="OB_Pick(1,this)">✨ Otro</button>
            <button id="ob-n1" class="st-next" disabled onclick="OB_Next(1)">Comenzar →</button>
        </div>
    </div>
</div>

<!-- ═══ AUTH MODAL ═══ -->
<div id="st-auth-modal" aria-modal="true" role="dialog" aria-label="Acceso" onclick="if(event.target===this)ST_CloseAuth()">
    <div class="st-modal-card" style="max-width:420px">
        <div style="display:flex;border-bottom:1px solid #f3f4f6">
            <button id="at-login" class="atab on" onclick="ST_Tab('login')">Iniciar sesión</button>
            <button id="at-register" class="atab" onclick="ST_Tab('register')">Crear cuenta</button>
        </div>
        <div style="padding:2rem">
            <div style="text-align:center;margin-bottom:1.4rem;display:flex;align-items:center;justify-content:center;gap:.5rem">
                <img src="../ASSETS/Icon.jpg" alt="" style="width:30px;height:30px;border-radius:.5rem;object-fit:cover" onerror="this.style.display='none'">
                <span style="font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.15rem;color:#1A1A2E">Surface<span style="color:#00B4D8">Task</span></span>
            </div>
            <div id="a-err" style="display:none;background:#fef2f2;border:1px solid #fecaca;border-radius:.75rem;padding:.7rem 1rem;color:#dc2626;font-family:'Inter',sans-serif;font-size:.85rem;margin-bottom:.9rem"></div>
            <div id="a-ok"  style="display:none;background:#f0fdf4;border:1px solid #bbf7d0;border-radius:.75rem;padding:.7rem 1rem;color:#16a34a;font-family:'Inter',sans-serif;font-size:.85rem;margin-bottom:.9rem"></div>

            <!-- LOGIN -->
            <div id="ap-login" class="apanel on">
                <div style="margin-bottom:.9rem">
                    <label style="display:block;font-family:'Inter',sans-serif;font-weight:600;font-size:.82rem;color:#1A1A2E;margin-bottom:.35rem">Correo electrónico</label>
                    <input id="li-em" type="email" placeholder="tu@correo.com" class="ainp">
                </div>
                <div style="margin-bottom:1.1rem">
                    <label style="display:block;font-family:'Inter',sans-serif;font-weight:600;font-size:.82rem;color:#1A1A2E;margin-bottom:.35rem">Contraseña</label>
                    <input id="li-pw" type="password" placeholder="••••••••" class="ainp" onkeydown="if(event.key==='Enter')ST_Login()">
                </div>
                <button id="li-btn" class="asub" onclick="ST_Login()">Entrar →</button>
                <p style="text-align:center;font-family:'Inter',sans-serif;font-size:.8rem;color:#5E6472;margin-top:.8rem">
                    ¿No tienes cuenta?
                    <button onclick="ST_Tab('register')" style="color:#00B4D8;font-weight:600;background:none;border:none;cursor:pointer">Créala gratis</button>
                </p>
            </div>

            <!-- REGISTER -->
            <div id="ap-register" class="apanel">
                <div style="margin-bottom:.8rem">
                    <label style="display:block;font-family:'Inter',sans-serif;font-weight:600;font-size:.82rem;color:#1A1A2E;margin-bottom:.35rem">Nombre completo</label>
                    <input id="rg-nm" type="text" placeholder="Ej. María García" class="ainp">
                </div>
                <div style="margin-bottom:.8rem">
                    <label style="display:block;font-family:'Inter',sans-serif;font-weight:600;font-size:.82rem;color:#1A1A2E;margin-bottom:.35rem">Correo electrónico</label>
                    <input id="rg-em" type="email" placeholder="tu@correo.com" class="ainp">
                </div>
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:.7rem;margin-bottom:1.1rem">
                    <div>
                        <label style="display:block;font-family:'Inter',sans-serif;font-weight:600;font-size:.82rem;color:#1A1A2E;margin-bottom:.35rem">Contraseña</label>
                        <input id="rg-pw" type="password" placeholder="Mín. 6" class="ainp">
                    </div>
                    <div>
                        <label style="display:block;font-family:'Inter',sans-serif;font-weight:600;font-size:.82rem;color:#1A1A2E;margin-bottom:.35rem">Confirmar</label>
                        <input id="rg-c" type="password" placeholder="Repite" class="ainp" onkeydown="if(event.key==='Enter')ST_Register()">
                    </div>
                </div>
                <button id="rg-btn" class="asub" onclick="ST_Register()">Crear cuenta →</button>
                <p style="text-align:center;font-family:'Inter',sans-serif;font-size:.8rem;color:#5E6472;margin-top:.8rem">
                    ¿Ya tienes cuenta?
                    <button onclick="ST_Tab('login')" style="color:#00B4D8;font-weight:600;background:none;border:none;cursor:pointer">Inicia sesión</button>
                </p>
            </div>
        </div>
    </div>
</div>'''

def head(title, desc, extra_styles='', active_page=''):
    return f'''<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="theme-color" content="#1A1A2E">
    <link rel="icon" type="image/jpeg" href="../ASSETS/Icon.jpg">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
    {TAILWIND_CONFIG}
    <script src="../JS/ST.js"></script>
    <link rel="stylesheet" href="../CSS/styles.css">
    {SHARED_STYLES}
    {extra_styles}
</head>'''

def nav(active=''):
    pages = [
        ('index.html', 'Inicio'),
        ('servicios.html', 'Servicios'),
        ('precios.html', 'Precios'),
        ('nosotros.html', 'Nosotros'),
        ('contacto.html', 'Contacto'),
    ]
    links = ''
    for href, label in pages:
        is_active = href == active
        if is_active:
            links += f'<a href="{href}" class="bg-primary hover:bg-primaryHover text-white font-semibold px-5 py-2 rounded-full transition shadow-[0_4px_14px_rgba(0,180,216,.3)]">{label}</a>'
        else:
            links += f'<a href="{href}" class="hover:text-white transition">{label}</a>'

    mobile_links = ''
    for href, label in pages:
        is_active = href == active
        cls = 'text-primary font-bold' if is_active else 'hover:text-white transition'
        mobile_links += f'<a href="{href}" @click="open=false" class="mobile-link block py-3 {cls} border-b border-white/5">{label}</a>'

    return f'''
<!-- ═══ NAV ═══ -->
<nav x-data="{{open:false,scrolled:false}}" @scroll.window="scrolled=(window.pageYOffset>20)"
     :class="scrolled?'bg-dark/90 backdrop-blur-xl border-white/10 shadow-lg py-1':'bg-transparent border-transparent py-4'"
     class="fixed w-full z-50 text-white transition-all duration-300 border-b">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between h-16 items-center">
            <!-- Logo -->
            <a href="index.html" class="flex items-center gap-2 font-space font-bold text-2xl tracking-tight group">
                <img src="../ASSETS/Icon.jpg" alt="SurfaceTask" class="w-8 h-8 rounded-lg object-cover group-hover:scale-110 transition-all duration-300 shadow-[0_0_10px_rgba(0,180,216,.2)]">
                <span>Surface<span class="text-primary">Task</span></span>
            </a>
            <!-- Desktop links -->
            <div class="hidden md:flex items-center space-x-6 font-inter font-medium text-gray-300 text-sm">
                {links}
            </div>
            <!-- Auth buttons (populated by ST.js) -->
            <div id="nav-auth-btns" class="hidden md:flex items-center gap-2"></div>
            <!-- Hamburger -->
            <button @click="open=!open" class="md:hidden text-white p-2 rounded-lg hover:bg-white/10 transition focus:outline-none focus:ring-2 focus:ring-primary" aria-label="Menú">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
            </button>
        </div>
    </div>
    <!-- Mobile menu -->
    <div x-show="open" x-transition x-cloak class="md:hidden bg-dark px-4 pb-5 border-t border-white/10 text-gray-300 font-inter">
        {mobile_links}
        <div class="flex gap-2 pt-3 mt-2 border-t border-white/10">
            <button onclick="ST_OpenAuth('login')" class="flex-1 py-2.5 rounded-xl border border-white/20 text-white text-sm font-semibold bg-transparent cursor-pointer">Entrar</button>
            <button onclick="ST_OpenAuth('register')" class="flex-1 py-2.5 rounded-xl text-white text-sm font-semibold cursor-pointer" style="background:#00B4D8;border:none">Registrarse</button>
        </div>
    </div>
</nav>'''

FOOTER_HTML = '''
<!-- ═══ FOOTER ═══ -->
<footer class="bg-dark text-white/60 py-12 border-t border-white/5">
    <div class="max-w-7xl mx-auto px-4 text-center">
        <a href="index.html" class="inline-flex items-center gap-2 mb-5 group">
            <img src="../ASSETS/Icon.jpg" alt="" class="w-8 h-8 rounded-lg object-cover group-hover:scale-110 transition-all duration-300">
            <span class="font-space font-bold text-xl text-white">Surface<span class="text-primary">Task</span></span>
        </a>
        <div class="flex flex-wrap justify-center gap-6 mb-6 text-sm">
            <a href="servicios.html" class="hover:text-white transition">Servicios</a>
            <a href="precios.html" class="hover:text-white transition">Precios</a>
            <a href="nosotros.html" class="hover:text-white transition">Nosotros</a>
            <a href="contacto.html" class="hover:text-white transition">Contacto</a>
            <a href="opiniones.html" class="hover:text-white transition">Opiniones</a>
            <a href="privacidad.html" class="hover:text-white transition">Privacidad</a>
            <a href="terminos.html" class="hover:text-white transition">Términos</a>
        </div>
        <div class="flex justify-center gap-4 mb-6">
            <a href="https://instagram.com/surfacetask" target="_blank" rel="noopener" class="text-primary hover:text-primaryHover transition inline-flex items-center gap-1 text-sm">
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>
                Instagram
            </a>
            <a href="mailto:contacto@surfacetask.com" class="hover:text-white transition text-sm">contacto@surfacetask.com</a>
        </div>
        <p class="text-xs text-white/30">© 2026 SurfaceTask. Todos los derechos reservados.</p>
    </div>
</footer>'''

ALPINE_SCRIPT = '<script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>'
APP_SCRIPT    = '<script src="../JS/app.js"></script>'

print("Shared snippets loaded.")
