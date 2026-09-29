#!/usr/bin/env python3
"""12/21 到着日 2プラン選択ページ（ホテルロビー10:00集合・浅草・太鼓）。 python3 build.py -> index.html + preview.html"""
import json, html, urllib.parse

# 写真は Wikimedia Commons から、目で見て選んだものだけ（photos.json のキー）。太鼓は一般例で会場の写真ではない。
PH = json.load(open('photos.json'))
gm = lambda q: 'https://www.google.com/maps/search/?api=1&query=' + q.replace(' ', '+')
emb = lambda q: 'https://maps.google.com/maps?q=' + q.replace(' ', '+') + '&output=embed&z=12'
def route_emb(stops):
    s = [x.replace(' ', '+') for x in stops]
    return 'https://maps.google.com/maps?saddr=' + s[0] + '&daddr=' + '+to:'.join(s[1:]) + '&output=embed'
def route_link(stops):
    s = [x.replace(' ', '+') for x in stops]
    return ('https://www.google.com/maps/dir/?api=1&origin=' + s[0] + '&destination=' + s[-1]
            + ('&waypoints=' + '%7C'.join(s[1:-1]) if len(s) > 2 else '') + '&travelmode=transit')
def mailto(subject, body):
    q = lambda s: urllib.parse.quote(s, safe='')
    return f'mailto:icchan417@gmail.com?subject={q(subject)}&body={q(body)}'

HOTEL = 'Hotel Blossom Hibiya Tokyo'
PLANS = [
 dict(id='1', short='Taiko at 1pm', rec=False, chips=['Ends 12:50','By train','Taiko at 1pm'], name='If taiko stays at 1pm', tag='By train, ends 12:50',
  hero=['hozomon','nakamise_arcade'], card='hozomon',
  why='The simple version. One short train ride, then everything is in Asakusa. Lunch is a little early to fit the 1pm start.',
  steps=[('10:00','Meet at the hotel lobby','Hotel Blossom Hibiya. We take the Toei Asakusa line from Shimbashi to Asakusa. About 20 minutes, no transfer.',[]),
         ('10:30','Senso-ji temple and Nakamise street','The oldest temple in Tokyo, and the street of small shops leading to it. Snacks along the way.',['nakamise_gate','hozomon','kimono']),
         ('11:40','Early lunch in Asakusa','We book where the place takes bookings, so we do not wait. Pick a place in the lunch list below.',['street']),
         ('12:40','Walk to the taiko place','We arrive around 12:50. The venue is still to be confirmed. We assume Asakusa.',['taiko_solo','taiko_group'])],
  stops=[HOTEL,'Shimbashi Station Tokyo','Asakusa Station Tokyo','Sensoji Temple'],
  moves='Hotel → Shimbashi station about 10 min on foot. Shimbashi → Asakusa about 20 min by train. Asakusa station → Senso-ji about 5 min on foot.',
  good='A short day with one train ride. Nothing to book except lunch.',
  mind='Lunch runs 11:40 to 12:40, so there is no room to wait. Some lunch places open at noon. The taiko venue is to be confirmed.',
  links=[('Senso-ji (official)','https://www.senso-ji.jp/english/'),('Toei subway (official)','https://www.kotsu.metro.tokyo.jp/eng/')]),
 dict(id='2', short='Taiko at 2pm', rec=True, chips=['Ends 13:50','River boat','Taiko at 2pm'], name='If taiko moves to 2pm', tag='Recommended · more sitting, less rushing',
  hero=['himiko','hama_teahouse'], card='waterbus',
  why='More sitting, less rushing. A short garden walk, then about 40 minutes on a river boat straight to Asakusa. The later taiko time gives lunch room to breathe.',
  steps=[('10:00','Meet at the hotel lobby','Hotel Blossom Hibiya. We walk to Hama-rikyu gardens, about 15 minutes.',['hama_bridge']),
         ('10:15','Short, easy walk in the garden','Flat paths, a pond and a tea house. Tea and a sweet if the family wants a sit.',['hama_teahouse','hama_tea']),
         ('11:00','River boat from the garden pier to Asakusa','About 40 minutes, sitting down. Bridges and the skyline go by. Boat times for Dec 21 are to be confirmed.',['himiko','waterbus','watertaxi']),
         ('11:45','Senso-ji temple and Nakamise street','The oldest temple in Tokyo, and the street of small shops leading to it.',['nakamise_gate','hozomon','nakamise_walk']),
         ('12:45','Lunch in Asakusa','We book where the place takes bookings, so we do not wait. Pick a place in the lunch list below.',['street']),
         ('13:45','Walk to the taiko place','We arrive around 13:50. The venue is still to be confirmed. We assume Asakusa.',['taiko_solo','taiko_group'])],
  stops=[HOTEL,'Hamarikyu Gardens','Asakusa Pier Tokyo Cruise','Sensoji Temple'],
  moves='Hotel → Hama-rikyu about 15 min on foot. Garden pier → Asakusa pier about 40 min by boat. Asakusa pier → Senso-ji about 5 min on foot.',
  good='Little walking and a long sit in the middle. Good for a family that landed at 5:10.',
  mind='Boat times for Dec 21 are to be confirmed. December river wind is cold, so bring layers. The taiko move to 2pm is asked for, not yet confirmed.',
  links=[('Hama-rikyu gardens','https://www.tokyo-park.or.jp/teien/en/hama-rikyu/'),('Tokyo Cruise (official)','https://www.suijobus.co.jp/en/'),('Senso-ji (official)','https://www.senso-ji.jp/english/')]),
]

