"""Log in with Apple, Google or email (Dec 30, 09:42 "We use Apple pay to register so this is just login ?", picture shown, 09:58 "Ok"). Runs last, after loginhome.py.
usage: python3 loginsso.py in.html out.html
- The start page's Log in box shows Continue with Apple / Google / email (buttons as on the main sign-up); email asks for just the email with the glossy blue button. "New here?" shows the same three with an "I'm 18 or older" tick; email there asks username + email. Replaces the old username form from the start page (openSignup is still used inside the app). Simulated: no real Apple or Google account is used."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* loginsso */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
i = s.index('<button type="button" class="fv-sso ap" data-v="apple">'); e = 'Continue with email</button>'; j = s.index(e, i) + len(e)
B = s[i:j].replace('class="fv-sso', 'class="lsb'); assert B.count('class="lsb') == 3 and '`' not in B and '$' not in B
a = s.index('window.openLogin = function () {'); z = s.index('// ---- option B: every collection open', a); assert z - a < 5000
s = s[:a] + r'''window.openLogin = function () { /* loginsso */
  const SSO = `''' + B + r'''`, link = (id, t) => `<div class="lsl"><button class="link" id="${id}">${t}</button></div>`;
  const body = () => $('#sheetBody'), show = h => { body().innerHTML = `<div class="lgn">${h}</div>`; };
  const enter = (u, back) => { S.user = u; S.giftEn = true; S.giftAck = true; S.onboarded = true; S.tutDone = 1; save();
    try { paintAvatar(); } catch (e) {} sheetLocked = false; closeSheet(); if (!$('#app').classList.contains('on')) openApp(); go('judge'); try { renderJudge(); } catch (e) {}
    setTimeout(() => toast(back ? `👋 Welcome back, @${u.h}` : `👋 Welcome, @${u.h}`), 350); };
  const auto = () => 'player' + Math.floor(1000 + Math.random() * 9000), mailOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  const err = t => { const n = $('#lsErr'); if (n) n.textContent = t; };
  const onEnter = go1 => body().querySelectorAll('input:not([type=checkbox])').forEach(x => x.addEventListener('keydown', e => { if (e.key === 'Enter') go1(); }));
  function login() { show(`<h2>Welcome back</h2><p class="sub">Log in to carry on playing.</p>${SSO}${link('lgNew', 'New here? Create account')}`);
    body().querySelectorAll('.lsb').forEach(b => b.onclick = () => b.dataset.v === 'email' ? mail() : enter({ h: auto(), via: b.dataset.v }, true)); $('#lgNew').onclick = join; }
  function mail() { show(`<h2>Log in with email</h2><p class="sub">Use the email you signed up with.</p><label class="field">Email<input id="lgId" type="email" autocomplete="email" placeholder="you@example.com" maxlength="60"></label><p class="err" id="lsErr"></p><button class="lsgo" id="lgGo">Log in</button>${link('lsBack', 'Other ways to log in')}`);
    const f = () => { const v = $('#lgId').value.trim(); if (!mailOk(v)) return err('Enter the email you signed up with.'); let h = v.split('@')[0].replace(/[^a-zA-Z0-9._]/g, '').slice(0, 24); if (h.length < 3) h = auto(); enter({ h, em: v }, true); };
    $('#lgGo').onclick = f; onEnter(f); $('#lsBack').onclick = login; $('#lgId').focus({ preventScroll: true }); }
  function join() { show(`<h2>Create your account</h2><p class="sub">Free to join.</p><label class="ls18"><input type="checkbox" id="ls18"><span>I’m 18 or older</span></label><p class="err" id="lsErr"></p>${SSO}${link('lsIn', 'Already have an account? Log in')}`);
    $('#ls18').onchange = () => err('');
    body().querySelectorAll('.lsb').forEach(b => b.onclick = () => { if (!$('#ls18').checked) return err('Please confirm you’re 18 or older.'); if (b.dataset.v === 'email') joinMail(); else enter({ h: auto(), via: b.dataset.v }); }); $('#lsIn').onclick = login; }
  function joinMail() { show(`<h2>Join with email</h2><label class="field">Username<input id="suH" autocomplete="username" placeholder="e.g. goldenhourgreg" maxlength="24"></label><label class="field">Email<input id="suE" type="email" autocomplete="email" placeholder="you@example.com" maxlength="60"></label><p class="err" id="lsErr"></p><button class="lsgo" id="suGo">Create account</button>${link('lsBack', 'Other ways to join')}`);
    const f = () => { const h = $('#suH').value.trim().replace(/^@/, ''), em = $('#suE').value.trim(); if (!/^[a-zA-Z0-9._]{3,24}$/.test(h)) return err('Pick a username with 3 to 24 letters or numbers.'); if (!mailOk(em)) return err('Enter a valid email.'); enter({ h, em }); };
    $('#suGo').onclick = f; onEnter(f); $('#lsBack').onclick = join; $('#suH').focus({ preventScroll: true }); }
  openSheet('<div class="lgn"></div>', { locked: false }); login();
};

''' + s[z:]
CSS = '''<style>/* loginsso */
@ .lsb{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;height:54px;min-height:0;margin:0 0 11px;padding:0;border:2px solid #C9D5E8;border-radius:99px;background:#fff;box-shadow:none;color:#1E2F55;font:900 18px "Nunito Sans",sans-serif;cursor:pointer}
@ .lsb.ap{border-color:#0A1020;background:linear-gradient(#131A2A,#05080F);color:#fff}
@ .lsb:active,@ .lsgo:active{transform:translateY(2px)}
@ .lsgo{display:block;width:100%;height:56px;margin:6px 0 0;padding:0;border:0;border-radius:99px;background:linear-gradient(#3F85FF,#1558EA 55%,#0A3FC4);box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #0A2F92;color:#fff;font:900 23px Fraunces,Georgia,serif;text-shadow:0 2px 0 rgba(8,30,110,.5);cursor:pointer}
@ .lsl{text-align:center;margin-top:14px}
@ .ls18{display:flex;align-items:center;gap:12px;margin:14px 0 12px;font:800 17px "Nunito Sans",sans-serif;color:#1E2F55;cursor:pointer}
@ .ls18 input{appearance:none;-webkit-appearance:none;flex:none;width:28px;height:28px;margin:0;padding:0;border:2px solid #2D4E86;border-radius:8px;background:#fff}
@ .ls18 input:checked{border-color:#1558EA;background:#1558EA url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M5 12.5l4.700 4.700L19 7.500' fill='none' stroke='white' stroke-width='3.500' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/22px no-repeat}
@ .ls18+.err:empty{display:none}
</style>
'''
import re
out = []
for l in CSS.split('\n'):
    if l.startswith('@ '):
        k = l.index('{'); d = l[k+1:l.rindex('}')]
        parts = re.split(r';(?![^("]*\))', d) if 'url(' not in d else [d[:d.index('background')].rstrip(';')] + [d[d.index('background'):]]
        parts = [q for p in parts for q in (p.split(';') if 'url(' not in p else [p])]
        l = l[:k].replace('@ ', '#sheet#sheet#sheet .lgn ') + '{' + ';'.join(p + '!important' for p in parts if p) + '}'
    out.append(l)
i = s.rfind('</body>'); s = s[:i] + '\n'.join(out) + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('loginsso ok')
