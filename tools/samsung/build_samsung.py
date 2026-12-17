# Builds Samsung product pages (ka + en) by splicing a body into a sibling page's shell.
#
# The older Samsung pages are hand-written; the ones added from 2026-12-14 on are
# described in pages_fjm.py and pages_dvm.py and written by this file:
#     python -X utf8 tools/samsung/pages_fjm.py
# A run rewrites those pages whole, so edit the description there, not the HTML.
# Afterwards: tools/docs/3-pages.ps1, tools/build-meta.ps1, build-search-index.ps1,
# bump-cache-version.ps1, then tools/linkcheck.ps1 and check-meta.ps1.
import os, re
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace(os.sep, '/') + '/products/'
SIB = 'samsung-fjm-wall-windfree'
CH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
T = {
 'ka': dict(home='მთავარი', prev='წინა', next='შემდეგი', cap='სიმძლავრე', quote='მოითხოვეთ შეთავაზება',
     specs='მახასიათებლები', adv='უპირატესობები', compat='თავსებადობა', cert='სერტიფიკატები', dl='დოკუმენტაცია', energy='ენერგოკლასი',
     model='მოდელი', cool='გაგრილება', heat='გათბობა', range='მოდელების რიგი', outdoor='თავსებადი გარე ბლოკი', indoor='თავსებადი შიდა ბლოკები',
     acc='აქსესუარები', show='აქსესუარების ნახვა', certp='CE · RoHS · ISO 9001. სრული სერტიფიცირება მოთხოვნისამებრ.',
     rel='მსგავსი პროდუქტები', relh='სხვა Samsung სერიები', cmp='შედარება', view='ნახვა', type='ტიპი'),
 'en': dict(home='Home', prev='Previous', next='Next', cap='Capacity', quote='Request a quote',
     specs='Specifications', adv='Advantages', compat='Compatibility', cert='Certificates', dl='Documentation', energy='Energy class',
     model='Model', cool='Cooling', heat='Heating', range='Model range', outdoor='Compatible outdoor unit', indoor='Compatible indoor units',
     acc='Accessories', show='Show accessories', certp='CE · RoHS · ISO 9001. Full certification available on request.',
     rel='Related products', relh='Other Samsung series', cmp='Comparison', view='View', type='Type')}
ACC = {
 'AR-EH03E': ('უსადენო პულტი', 'Wireless remote'), 'AR-KH03E': ('უსადენო პულტი', 'Wireless remote'),
 'MWR-SH11N': ('სენსორული სადენიანი პულტი', 'Touch wired controller'),
 'MWR-WG00LN': ('სადენიანი პულტი', 'Wired controller'), 'MWR-WG01LN': ('სადენიანი პულტი', 'Wired controller'),
 'MWR-WE13N': ('სადენიანი პულტი', 'Wired controller'), 'MIM-H04N': ('Wi-Fi მოდული', 'Wi-Fi kit'),
 'MRW-TA': ('გარე ტემპერატურის სენსორი', 'Remote temperature sensor'),
 'PC4SUFMAN': ('დეკორატიული პანელი - 4-დინებიანი', 'Decorative panel - 4-way'),
 'MXJ-YA1509M': ('განშტოების კვანძი', 'Branch joint'), 'MXJ-YA2512M': ('განშტოების კვანძი', 'Branch joint')}
GLOSS = {'FJM': ("Free Joint Multi - Samsung-ის მულტისპლიტი", "Free Joint Multi - Samsung's multi-split"),
         'DVM': ("Digital Variable Multi - Samsung-ის VRF სისტემა", "Digital Variable Multi - Samsung's VRF system")}