# 昼食（両プラン共通）。実在確認済み。営業日・時間は検索結果ベース、当日前に要確認。
RESTS = [
 ('Sometaro','Nishi-Asakusa · okonomiyaki and monjayaki','You cook it yourself on the grill at your table, so children have a job while they wait.','Opens at noon, so it fits Plan 2. Cash only. Closed Tuesday and Wednesday.','Sometaro Okonomiyaki Nishi-Asakusa','r_sometaro','Sometaro'),
 ('Asakusa Imahan, main store','Kokusai-dori · sukiyaki','Beef cooked in a pot at your table. Children can sit in the regular dining rooms.','Reservations by phone only. Whether lunch can be booked is to be confirmed. Private rooms are for age 13 and over.','Asakusa Imahan Kokusaidori Honten','r_imahan','Asakusa Imahan'),
 ('Daikokuya Tempura','Asakusa · tempura rice bowl','One bowl each, served fast, with an English menu. Easy for a tired family.','Popular, so there is often a line. Open from 11:00.','Daikokuya Tempura Asakusa','r_daikokuya','Daikokuya Tempura'),
 ('Yoshikami','Asakusa · Western-style Japanese dishes','Beef stew, omelet rice and fried cutlets. Familiar food for children.','Open since 1951. Closed on Thursday, so Monday is fine.','Yoshikami Asakusa','r_yoshikami','Yoshikami'),
 ('Unagi Komagata Maekawa','Komagata · grilled eel','Soft, mild eel over rice, close to Kaminarimon gate. Good if the family likes fish.','Online booking is available. Open daily from 11:30.','Unagi Komagata Maekawa Main Branch','r_maekawa','Komagata Maekawa'),
]

def steps_html(c):
    def one(t, h, d, ph):
        pics = ''.join(f'<img src="{PH[k]["thumb"]}" alt="{html.escape(PH[k]["alt"])}" loading="lazy">' for k in ph)
        return f'<li><b>{t}</b><div><strong>{h}</strong><span>{d}</span>' + (f'<span class="sp">{pics}</span>' if pics else '') + '</div></li>'
    return ''.join(one(*s) for s in c['steps'])

def menu(c):
    x = PH[c['card']]
    ch = ''.join(f'<li>{html.escape(t)}</li>' for t in c['chips'])
    rec = '<span class="rec">Recommended</span>' if c['rec'] else ''
    return f'''<button class="mcard" type="button" data-course="{c['id']}" aria-expanded="false" aria-controls="detail-{c['id']}">
<img src="{x["thumb"]}" alt="{html.escape(x["alt"])}" loading="lazy">
<span class="mb"><span class="mk">Plan {c['id']}{rec}</span><span class="mt">{html.escape(c['name'])}</span>
<span class="mtag">{html.escape(c['tag'])}</span><ul class="mch">{ch}</ul><span class="mopen">See the plan</span></span></button>'''

