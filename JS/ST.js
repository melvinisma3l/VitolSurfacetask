/* ============================================================
   ST.js — SurfaceTask · Auth + Onboarding + Nav
   Un solo archivo, sin dependencias externas.
   Funciona en file://, http:// y https://.
   ============================================================ */

(function (w) {
    'use strict';

    /* ── 1. Storage seguro (fallback en memoria si localStorage está bloqueado) ── */
    var _mem = {};
    var SS = {
        get: function (k) { try { return localStorage.getItem(k); } catch (e) { return _mem[k] !== undefined ? _mem[k] : null; } },
        set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { _mem[k] = v; } },
        del: function (k) { try { localStorage.removeItem(k); } catch (e) { delete _mem[k]; } }
    };
    w.SS = SS;

    /* ── 2. goToCheckout helper ── */
    w.goToCheckout = function (id) {
        w.location.href = 'checkout.html' + (id ? '?s=' + id : '');
    };

    /* ── 3. Nav ── */
    w.ST_UpdateNav = function () {
        var el = document.getElementById('nav-auth-btns');
        if (!el) return;
        el.style.cssText = 'display:flex;align-items:center;gap:.5rem';

        var raw = SS.get('st_user');
        if (raw) {
            try {
                var u = JSON.parse(raw);
                var first = (u.name || u.email).split(' ')[0];
                var ini = first.charAt(0).toUpperCase();
                el.innerHTML =
                    '<a href="perfil.html" class="st-nav-user" title="Mi perfil">' +
                    '<span class="st-nav-avatar">' + ini + '</span>' +
                    '<span class="st-nav-name">' + first + '</span></a>' +
                    '<button onclick="goToCheckout()" class="st-nav-btn-order">Ordenar</button>' +
                    '<button onclick="ST_Logout()" class="st-nav-btn-out" title="Cerrar sesión">Salir</button>';
            } catch (e) { SS.del('st_user'); ST_UpdateNav(); }
        } else {
            el.innerHTML =
                '<button onclick="ST_OpenAuth(\'login\')" class="st-nav-btn-login">Entrar</button>' +
                '<button onclick="ST_OpenAuth(\'register\')" class="st-nav-btn-register">Registrarse</button>';
        }
    };

    /* ── 4. Auth modal ── */
    w.ST_OpenAuth = function (tab) {
        var m = document.getElementById('st-auth-modal');
        if (!m) return;
        m.removeAttribute('hidden');
        m.style.display = 'flex';
        document.body.style.overflow = 'hidden';
        ST_Tab(tab || 'login');
        _clearMsgs();
    };

    w.ST_CloseAuth = function () {
        var m = document.getElementById('st-auth-modal');
        if (!m) return;
        m.style.opacity = '0';
        setTimeout(function () {
            m.style.display = 'none';
            m.style.opacity = '';
            document.body.style.overflow = '';
            ST_UpdateNav();
        }, 260);
    };

    w.ST_Tab = function (t) {
        ['login', 'register'].forEach(function (x) {
            var tab = document.getElementById('at-' + x);
            var panel = document.getElementById('ap-' + x);
            if (tab) tab.classList.toggle('on', x === t);
            if (panel) panel.classList.toggle('on', x === t);
        });
        _clearMsgs();
    };

    w.ST_Login = function () {
        _clearMsgs();
        var em = _v('li-em'), pw = _v('li-pw');
        if (!em || !pw) { _err('Completa todos los campos.'); return; }
        if (!_validEmail(em)) { _err('Correo inválido.'); return; }
        var btn = document.getElementById('li-btn');
        _loading(btn, 'Verificando...');
        setTimeout(function () {
            var users = JSON.parse(SS.get('st_users') || '[]');
            var found = users.find(function (u) { return u.email === em && u.pass === btoa(pw); });
            _done(btn, 'Entrar →');
            if (!found) { _err('Correo o contraseña incorrectos.'); return; }
            SS.set('st_user', JSON.stringify({ name: found.name, email: found.email }));
            _ok('¡Bienvenido de nuevo, ' + found.name.split(' ')[0] + '! 🎉');
            setTimeout(ST_CloseAuth, 1400);
        }, 800);
    };

    w.ST_Register = function () {
        _clearMsgs();
        var nm = _v('rg-nm'), em = _v('rg-em'), pw = _v('rg-pw'), c = _v('rg-c');
        if (!nm || !em || !pw || !c) { _err('Completa todos los campos.'); return; }
        if (!_validEmail(em)) { _err('Correo inválido.'); return; }
        if (pw.length < 6) { _err('La contraseña necesita al menos 6 caracteres.'); return; }
        if (pw !== c) { _err('Las contraseñas no coinciden.'); return; }
        var btn = document.getElementById('rg-btn');
        _loading(btn, 'Creando...');
        setTimeout(function () {
            var users = JSON.parse(SS.get('st_users') || '[]');
            if (users.find(function (u) { return u.email === em; })) {
                _done(btn, 'Crear cuenta →');
                _err('Ya existe una cuenta con ese correo.');
                return;
            }
            users.push({ name: nm, email: em, pass: btoa(pw) });
            SS.set('st_users', JSON.stringify(users));
            SS.set('st_user', JSON.stringify({ name: nm, email: em }));
            _done(btn, 'Crear cuenta →');
            _ok('¡Cuenta creada! Bienvenido, ' + nm.split(' ')[0] + ' 🎉');
            setTimeout(ST_CloseAuth, 1600);
        }, 900);
    };

    w.ST_Logout = function () {
        SS.del('st_user');
        /* Si estamos en perfil, redirigir a inicio */
        if (w.location.pathname.indexOf('perfil') !== -1) {
            w.location.href = 'index.html';
        } else {
            ST_UpdateNav();
        }
    };

    /* ── 5. Onboarding ── */
    var _obAnswers = [null, null];

    /* Cierra el modal sin requerir que se complete */
    w.OB_Skip = function () {
        var m = document.getElementById('st-ob-modal');
        if (!m) return;
        m.style.opacity = '0';
        setTimeout(function () { m.style.display = 'none'; m.style.opacity = ''; document.body.style.overflow = ''; }, 300);
    };

    w.OB_Pick = function (slide, btn) {
        _obAnswers[slide] = btn.textContent.trim();
        var container = document.getElementById('ob-s' + slide);
        if (container) container.querySelectorAll('.st-opt').forEach(function (b) { b.classList.remove('sel'); });
        btn.classList.add('sel');
        var next = document.getElementById('ob-n' + slide);
        if (next) next.disabled = false;
    };

    w.OB_Next = function (slide) {
        if (slide === 0) {
            var s0 = document.getElementById('ob-s0'), s1 = document.getElementById('ob-s1');
            var d0 = document.getElementById('ob-d0'), d1 = document.getElementById('ob-d1');
            if (s0) s0.classList.remove('active');
            if (s1) s1.classList.add('active');
            if (d0) d0.style.background = '#9ca3af';
            if (d1) d1.style.background = '#00B4D8';
        } else {
            SS.set('st_ob_done', '1');
            if (_obAnswers[0]) SS.set('st_ob_who', _obAnswers[0]);
            if (_obAnswers[1]) SS.set('st_ob_how', _obAnswers[1]);
            var m = document.getElementById('st-ob-modal');
            if (m) {
                m.style.opacity = '0';
                setTimeout(function () { m.style.display = 'none'; document.body.style.overflow = ''; }, 300);
            }
        }
    };

    /* ── 6. Init on DOMContentLoaded ── */
    document.addEventListener('DOMContentLoaded', function () {
        ST_UpdateNav();

        /* Onboarding: solo primera visita */
        if (!SS.get('st_ob_done')) {
            var m = document.getElementById('st-ob-modal');
            if (m) {
                /* Marcamos como visto ANTES de mostrarlo:
                   así la próxima sesión carga libre aunque el
                   usuario no haya terminado el popup. */
                SS.set('st_ob_done', '1');
                m.style.display = 'flex';
                document.body.style.overflow = 'hidden';
            }
        }
    });

    /* ── Privados ── */
    function _v(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }
    function _validEmail(e) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e); }
    function _clearMsgs() {
        ['a-err', 'a-ok'].forEach(function (id) {
            var el = document.getElementById(id);
            if (el) el.style.display = 'none';
        });
    }
    function _err(msg) { var el = document.getElementById('a-err'); if (el) { el.textContent = msg; el.style.display = 'block'; } }
    function _ok(msg) { var el = document.getElementById('a-ok'); if (el) { el.textContent = msg; el.style.display = 'block'; } }
    function _loading(btn, txt) {
        if (!btn) return;
        btn.disabled = true;
        btn.innerHTML = '<span style="display:inline-block;width:13px;height:13px;border:2px solid rgba(255,255,255,.5);border-top-color:#fff;border-radius:50%;animation:st-spin .7s linear infinite;vertical-align:middle;margin-right:6px"></span>' + txt;
    }
    function _done(btn, txt) { if (!btn) return; btn.disabled = false; btn.innerHTML = txt; }

}(window));