def build(p, lang):
    i = 0 if lang == 'ka' else 1
    t = T[lang]
    sx = '' if lang == 'ka' else '-en'
    L = lambda v: v if isinstance(v, str) else v[i]
    im = f'../assets/img/products/{p["slug"]}/'
    o = []
    a = o.append

    def card(slug, img, name, ind):
        return (f'{ind}<a class="pcard" href="{slug}{sx}.html"><span class="pcard__img"><span class="pcard__brand">'
                f'<img src="../assets/img/partners/samsung.svg" alt="Samsung" loading="lazy"></span>'
                f'<img src="../assets/img/products/{slug}/{img}" alt="{L(name)}"></span>'
                f'<span class="pcard__body"><h4>{L(name)}</h4></span></a>')

    a(f'''PRODUCT DETAIL ===================== -->
<section class="page-hero">
  <div class="container">
    <nav class="crumbs" aria-label="breadcrumb">
      <a href="../index{sx}.html">{t['home']}</a><span class="sep">/</span>
      <a href="vrf-vrv{sx}.html">VRF / VRV</a><span class="sep">/</span>
      <a href="vrf-vrv{sx}.html?brand=samsung">Samsung</a><span class="sep">/</span>
      <b>{L(p['crumb'])}</b>
    </nav>
    <div class="pdetail">
      <div class="pgal reveal">
        <div class="pgal__main">
          <button class="pgal__arrow pgal__prev" type="button" aria-label="{t['prev']}">{CH}<path d="m15 6-6 6 6 6"/></svg></button>
          <img src="{im}{p['gal'][0]}" alt="{L(p['h1'])}">
          <button class="pgal__arrow pgal__next" type="button" aria-label="{t['next']}">{CH}<path d="m9 6 6 6-6 6"/></svg></button>
        </div>
        <div class="pgal__thumbs">''')
    act = p['models'][0]
    for k, g in enumerate(p['gal']):
        a(f'          <img src="{im}{g}" alt="{act[0]}{" - " + str(k + 1) if k else ""}">')
    a(f'''        </div>
      </div>
      <div class="pbuy reveal">
        <h1>{L(p['h1'])}</h1>
        <div class="pbuy__ident">
          <div>
            <a class="pbuy__brand" href="samsung{sx}.html" style="--m:url('../img/partners/samsung.svg')"><img src="../assets/img/partners/samsung.svg" alt="Samsung"></a>
            <div class="pbuy__tag">{p['series']} · {p['ref']}</div>
            <div class="pbuy__gloss">{GLOSS[p['series']][i]}</div>
          </div>
        </div>
        <div class="pbuy__label">{t['cap']}</div>''')
    multi = any(len(m) > 4 and m[4] for m in p['models'])
    a('        <div class="chipset" data-modelswitch' + (f' data-imgbase="{im}"' if multi else '') + '>')
    for k, m in enumerate(p['models']):
        ex = ''.join(f' data-{kk}="{L(v)}"' for kk, v in m[3].items())
        im2 = f' data-imgs="{",".join(m[4])}"' if multi else ''
        on = ' active' if not k else ''
        a(f'          <button class="chip{on}" type="button" data-model="{m[0]}" data-alt="{m[0]}"{im2} '
          f'data-cool="{m[1]} kW" data-heat="{m[2]} kW"{ex}>{m[1]} kW</button>')
    a(f'''        </div>
        <p class="pbuy__desc">{L(p['desc'])}</p>
        <a class="btn btn--gold" href="../index{sx}.html#contact">{t['quote']}
          {CH}<path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:24px">
  <div class="container">
    <div class="ptabs reveal">
      <div class="ptabs__nav">''')
    tabs = ['specs'] + (['adv'] if p.get('feat') else []) + ['compat', 'cert', 'dl', 'energy']
    for k, x in enumerate(tabs):
        on = ' class="active"' if not k else ''
        a(f'        <button{on} type="button" data-tab="{x}">{t[x]}</button>')
    a(f'''      </div>
      <div class="ptabs__panel active" data-panel="specs">
        <table class="spec-table" style="max-width:640px">
          <tr><th>{t['model']}</th><td data-spec="model">{act[0]}</td></tr>
          <tr><th>{t['type']}</th><td>{L(p['type'])}</td></tr>
          <tr><th>{t['cool']}</th><td data-spec="cool">{act[1]} kW</td></tr>
          <tr><th>{t['heat']}</th><td data-spec="heat">{act[2]} kW</td></tr>
          <tr><th>{t['range']}</th><td>{' · '.join(re.split('[-/]', m[0])[0] + ' ' + m[1] for m in p['models'])} kW</td></tr>''')
    for r in p['rows']:
        if r[0].startswith('@'):   # a value that follows the chosen model
            a(f'          <tr><th>{L(r[1])}</th><td data-spec="{r[0][1:]}">{L(act[3][r[0][1:]])}</td></tr>')
        else:
            a(f'          <tr><th>{L((r[0], r[1]))}</th><td>{L(r[2])}</td></tr>')
    a('        </table>\n      </div>')
    if p.get('feat'):
        a('      <div class="ptabs__panel" data-panel="adv">\n'
          '        <!-- rows wrapped so :nth-child(even) alternates the image side correctly -->\n        <div>')
        for f in p['feat']:
            a(f'''          <div class="pfeat-row">
            <div class="pfeat-row__img"><img src="{im}{f[0]}" alt="{L(f[1])}"></div>
            <div>
              <h3>{L(f[1])}</h3>
              <p style="color:var(--muted)">{L(f[2])}</p>
            </div>
          </div>''')
        a('        </div>\n      </div>')
    a('      <div class="ptabs__panel" data-panel="compat">')
    if p.get('mates'):
        a(f'        <h3 class="compat__h">{t[p.get("matekind", "outdoor")]}</h3>\n        <div class="pcard-grid">')
        for c in p['mates']:
            a(card(*c, '          '))
        a('        </div>')
    if p.get('acc'):
        a(f'''        <h3 class="compat__h">{t['acc']}</h3>
        <button class="acc-toggle" type="button" aria-expanded="false">{t['show']} ({len(p['acc'])}){CH}<path d="m6 9 6 6 6-6"/></svg></button>
        <div class="acc-grid" hidden>''')
        for c in p['acc']:
            a(f'          <div class="acc"><span class="acc__img"><img src="../assets/img/accessories/{c}.avif" alt="{ACC[c][i]}" loading="lazy"></span>'
              f'<span class="acc__body"><b>{c}</b><span>{ACC[c][i]}</span></span></div>')
        a('        </div>')
    a(f'''      </div>
      <div class="ptabs__panel" data-panel="cert"><p style="color:var(--muted)">{t['certp']}</p></div>
      <div class="ptabs__panel" data-panel="dl"></div>
      <div class="ptabs__panel" data-panel="energy"><p style="color:var(--muted)">{L(p['energy'])}</p></div>
    </div>
  </div>
</section>

<section class="section section--soft">
  <div class="container">
    <div class="section__head reveal"><span class="eyebrow">{t['rel']}</span><h2>{t['relh']}</h2></div>
    <div class="pcard-grid reveal">''')
    for c in p['related']:
        a(card(*c, '      '))
    a('    </div>\n  </div>\n</section>\n')
    if p.get('cmp'):
        c = p['cmp']
        cols = c['cols']
        head = ''.join(f'<th><img src="../assets/img/products/{x[0]}/{x[1]}" alt="">{L(x[2])}</th>' for x in cols)
        a(f'''<section class="section">
  <div class="container">
    <div class="section__head reveal"><span class="eyebrow">{t['cmp']}</span><h2>{L(c['title'])}</h2></div>
    <div class="compare reveal">
      <table>
        <thead><tr><th></th>{head}</tr></thead>
        <tbody>''')
        for n, r in enumerate(c['rows']):
            cells = ''.join(('<td class="is-this">' if n == 0 and k == 0 else '<td>') + L(v) + '</td>' for k, v in enumerate(r[1]))
            a(f'          <tr><th>{L(r[0])}</th>{cells}</tr>')
        links = ''.join(f'<td><a class="link-more" href="{x[0]}{sx}.html">{t["view"]}</a></td>' for x in cols)
        a(f'          <tr><th></th>{links}</tr>\n        </tbody>\n      </table>\n    </div>\n  </div>\n</section>\n')
    body = '\n'.join(o) + '\n'

    s = open(REPO + SIB + sx + '.html', encoding='utf-8-sig', newline='').read().replace('\r\n', '\n')
    h = s.index('PRODUCT DETAIL =')
    f = s.index('<!-- ===================== FOOTER =')
    top, bot = s[:h].replace(SIB, p['slug']), s[f:].replace(SIB, p['slug'])
    top = re.sub(r'<title>.*?</title>', lambda m: f'<title>{L(p["title"])}</title>', top, count=1)
    top = re.sub(r'(<meta name="description" content=").*?(">)', lambda m: m[1] + L(p['meta']) + m[2], top, count=1)
    assert SIB not in top and SIB not in bot
    out = top + body + bot
    open(REPO + p['slug'] + sx + '.html', 'w', encoding='utf-8-sig', newline='').write(out.replace('\n', '\r\n'))
    print('wrote', p['slug'] + sx, len(out))