def detail(c):
    ln = ' '.join(f'<a href="{u}" target="_blank" rel="noopener">{html.escape(t)} ↗</a>' for t, u in c['links'])
    sub = f'Dec 21 tour: we choose Plan {c["id"]} ({c["short"]})'
    body = f'We choose Plan {c["id"]}: {c["name"]}.\nLunch pick: '
    return f'''<section class="detail" id="detail-{c['id']}" hidden><div class="dwrap"><div class="dtop"></div>
<div class="dhead"><div><p class="kicker">Plan {c['id']} · {html.escape(c['tag'])}</p><h2>{html.escape(c['name'])}</h2></div>
<button class="dclose" type="button" aria-label="Close">Close ✕</button></div>
<p class="why">{html.escape(c['why'])}</p>
<div class="dgrid">
<div><h3>The day</h3><ol class="steps">{steps_html(c)}</ol></div>
<div><h3>The route</h3><div class="mapbox"><iframe src="{route_emb(c['stops'])}" loading="lazy" title="Route for plan {c['id']}" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p class="moves">{c['moves']} <a href="{route_link(c['stops'])}" target="_blank" rel="noopener">Open the route in Google Maps ↗</a></p></div>
</div>
<div class="notes"><p><b>Good for</b> {html.escape(c['good'])}</p><p><b>Keep in mind</b> {html.escape(c['mind'])}</p></div>
<p class="links">{ln}</p>
<a class="choose" href="{mailto(sub, body)}">Choose plan {c['id']}</a>
</div></section>'''

def rest_card(r):
    n, a, fam, note, q, pk, short = r
    p = PH[pk]
    sub = f'Dec 21 tour: lunch pick, {short}'
    body = f'We would like to have lunch at {n}.\nOur plan: (1pm taiko or 2pm taiko)'
    return (f'<div class="eat"><img src="{p["thumb"]}" alt="{html.escape(p["alt"])}" loading="lazy">'
            f'<span class="eb"><strong>{html.escape(n)}</strong><em>{html.escape(a)}</em><span>{html.escape(fam)}</span>'
            f'<span class="rn">{html.escape(note)}</span>'
            f'<span class="racts"><a class="rmap" href="{gm(q)}" target="_blank" rel="noopener">Open in Google Maps ↗</a>'
            f'<a class="rpick" href="{mailto(sub, body)}">Pick this one</a></span></span></div>')


HERO_CSS = """
.hpic{position:relative;background:#111;color:#fff}
.slides{position:absolute;inset:0;overflow:hidden}
.slides img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity 1.1s ease,transform 5s linear}
.slides img.on{opacity:1;transform:scale(1)}
.slides:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.08) 30%,rgba(0,0,0,.74))}
.hcap{position:relative;z-index:1;min-height:62vh;max-height:600px;display:flex;flex-direction:column;justify-content:flex-end;padding-top:48px;padding-bottom:22px}
.hcap .kicker{color:#9ee3b8}
.hcap h1{color:#fff;margin:0 0 14px;text-shadow:0 2px 14px rgba(0,0,0,.3)}
.snav{display:flex;align-items:center;gap:10px}
.slabel{font:inherit;font-size:12.5px;font-weight:600;color:#fff;background:rgba(0,0,0,.38);border:1px solid rgba(255,255,255,.4);border-radius:999px;padding:7px 13px;cursor:pointer;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);max-width:100%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dots{display:flex;gap:7px;margin-left:auto;flex:none}
.dots button{width:9px;height:9px;padding:0;border:none;border-radius:50%;background:rgba(255,255,255,.45);cursor:pointer}
.dots button.on{background:#fff}
.hbody{padding-top:22px;padding-bottom:26px}
@media(prefers-reduced-motion:reduce){.slides img{transition:none;transform:none}}
"""
HERO_JS = """
 (function(){
  var sl=[].slice.call(document.querySelectorAll('.slides img')),dots=[].slice.call(document.querySelectorAll('.dots button')),lab=document.querySelector('.slabel'),i=0,t;
  function show(n){i=n;sl.forEach(function(x,k){x.classList.toggle('on',k===n)});dots.forEach(function(x,k){x.classList.toggle('on',k===n)});
   lab.textContent='Plan '+sl[n].dataset.course+' · '+sl[n].dataset.name;lab.dataset.course=sl[n].dataset.course}
  function go(){clearInterval(t);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)t=setInterval(function(){show((i+1)%sl.length)},4000)}
  dots.forEach(function(d,k){d.addEventListener('click',function(){show(k);go()})});
  lab.addEventListener('click',function(){document.querySelector('.mcard[data-course="'+lab.dataset.course+'"]').click()});
  show(0);go();
 })();
"""

