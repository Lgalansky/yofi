# Skill preview (Dec 18, user: "this also needs to update"): "Milo is live!" becomes a stage screen: blue stage,
# curved ribbon "Milo is live!", small label "Pets competition", the photo in a tilted 200px frame with its score medal,
# one cream panel (61 medal → bar → gold 70 medal, "9 points to Gold", "Gold earns 10 coins per vote"),
# a centred "How it works" pill holding the coins table and shields, glossy blue "Keep voting" (free), "My gallery" link.
# Usage: python3 build-skill/stagelive.py in.html out.html   (preview: after stgfvz.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stagelive */' in s: sys.exit('stagelive already applied')
JS = r'''<script>/* stagelive */
(() => {
  const ribbon = (text) => { const w = 370, n = [...text].length, fs = Math.min(34, Math.round(34 * 13 / Math.max(13, n)));
    return `<svg class="stg-rsvg" viewBox="0 0 ${w} 96" aria-hidden="true"><defs><linearGradient id="stlR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="stlP" d="M 40 60 Q ${w / 2} 28 ${w - 40} 60"/></defs>
      <path d="M4 46 L46 40 L46 84 L4 90 L20 68 Z" fill="#163A99"/><path d="M${w - 4} 46 L${w - 46} 40 L${w - 46} 84 L${w - 4} 90 L${w - 20} 68 Z" fill="#163A99"/>
      <path d="M30 40 L46 40 L46 84 Z" fill="#0F2C7A"/><path d="M${w - 30} 40 L${w - 46} 40 L${w - 46} 84 Z" fill="#0F2C7A"/>
      <path d="M30 30 Q ${w / 2} -4 ${w - 30} 30 L ${w - 30} 76 Q ${w / 2} 42 30 76 Z" fill="url(#stlR)" stroke="#163A99" stroke-width="2"/>
      <path d="M34 34 Q ${w / 2} 2 ${w - 34} 34 L ${w - 34} 40 Q ${w / 2} 9 34 40 Z" fill="#fff" opacity=".28"/>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#123080" opacity=".55" text-anchor="middle" dy="3"><textPath href="#stlP" startOffset="50%">${text}</textPath></text>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#fff" text-anchor="middle"><textPath href="#stlP" startOffset="50%">${text}</textPath></text></svg>`; };
  const burst = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 40 40" aria-hidden="true"><g stroke="${col}" stroke-width="4.5" stroke-linecap="round"><path d="M20 4v9"/><path d="M6 12l6 6"/><path d="M34 12l-6 6"/></g></svg>`;
  const star = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="${col}"/></svg>`;
  const squig = cls => `<svg class="stg-bu ${cls}" viewBox="0 0 30 44" aria-hidden="true"><path d="M8 4c11 0 15 9 6 13S4 27 15 31s12 5 9 9" fill="none" stroke="#EE5A45" stroke-width="4.5" stroke-linecap="round"/></svg>`;
  const MED = (k, n, cls) => `<span class="gm-md ${k} ${cls || ''}"><svg viewBox="0 0 100 120" aria-hidden="true"><defs><radialGradient id="stl${k}" cx=".35" cy=".28" r=".8">${k === 'g' ? '<stop offset="0" stop-color="#FFF7C2"/><stop offset=".45" stop-color="#FFD24A"/><stop offset="1" stop-color="#F0A818"/>' : '<stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#E3E7EF"/><stop offset="1" stop-color="#B9C0CF"/>'}</radialGradient></defs><path d="M30 78 20 116 34 106 42 118 50 82Z" fill="#2A5FDC"/><path d="M70 78 80 116 66 106 58 118 50 82Z" fill="#1C45B5"/><circle cx="50" cy="50" r="46" fill="url(#stl${k})"/><circle cx="50" cy="50" r="46" fill="none" stroke="${k === 'g' ? '#E39A12' : '#C9CFDB'}" stroke-width="4"/><circle cx="50" cy="50" r="36" fill="none" stroke="${k === 'g' ? '#E39A12' : '#B9C0CF'}" stroke-width="2" opacity=".8"/></svg><b>${n}</b></span>`;
  const kind = n => n >= 70 ? 'g' : 's';
  function deco(c) {
    c.dataset.stl = 1; const fv = c.closest('#fv'); if (fv) fv.classList.add('stl-on');
    const h = c.querySelector('.fv-lvh'), img = c.querySelector('.fv-live2 img'), ros = c.querySelector('.fv-live2 .fv-ros b'), rib0 = c.querySelector('.fv-rib'), pg = c.querySelector('.fv-prog');
    if (!h || !img) return;
    const title = h.textContent.trim(), v = +(ros ? ros.textContent : 0);
    const top = document.createElement('div'); top.className = 'stl-top';
    top.innerHTML = `<div class="stg-rib">${ribbon(title.replace(/&/g, '&amp;').replace(/</g, '&lt;'))}${burst('b1', '#F7B500')}${burst('b2', '#EE5A45')}</div>
      <p class="stg-lbl">${rib0 ? rib0.innerHTML : ''}</p>
      <div class="stg-ph"><i class="stg-glow"></i>${star('s1', '#F7B500')}${squig('s2')}${star('s3', '#EE5A45')}<div class="stl-fr"><img src="${img.src}" alt="">${MED(kind(v), v, 'ph')}</div></div>`;
    c.querySelector('.fv-lvtop').replaceWith(top);
    const tier = c.querySelector('.fv-tier'); if (tier) tier.remove();
    if (pg) { const h4 = pg.querySelector('h4'), p = pg.querySelector(':scope > p'), r = pg.querySelectorAll('.fv-ros b'), bar = pg.querySelector('.fv-pb span u');
      const panel = document.createElement('div'); panel.className = 'stg-panel stl-panel';
      panel.innerHTML = (r.length === 2 ? `<div class="stl-row">${MED(kind(+r[0].textContent), r[0].textContent)}<span class="stl-bar"><u style="width:${bar ? bar.style.width : '10%'}"></u></span>${MED('g', r[1].textContent, 'goal')}</div>` : '') +
        `<h3 class="stg-h">${h4 ? h4.textContent.replace(/!$/, '') : ''}</h3>${p ? `<p class="stg-ln">${p.textContent}</p>` : ''}`;
      pg.replaceWith(panel); }
    const ex = [...c.querySelectorAll('.fv-exp')];
    if (ex.length) { const how = document.createElement('div'); how.className = 'stl-how'; how.innerHTML = '<button class="stl-hb" type="button">How it works <em>⌄</em></button><div class="stl-hx"></div>';
      ex[0].parentNode.insertBefore(how, ex[0]); ex.forEach(x => { x.classList.remove('open'); how.querySelector('.stl-hx').appendChild(x); });
      if (ex[0]) ex[0].classList.add('open');
      how.querySelector('.stl-hb').onclick = () => how.classList.toggle('open'); }
    const go = c.querySelector('#fvGoV'); if (go) go.textContent = 'Keep voting';
    const gl = c.querySelector('#fvGal'); if (gl) gl.textContent = 'My gallery';
    c.querySelectorAll('.fv-cn').forEach(x => x.remove());
  }
  setInterval(() => { try { const c = document.querySelector('#fv .fv-card.live:not([data-stl])'); if (c) deco(c);
    document.querySelectorAll('#fv.stl-on').forEach(f => { if (!f.querySelector('.fv-card.live')) f.classList.remove('stl-on'); }); } catch (e) {} }, 60);
})();
</script>
'''
CSS = r'''<style>/* stagelive */
html body #fv.stl-on .fv-pop{background:radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 40%),repeating-conic-gradient(from 0deg at 50% 18%,rgba(255,255,255,.07) 0 9deg,transparent 9deg 18deg),linear-gradient(#2D63E0,#1C45B5)!important;backdrop-filter:none!important;display:flex!important;align-items:safe center!important;justify-content:center;padding:64px 8px 16px!important;overflow-y:auto!important}
html body #fv .fv-card.live[data-stl]{position:relative;width:100%;max-width:400px;max-height:none!important;overflow:visible!important;margin:0 auto!important;padding:52px 16px 14px!important;box-sizing:border-box;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;border:0!important;box-shadow:0 0 0 4px #fff,0 18px 40px -12px rgba(10,20,60,.6)!important;text-align:center}
html body #fv .fv-card.live[data-stl] .fv-x2{top:-14px!important;right:-6px!important;width:34px;height:34px;border-radius:50%!important;background:#fff!important;box-shadow:0 2px 6px rgba(0,0,0,.25);z-index:8;font-size:16px!important;color:#14213D!important}
html body #fv .fv-card.live[data-stl] .fv-demo{display:none!important}
html body #fv .stg-rib{position:absolute;left:-14px;right:-14px;top:-54px;z-index:6;display:flex;justify-content:center;pointer-events:none}
html body #fv .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body #fv .stg-bu{position:absolute;width:40px;height:40px;pointer-events:none}
html body #fv .stg-rib .b1{left:8px;top:-8px;transform:rotate(-40deg)}html body #fv .stg-rib .b2{right:8px;top:-8px;transform:rotate(40deg)}
html body #fv .stl-top .stg-lbl{margin:-4px 0 10px!important;font:900 16px 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body #fv .stg-ph{position:relative;isolation:isolate;width:max-content;margin:4px auto 18px}
html body #fv .stg-glow{position:absolute;z-index:-1;left:50%;top:50%;width:420px;height:420px;margin:-210px 0 0 -210px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.45) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 30%,transparent 68%);mask:radial-gradient(circle,#000 30%,transparent 68%)}
html body #fv .stg-ph .s1{left:-34px;top:26px;width:22px;height:22px}html body #fv .stg-ph .s2{left:-40px;top:110px;width:26px;height:40px}html body #fv .stg-ph .s3{right:-30px;bottom:30px;width:16px;height:16px}
html body #fv .stl-fr{position:relative;width:200px;height:200px;border:9px solid #fff;border-radius:4px;background:#fff;box-shadow:0 14px 26px -12px rgba(20,33,61,.6);transform:rotate(-3deg);box-sizing:content-box}
html body #fv .stl-fr img{width:100%;height:100%;object-fit:cover;border-radius:2px;display:block}
html body #fv .stl-fr .gm-md.ph{position:absolute;right:-30px;top:-30px;transform:rotate(3deg)}
html body #fv .stg-panel{margin:0 0 14px;padding:14px 12px 16px;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body #fv .stl-row{display:flex;align-items:center;gap:6px;margin:0 0 10px}
html body #fv .stl-bar{flex:1;height:14px;border-radius:99px;background:#E9DFCB;overflow:hidden;box-shadow:inset 0 1px 2px rgba(0,0,0,.12)}
html body #fv .stl-bar u{display:block;height:100%;border-radius:99px;background:linear-gradient(#5B90F5,#2A5FDC)}
html body #fv .gm-md{position:relative;display:block;flex:none;width:56px;height:67px;margin-bottom:-10px}
html body #fv .gm-md.goal{width:62px;height:74px}html body #fv .gm-md.ph{width:70px;height:84px}
html body #fv .gm-md svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 3px 3px rgba(20,33,61,.3))}
html body #fv .gm-md b{position:absolute;left:0;right:0;top:0;height:83%;display:grid;place-items:center;font:900 22px Fraunces,Georgia,serif;color:#14213D}
html body #fv .gm-md.ph b{font-size:28px}
html body #fv .stg-h{margin:0 0 2px!important;font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important}
html body #fv .stg-ln{margin:0!important;font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important}
html body #fv .stl-how{margin:0 0 14px}
html body #fv .stl-hb{display:inline-flex;align-items:center;gap:6px;padding:8px 16px;border:0;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 2px #EADFC9;font:900 15px 'Nunito Sans',sans-serif;color:#14213D;cursor:pointer}
html body #fv .stl-hb em{font-style:normal;transition:transform .2s}html body #fv .stl-how.open .stl-hb em{transform:rotate(180deg)}
html body #fv .stl-hx{display:none;margin-top:10px;text-align:left}html body #fv .stl-how.open .stl-hx{display:block}
html body #fv .fv-card.live[data-stl] #fvGoV{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;width:100%;min-height:62px;margin:0!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important;color:#fff!important;font:900 24px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.4)}
html body #fv .fv-card.live[data-stl] #fvGoV::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body #fv .fv-card.live[data-stl] #fvGal{display:block;width:100%;margin:14px 0 2px!important;border:0!important;background:none!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stagelive ok')