def cards(p, after):
    """Add (or refresh) the product's card on both hubs, in both languages, behind the card of `after`."""
    for hub in ('samsung', 'vrf-vrv'):
        for i, sx in enumerate(('', '-en')):
            fn = REPO + hub + sx + '.html'
            s = open(fn, encoding='utf-8-sig', newline='').read()
            pat = r'        <a class="pcard" href="%s\.html".*?</a>(?:\r\n)+'
            s = re.sub(pat % re.escape(p['slug'] + sx), '', s, flags=re.S)
            m = re.search(pat % re.escape(after + sx), s, re.S)
            new = m[0].replace(f'href="{after}{sx}.html"', f'href="{p["slug"]}{sx}.html"')
            new = re.sub(r'data-cat="[^"]*"', f'data-cat="{p["series"].lower()}"', new)
            new = re.sub(r'data-name="[^"]*"', f'data-name="{p["hubname"][i]}"', new)
            new = re.sub(r'data-type="[^"]*"', f'data-type="{p["dtype"]}"', new)
            new = re.sub(r'<img src="\.\./assets/img/products/[^"]*" alt="[^"]*">',
                         f'<img src="../assets/img/products/{p["slug"]}/{p["gal"][0]}" alt="{p["hub"][i]}">', new)
            new = re.sub(r'<h4>.*?</h4>', f'<h4>{p["hub"][i]}</h4>', new)
            s = s[:m.end()] + new + s[m.end():]
            open(fn, 'w', encoding='utf-8-sig', newline='').write(s)
            print('card on', hub + sx)