SLIDE_LIST = [(k, c) for pair in zip(*[[(k, c) for k in c['hero']] for c in PLANS]) for k, c in pair]
SLIDES = ''.join(f'<img src="{PH[k]["thumb"]}" alt="{html.escape(PH[k]["alt"])}" data-course="{c["id"]}" data-name="{html.escape(c["name"])}">' for k, c in SLIDE_LIST)
credits = '; '.join(html.escape(urllib.parse.unquote(x['thumb'].split('/')[-2]).replace('_', ' ')) + ' (' + x['lic'] + ')' for x in PH.values())
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dec 21 · Arrival day in Asakusa</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#fffdf6;--card:#fff;--ink:#111;--mute:#767065;--line:#eae4d6;--acc:#1a5c3a;--r:10px}}
*{{box-sizing:border-box;min-width:0}} html,body{{overflow-x:hidden;max-width:100%}} img{{max-width:100%}}
body{{margin:0;font-family:Inter,-apple-system,"Hiragino Sans",sans-serif;color:var(--ink);background:var(--bg);line-height:1.6}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
.kicker{{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin:0 0 10px}}
h1,h2,.mt{{text-wrap:balance}} .nb{{white-space:nowrap}}
h1{{font-weight:800;font-size:clamp(34px,5.4vw,54px);line-height:1.06;letter-spacing:-.025em;margin:0 0 16px}}
h2{{font-weight:800;font-size:clamp(30px,4.2vw,42px);line-height:1.06;letter-spacing:-.025em;margin:0}}
h3{{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin:0 0 12px}}
{HERO_CSS}
header p{{font-size:18px;color:var(--mute);margin:0;max-width:620px}}
.facts{{display:flex;flex-wrap:wrap;gap:6px 20px;margin:20px 0 0;padding:0;list-style:none;font-size:14px;color:var(--mute)}} .facts b{{color:var(--ink);font-weight:600}}
.sechead{{display:flex;align-items:baseline;gap:14px;padding:26px 0 16px;border-top:1px solid var(--line)}}
.sechead .n{{font-weight:800;font-size:26px;line-height:1;letter-spacing:-.02em;color:var(--acc)}}
.sechead b{{font-size:19px;font-weight:600}} .sechead span{{font-size:14px;color:var(--mute)}}
.menu{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}
.mcard{{display:flex;flex-direction:column;text-align:left;font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;padding:0;cursor:pointer;transition:transform .18s,box-shadow .18s,border-color .18s}}
.mcard:hover{{transform:translateY(-3px);box-shadow:0 10px 24px rgba(34,31,27,.10)}}
.menu.picked .mcard:not([aria-expanded=true]){{opacity:.42;filter:saturate(.45)}}
.menu.picked .mcard:not([aria-expanded=true]):hover{{opacity:.75;filter:none}}
.mcard[aria-expanded=true]{{border:2px solid var(--ink);box-shadow:0 12px 28px rgba(17,17,17,.16);transform:translateY(-3px)}}
.mcard[aria-expanded=true] .mopen{{color:var(--acc);border-bottom-color:var(--acc)}}
.mcard>img{{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;background:#f0ebe0}}
.mb{{display:flex;flex-direction:column;flex:1;padding:18px 20px 20px}}
.mk{{display:block;font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin-bottom:6px}}
.mt{{display:block;font-weight:800;font-size:26px;line-height:1.12;letter-spacing:-.025em;margin-bottom:6px}}
.mtag{{display:block;font-size:15px;color:var(--mute);margin-bottom:12px}}
.mch{{list-style:none;margin:auto 0 14px;padding:0;display:flex;flex-wrap:wrap;gap:6px}}
.mch li{{font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;border:1px solid var(--line);border-radius:4px;padding:3px 8px;color:var(--mute)}}
.mopen{{align-self:flex-start;display:inline-block;font-size:14px;font-weight:600;border-bottom:2px solid var(--acc);padding-bottom:1px}}
.mcard[aria-expanded=true] .mopen::after{{content:" ▲"}} .mcard[aria-expanded=false] .mopen::after{{content:" ▾"}}
.detail{{scroll-margin-top:12px;display:grid;grid-template-rows:0fr;transition:grid-template-rows .32s ease;margin-top:14px;position:relative}}
.detail[hidden]{{display:none}} .detail.open{{grid-template-rows:1fr}}
.dwrap{{overflow:hidden;min-height:0;background:var(--card);border:2px solid var(--ink);border-radius:var(--r);position:relative}}
.detail::before{{content:'';position:absolute;top:-11px;left:var(--arrow,50%);width:20px;height:20px;margin-left:-10px;background:var(--acc);border-left:2px solid var(--acc);border-top:2px solid var(--acc);transform:rotate(45deg);z-index:2;opacity:0;transition:opacity .2s .12s}}
.detail.open::before{{opacity:1}}
.dtop{{height:5px;background:var(--acc)}}
.detail.open .dwrap{{overflow:visible}}
.dwrap>*{{margin-left:26px;margin-right:26px}} .dwrap>.dtop{{margin:0}}
.dhead{{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;padding-top:26px}}
.dclose{{flex:none;font:inherit;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--mute);background:none;border:1px solid var(--line);border-radius:6px;padding:8px 14px;cursor:pointer}}
.dclose:hover{{color:var(--ink);border-color:var(--ink)}}
.why{{font-size:17px;color:var(--mute);margin-top:10px;margin-bottom:20px;max-width:640px}}
.sp{{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;margin-top:9px}}
.sp img{{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:6px;background:#f0ebe0}}
.sp img:first-child:nth-last-child(1),.sp img:first-child:nth-last-child(3){{grid-column:1/-1;aspect-ratio:16/9}}
.rec{{display:inline-block;margin-left:10px;font-size:11px;letter-spacing:.06em;color:#fff;background:var(--acc);border-radius:4px;padding:2px 8px;vertical-align:1px}}
.rn{{margin-top:8px;font-size:13px!important}}
.racts{{display:flex!important;flex-wrap:wrap;align-items:center;gap:8px 14px;margin-top:auto;padding-top:12px}}
.rmap{{font-size:13px;color:var(--ink);text-decoration:underline;text-underline-offset:3px}}
.rpick{{display:inline-block;background:var(--ink);color:#fff;text-decoration:none;font-weight:700;font-size:13px;padding:8px 14px;border-radius:6px}} .rpick:hover{{background:#333}}
.lunch{{padding-bottom:20px}} .lunchnote{{font-size:15px;color:var(--mute);margin:0 0 16px;max-width:680px}}
.dgrid{{display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-bottom:28px}}
.steps{{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}}
.steps li{{display:grid;grid-template-columns:60px minmax(0,1fr);gap:12px;padding:11px 0;border-bottom:1px solid var(--line)}}
.steps b{{font-variant-numeric:tabular-nums;color:var(--acc);font-weight:600;font-size:14px}} .steps strong{{display:block;font-weight:600;font-size:16px}} .steps span{{color:var(--mute);font-size:14px}}
.mapbox{{border-radius:8px;overflow:hidden;background:#f0ebe0}} .mapbox iframe{{display:block;width:100%;height:300px;border:0}}
.moves{{font-size:14px;color:var(--mute);margin:12px 0 0}} .moves a{{color:var(--ink);text-decoration:underline;text-underline-offset:3px;white-space:nowrap}}
.eats{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:26px}}
.eat{{display:flex;flex-direction:column;text-decoration:none;color:inherit;background:var(--bg);border:1px solid var(--line);border-radius:8px;overflow:hidden}}
.eat>img{{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;background:#f0ebe0}}
.eb{{display:flex;flex-direction:column;flex:1;padding:14px 16px 16px}}
.eat:hover{{border-color:var(--ink)}}
.eat strong{{display:block;font-weight:700;font-size:18px;line-height:1.2;letter-spacing:-.015em}}
.eat em{{display:block;font-style:normal;font-size:11px;color:var(--acc);font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin:5px 0 9px}}
.eb>span{{display:block;font-size:14px;color:var(--mute)}} .eat i{{display:block;font-style:normal;font-size:12px;margin-top:auto;padding-top:10px;text-decoration:underline;text-underline-offset:3px}}
.notes{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:20px;font-size:14px}} .notes p{{margin:0;padding:16px 18px;background:var(--bg);border:1px solid var(--line);border-radius:8px}} .notes b{{display:block;font-weight:600;margin-bottom:3px}}
.links{{margin-top:0;margin-bottom:22px;font-size:14px;display:flex;flex-wrap:wrap;gap:6px 18px}} .links a{{color:var(--ink);text-decoration:underline;text-underline-offset:3px}}
.choose{{display:inline-block;background:var(--ink);color:#fff;text-decoration:none;font-weight:700;padding:16px 32px;border-radius:8px;font-size:16px;letter-spacing:-.01em;margin-bottom:28px}} .choose:hover{{background:#333}}
footer.wrap{{padding:26px 20px 60px;font-size:13px;color:var(--mute);border-top:1px solid var(--line)}} footer p{{margin:0 0 6px}}
.cred summary{{cursor:pointer;font-size:12px;color:var(--mute);opacity:.75;list-style:none;display:inline-block;text-decoration:underline;text-underline-offset:3px}}
.cred summary::-webkit-details-marker{{display:none}} .cred p{{margin:8px 0 0;font-size:11.5px;line-height:1.6;opacity:.8}}
@media(max-width:820px){{
 .menu{{grid-template-columns:1fr}} .mcard>img{{aspect-ratio:16/9}}
 .dgrid,.eats,.notes,.menu{{grid-template-columns:1fr}}
 .dwrap>*{{margin-left:18px;margin-right:18px}} .mapbox iframe{{height:230px}}
}}
@media(max-width:560px){{
 .wrap{{padding:0 18px}}
 .hcap{{min-height:58vh;padding-bottom:18px}} .hbody{{padding-top:18px;padding-bottom:22px}} .kicker{{margin-bottom:12px}}
 h1{{font-size:33px;line-height:1.08;letter-spacing:-.03em;margin-bottom:14px}}
 header p{{font-size:16px;line-height:1.55;max-width:none}}
 .facts{{display:grid;grid-template-columns:auto 1fr;gap:3px 10px;margin-top:16px;font-size:13px;line-height:1.5}}
 .facts li{{display:contents}} .facts b{{white-space:nowrap}}
 .sechead{{display:block;padding:22px 0 12px}}
 .sechead .n{{font-size:20px;margin-right:8px;display:inline}}
 .sechead b{{font-size:17px}} .sechead span{{display:block;font-size:13px;line-height:1.5;margin-top:2px}}
 .menu{{gap:12px}}
 .mb{{padding:15px 16px 16px}} .mt{{font-size:23px;line-height:1.15}} .mtag{{font-size:14px;margin-bottom:10px}}
 .mch{{gap:5px;margin-bottom:12px}} .mch li{{font-size:10.5px;padding:2px 7px}}
 .mopen{{font-size:13.5px}}
 h2{{font-size:26px;line-height:1.12}}
 .dhead{{padding-top:20px}} .why{{font-size:15.5px;line-height:1.55;margin-top:8px;margin-bottom:16px}}
 .dwrap>*{{margin-left:16px;margin-right:16px}}
 h3{{margin:22px 0 10px}} .dgrid{{gap:0;margin-bottom:0}}
 .steps li{{grid-template-columns:52px minmax(0,1fr);gap:10px;padding:10px 0}}
 .steps strong{{font-size:15.5px}} .steps span{{font-size:13.5px;line-height:1.5}}
 .eats{{gap:10px;margin-bottom:20px}} .eat>img{{aspect-ratio:16/9}} .eb{{padding:12px 14px 14px}}
 .notes{{gap:10px;margin-bottom:16px}} .notes p{{padding:14px 16px;font-size:13.5px}}
 .links{{font-size:13.5px;gap:4px 14px;margin-bottom:18px}}
 .choose{{display:block;text-align:center;padding:15px 0;margin-bottom:22px}}
 .mapbox iframe{{height:210px}}
 footer.wrap{{padding:20px 18px 44px;font-size:11.5px;line-height:1.55}}
}}
</style></head><body>
<header class="hero">
<div class="hpic"><div class="slides">{SLIDES}</div>
<div class="wrap hcap">
<p class="kicker">Tokyo · Monday, December 21</p>
<h1>Arrival day <span class="nb">in Asakusa.</span></h1>
<div class="snav"><button class="slabel" type="button"></button><div class="dots">{''.join('<button type="button" aria-label="Show photo"></button>' for _ in SLIDE_LIST)}</div></div>
</div></div>
<div class="wrap hbody">
<p>You landed at Haneda at 5:10, so this day is short and easy. We meet at 10:00 in the hotel lobby. Taiko is booked for 1pm. We have asked to move it to 2pm and are waiting for an answer, so there are two plans. The taiko venue is still to be confirmed. We assume Asakusa.</p>
<ul class="facts"><li><b>Guide</b> Yuuki</li><li><b>Time</b> 10:00–12:50 or 10:00–13:50</li><li><b>Group</b> family of five</li><li><b>Start</b> Hotel Blossom Hibiya lobby</li><li><b>End</b> the taiko place</li></ul>
</div>
</header>
<div class="wrap">
<div class="sechead"><span class="n">1</span><div><b>Pick a plan</b> <span>Tap one to see the day, the route and the photos.</span></div></div>
<div class="menu">{''.join(menu(c) for c in PLANS)}</div>
{''.join(detail(c) for c in PLANS)}
<div class="sechead lunch"><span class="n">2</span><div><b>Pick a lunch place</b> <span>Both plans use the same lunch list. All five are in Asakusa.</span></div></div>
<div class="eats">{''.join(rest_card(r) for r in RESTS)}</div>
<p class="lunchnote">Hours and closing days come from public listings and are to be confirmed before the day.</p>
</div>
<footer class="wrap"><p>Reply to Yuuki with Plan 1 or Plan 2 and a lunch pick. Times are approximate and can move earlier or later on the day. Taiko photos show taiko in general, not the venue.</p>
<details class="cred"><summary>Photo credits</summary><p>{credits}, via Wikimedia Commons.</p></details></footer>
<script>
(function(){{
 var cards=[].slice.call(document.querySelectorAll('.mcard'));
 function close(id,now){{var d=document.getElementById('detail-'+id);d.classList.remove('open');document.querySelector('.menu').classList.remove('picked');if(now){{d.hidden=true;return}}setTimeout(function(){{if(!d.classList.contains('open'))d.hidden=true}},320);
   document.querySelector('.mcard[data-course="'+id+'"]').setAttribute('aria-expanded','false')}}
 function land(id){{var d=document.getElementById('detail-'+id),done=false;function go(){{if(done)return;done=true;d.scrollIntoView({{behavior:'smooth',block:'start'}})}}
   d.addEventListener('transitionend',function f(e){{if(e.target===d){{d.removeEventListener('transitionend',f);go()}}}});setTimeout(go,420)}}
 var menuEl=document.querySelector('.menu');
 function point(id){{var b=document.querySelector('.mcard[data-course="'+id+'"]'),d=document.getElementById('detail-'+id);
   var r=b.getBoundingClientRect(),w=d.getBoundingClientRect();
   d.style.setProperty('--arrow',(r.left+r.width/2-w.left)+'px')}}
 function open_(id){{var d=document.getElementById('detail-'+id);d.hidden=false;menuEl.classList.add('picked');
   requestAnimationFrame(function(){{d.classList.add('open');point(id)}});
   document.querySelector('.mcard[data-course="'+id+'"]').setAttribute('aria-expanded','true')}}
 window.addEventListener('resize',function(){{var o=document.querySelector('.mcard[aria-expanded=true]');if(o)point(o.dataset.course)}});
 var want=(location.hash.match(/^#detail-([12])$/)||[])[1]||(location.search.match(/[?&]open=([12])/)||[])[1];
 if(want){{open_(want);setTimeout(function(){{document.getElementById('detail-'+want).scrollIntoView()}},80)}}
 cards.forEach(function(b){{
  b.addEventListener('click',function(){{
   var id=b.dataset.course,was=b.getAttribute('aria-expanded')==='true';
   cards.forEach(function(o){{if(o.getAttribute('aria-expanded')==='true')close(o.dataset.course,true)}});
   if(was)return;
   open_(id);history.replaceState(null,'','#detail-'+id);
   land(id);
  }});
 }});
 document.querySelectorAll('.dclose').forEach(function(x){{
  x.addEventListener('click',function(){{var d=x.closest('.detail'),id=d.id.replace('detail-','');close(id);
   document.querySelector('.mcard[data-course="'+id+'"]').scrollIntoView({{behavior:'smooth',block:'center'}})}});
 }});
}})();
{HERO_JS}
</script>
{{DEVBAR}}</body></html>'''
open('index.html', 'w').write(page.replace('{DEVBAR}', ''))
open('preview.html', 'w').write(page.replace(
    '{DEVBAR}',
    '<script>window.DEVBAR_FORCE=1</script><script src="devbar.js?v=3"></script>'))
print('written', len(page), '-> index.html + preview.html')
