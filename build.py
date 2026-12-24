"""Build Hu Luo's single-page academic CV: python build.py."""
import json, re
from datetime import datetime
from html import escape as e
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT = Path(__file__).resolve().parent
D = json.loads((ROOT / 'content.json').read_text(encoding='utf-8'))
OUT = ROOT / 'site'
OUT.mkdir(exist_ok=True)
P = D['profile']
T = D['section_titles']
LIMIT = D.get('display', {}).get('initial_items', 10)
assert isinstance(LIMIT, int) and not isinstance(LIMIT, bool) and LIMIT > 0, 'initial_items must be a positive integer.'
def link(url,label,cls=''):
    return f'<a class="{cls}" href="{e(url,quote=True)}">{label}</a>'

def mobile_article_art(src):
    # Decorative copy only: the original linked figure remains on desktop.
    return f'<div class="mobile-article-art" aria-hidden="true"><img src="{e(src,quote=True)}" alt="" loading="lazy"></div>'

def intro_text(text):
    # Only paired **bold** markers are supported; user HTML remains literal text.
    return re.sub(r'\*\*([^*\n]+)\*\*', r'<strong>\1</strong>', e(text))
def zh_span(text,cls='translation'):
    return f'<span class="{cls}" lang="zh-CN">{e(text)}</span>' if text else ''
def bilingual_label(text,translation=''):
    return e(text)+(f' {zh_span(translation,"label-zh")}' if translation else '')
def period_text(text):
    return e(text).replace('Present','Present '+zh_span('至今','period-zh'))
def section_head(title):
    return f'<div class="section-heading"><h2>{e(title)}</h2></div>'
def institution(x):
    logo=f'<img src="{e(x["logo"])}" alt="{e(x["institution"])} logo" class="{e(x["logo_kind"])}">'
    if x['logo'].endswith('.svg'):
        logo=(OUT/x['logo']).read_text(encoding='utf-8').replace('<svg ',f'<svg class="{e(x["logo_kind"])}" role="img" aria-label="{e(x["institution"])} logo" ',1)
    intro=f'<p class="institution-intro">{e(x["intro"])}</p>' if x.get('intro') else ''
    return f'''<article class="institution-row"><a class="institution-logo" href="{e(x['url'])}" aria-label="{e(x['institution'])} official website">{logo}</a><div class="institution-content"><div class="institution-heading"><h3>{link(x['url'],e(x['institution']))}<span lang="zh-CN">{e(x['institution_zh'])}</span></h3><span class="period">{e(x['period'])}</span></div><p class="role">{e(x['role'])}</p><p class="department">{e(x['department'])}</p>{intro}<p class="institution-detail">{e(x['detail'])}</p></div></article>'''

def institution_compact(x,background_logo=False):
    if x['logo'].endswith('.svg'):
        logo=(OUT/x['logo']).read_text(encoding='utf-8').replace('<svg ',f'<svg role="img" aria-label="{e(x["institution"])} logo" ',1)
    else:
        logo=f'<img src="{e(x["logo"])}" alt="{e(x["institution"])} logo">'
    chinese=f'<span class="compact-chinese" lang="zh-CN">{e(x["institution_zh"])}</span>'
    role_zh=f'<span class="compact-role-zh" lang="zh-CN">{e(x["role_zh"])}</span>' if x.get('role_zh') else ''
    department=''
    if x.get('show_department'):
        label=e(x['department'])
        if x.get('department_url'): label=link(x['department_url'],label)
        if x.get('department_zh'): label+=f'<span lang="zh-CN">{e(x["department_zh"])}</span>'
        department=f'<div class="compact-department">{label}</div>'
    if background_logo:
        logo_element=f'<span class="experience-logo-watermark" aria-hidden="true">{logo}</span>'
    else:
        logo_element=f'<a class="compact-logo {e(x["logo_kind"])}" href="{e(x["url"])}" aria-label="{e(x["institution"])} official website">{logo}</a>'
    row_class='background-entry has-background-logo' if background_logo else 'background-entry'
    return f'''<article class="{row_class}">{logo_element}<div class="background-entry-copy"><h3>{link(x['url'],e(x['institution']))}</h3>{chinese}<div class="compact-role-row"><p>{e(x['role'])}{role_zh}</p>{department}<span class="period">{period_text(x['period'])}</span></div></div></article>'''

def employment_item(x):
    logo=f'<img src="{e(x["logo"],quote=True)}" alt="{e(x["institution"],quote=True)} logo">'
    chinese=f'<span class="compact-chinese" lang="zh-CN">{e(x["institution_zh"])}</span>'
    role_zh=f'<span class="compact-role-zh" lang="zh-CN">{e(x["role_zh"])}</span>' if x.get('role_zh') else ''
    department=e(x['department'])
    if x.get('department_url'): department=link(x['department_url'],department)
    if x.get('department_zh'): department+=f'<span lang="zh-CN">{e(x["department_zh"])}</span>'
    return f'''<article class="employment-entry">{link(x['url'],logo,'employment-logo')}<div class="employment-institution"><h3>{link(x['url'],e(x['institution']))}</h3>{chinese}</div><div class="employment-position"><p>{e(x['role'])}{role_zh}</p><div class="compact-department">{department}</div></div><span class="period">{period_text(x['period'])}</span></article>'''
def publication(p):
    url='https://doi.org/'+p['doi'] if p.get('doi') else p.get('url','')
    title=link(url,e(p['title'])) if url else e(p['title'])
    names = [name.strip() for name in p['authors'].split(',')]
    authors = ', '.join(
        f'<strong class="author">{e(name)}</strong>' if name == D['name'] else f'<span>{e(name)}</span>'
        for name in names
    )
    actions = []
    for label, target in [('Paper', url), ('Project', p.get('project_url'))]:
        if target:
            actions.append(link(target, label+' ↗', 'text-link'))
        elif label in p.get('pending_links', []):
            actions.append(f'<span class="text-link pending-link" aria-disabled="true">{label}</span>')
    actions = ' '.join(actions)
    summary=f'<p class="paper-summary">{e(p["summary"])}</p>' if p.get('summary') else ''
    expertise=f'<p class="expertise">{e(p["expertise"])}</p>' if p.get('expertise') else ''
    display_image = p.get('selected', False) is True
    cls='featured' if display_image else 'compact'
    role='First author' if p.get('first_author', False) else ''
    status=e(p['status'])
    if display_image:
        path=OUT/p['image']
        # Inline SVG avoids operating-system MIME differences during local preview.
        visual=path.read_text(encoding='utf-8').replace('<svg ',f'<svg role="img" aria-label="{e(p["image_alt"],quote=True)}" ',1) if path.suffix=='.svg' else f'<img src="{e(p["image"])}" alt="{e(p["image_alt"])}" loading="lazy">'
        caption=e(p.get('image_caption','Research schematic'))
        if url and p.get('link_image', True):
            visual=link(url,visual)
        side=f'<figure class="paper-figure">{visual}<figcaption>{caption}</figcaption></figure>'
    else:
        in_review = p.get("status", "").casefold() in {"major revision", "minor revision", "under review", "in review"}
        if in_review:
            side=f'<div class="publication-meta"><span class="badge">{status}</span></div>'
        else:
            year_label = f'<span>{e(str(p["year"]))}</span>' if p.get("year") is not None else ""
            side=f'<div class="publication-meta">{year_label}<span class="badge">{status}</span></div>'
    author_line=f'<p class="paper-authors">{authors}</p>'
    role_line=f'<span class="author-role">{role}</span>' if role else ''
    status_line=f'<span class="paper-status">{status}</span>' if display_image else ''
    background=mobile_article_art(p['image']) if display_image else ''
    return f'<li class="publication {cls}" data-id="{p["id"]}" data-status="{e(p["status"])}">{background}{side}<div class="paper-content"><p class="paper-venue">{e(p["display_venue"])}</p><div class="paper-labels">{role_line}{status_line}</div><h3 class="paper-title">{title}</h3>{author_line}{summary}{expertise}<div class="paper-actions">{actions}</div></div></li>'

def collection(items, renderer, kind, label):
    limit=D.get('display', {}).get(kind+'s_initial_items', LIMIT)
    assert isinstance(limit, int) and not isinstance(limit, bool) and limit > 0, kind+'s_initial_items must be a positive integer.'
    def list_markup(entries, start=1):
        classes=kind+'-list'+(' patent-compact-list' if kind=='patent' else '')
        attributes=f' start="{start}"' if start>1 else ''
        if kind=='patent': attributes+=f' style="--list-start:{start-1}"'
        return f'<ol class="{classes}"{attributes}>'+''.join(renderer(x) for x in entries)+'</ol>'
    first=list_markup(items[:limit])
    if len(items)<=limit: return first
    more=T.get(kind+'s_more', 'More '+label)
    less=T.get('show_fewer', 'Show fewer')
    return first+f'<details class="more-items" id="more-{kind}"><summary><span class="when-closed">{e(more)} <span aria-hidden="true">↗</span></span><span class="when-open">{e(less)} <span aria-hidden="true">−</span></span></summary>'+list_markup(items[limit:],limit+1)+'</details>'

def news_item(item):
    image=f'<img src="{e(item["image"],quote=True)}" alt="{e(item["image_alt"],quote=True)}" loading="lazy">'
    visual=f'<figure class="news-figure">{link(item["url"],image)}</figure>'
    title=link(item['url'],e(item['title']))
    actions=link(item['url'],'Read news · 阅读原文 ↗','text-link')
    if item.get('source_url'):
        actions+=' '+link(item['source_url'],bilingual_label(item['source_label'],item.get('source_label_zh',''))+' ↗','text-link')
    date=e(item['date_label'])+zh_span(item.get('date_label_zh',''),'news-date-zh')
    return f'''<article class="news-entry" data-news="{e(item['id'],quote=True)}">{mobile_article_art(item['image'])}{visual}<div class="news-copy"><time class="news-date" datetime="{e(item['date'],quote=True)}">{date}</time><h3>{title}</h3><p class="news-title-zh" lang="zh-CN">{e(item['title_zh'])}</p><p class="news-summary">{e(item['summary'])}</p><p class="news-summary-zh" lang="zh-CN">{e(item['summary_zh'])}</p><div class="news-actions">{actions}</div></div></article>'''

news=''
if D.get('news'):
    news_heading='<header class="news-banner"><h2 id="news-heading">News</h2></header>'
    news=f'<section class="cv-section news-section" id="news" aria-labelledby="news-heading">{news_heading}<div class="news-list">'+''.join(news_item(item) for item in D['news'])+'</div></section>'

bio=''
chinese_bio=D.get('intro_paragraphs_zh',[])
for i,paragraph in enumerate(D['intro_paragraphs']):
    chinese=f'<p class="hero-bio-zh" lang="zh-CN">{intro_text(chinese_bio[i])}</p>' if i<len(chinese_bio) else ''
    bio+=f'<div class="bio-pair"><p class="hero-bio">{intro_text(paragraph)}</p>{chinese}</div>'
wechat=f'<details class="wechat"><summary aria-label="Show WeChat QR code / 展示微信二维码">WeChat · 微信 <span aria-hidden="true">+</span></summary><div class="wechat-card"><img class="wechat-qr" src="{e(D.get("wechat_qr", "assets/wechat-qr.png"),quote=True)}" alt="WeChat QR code for {e(D["name"],quote=True)}" width="220" height="220"><span>Scan to connect · 扫码联系</span></div></details>'
affiliation_zh=zh_span(P['affiliation_zh']+' · '+P.get('role_zh',''),'affiliation-zh')
hero=f'''<section class="hero"><div class="hero-copy"><p class="eyebrow"><span class="dot"></span> {e(P["research_tagline"])}{zh_span(P.get("research_tagline_zh",""),"research-tagline-zh")}</p><h1>{e(D['name'])}</h1><p class="affiliation">{e(P["role"])} · {e(P["affiliation"])}{affiliation_zh}</p>{bio}<div class="contact-links">{link('mailto:'+D['email'],e(D['email'])+' ↗')}{link(D['scholar'],'Google Scholar · 学术主页 ↗')}{link(D['github'],'GitHub ↗')}{wechat}</div></div><figure class="portrait"><div class="portrait-frame"><img src="{e(P["portrait"],quote=True)}" alt="{e(P["portrait_alt"],quote=True)}" width="300" height="375"></div></figure></section>'''
background_groups=[key for key in ('education','experience') if D.get(key)]
background_columns=''.join(f'<div class="background-column" data-background="{key}"><h2>{e(T[key])} <span lang="zh-CN">{e(T[key+"_zh"])}</span></h2>'+''.join(institution_compact(x,background_logo=key=='experience') for x in D[key])+'</div>' for key in background_groups)
employment_block=''
if D.get('employment'):
    employment_block=f'<div class="background-column employment-block" id="employment" data-background="employment"><h2>{e(T["employment"])} <span lang="zh-CN">{e(T["employment_zh"])}</span></h2>'+''.join(employment_item(x) for x in D['employment'])+'</div>'
experience=f'''<section class="background-section" id="experience" aria-label="Employment, education and experience"><div class="background-card">{employment_block}<div class="background-columns">{background_columns}</div></div></section>'''
by_id={p['id']:p for p in D['publications']}
assert len(by_id)==len(D['publications']), 'Publication IDs must be unique.'
assert len(D['publication_order'])==len(by_id) and set(D['publication_order'])==set(by_id), 'publication_order must contain every publication ID exactly once.'
ordered=[by_id[i] for i in D['publication_order'] if not by_id[i].get('hidden', False)]
publications=f'''<section class="cv-section" id="publications">{section_head(T['publications'])}{collection(ordered,publication,'publication','publications & manuscripts')}</section>'''

def patent_partners(p):
    catalog=D.get('patent_organizations', {})
    labels=D.get('patent_labels', {})
    partners=[]
    for item in p.get('partnerships', []):
        relationship=item['type']
        assert relationship in ('commercialized','collaboration'), 'Patent partnership type must be commercialized or collaboration.'
        org=catalog[item['organization']]
        assert org.get('name'), 'Fill the patent organization name before linking it to a patent.'
        chinese=f' <span lang="zh-CN">({e(org["name_zh"])})</span>' if org.get('name_zh') else ''
        identity=e(org['name'])+chinese
        identity=link(org['url'],identity,'patent-inline-org') if org.get('url') else f'<span class="patent-inline-org">{identity}</span>'
        label=labels.get(relationship, 'Commercialized' if relationship=='commercialized' else 'Collaboration')
        note=f'<span class="patent-partner-note">{e(item["note"])}</span>' if item.get('note') else ''
        label=e(label)
        partners.append(f'<span class="patent-inline-partner {relationship}"><span>{label}</span><span aria-hidden="true">·</span>{identity}{note}</span>')
    return ''.join(partners)

def patent(p):
    number=link('https://patents.google.com/patent/'+p['number']+'/en',e(p['number'])+' ↗','text-link') if p['number'].startswith('CN') else e('Application '+p['number'])
    inventors=e(p['inventors']).replace('Luo Hu','<strong class="author">Luo Hu</strong>')
    chinese_title=f'<p class="patent-title-zh" lang="zh-CN">{e(p["title_zh"])}</p>' if p.get('title_zh') else ''
    status=e(p['status'])
    return f'<li class="patent-list-entry" data-number="{e(p["number"],quote=True)}"><h3 class="patent-list-title">{e(p["title"])}</h3>{chinese_title}<p class="patent-list-inventors">{inventors}</p><div class="patent-list-reference"><span class="patent-number">{number}</span><span class="patent-list-status">{status}</span>{patent_partners(p)}</div></li>'

# Stable ordering keeps commercialized inventions first within one continuous list.
patent_order=sorted(D['patents'],key=lambda p:not any(x['type']=='commercialized' for x in p.get('partnerships',[])))
patent_list=collection(patent_order,patent,'patent','patents')
patents=f'<section class="cv-section" id="patents">{section_head(T["patents"])}{patent_list}</section>'
def award(text):
    return f'<li><span class="award-en">{e(text)}</span>{zh_span(D.get("awards_zh",{}).get(text,""),"award-zh")}</li>'
awards=f'<section class="cv-section" id="awards">{section_head(T["awards"])}{collection(D["awards"],award,"award","awards")}</section>'
description=P['page_description']
# Every build stamps the actual update month in English, using the owner's time zone.
updated_at=datetime.now(ZoneInfo('Asia/Shanghai'))
month_names=('January','February','March','April','May','June','July','August','September','October','November','December')
updated_label=f'{month_names[updated_at.month-1]} {updated_at.year}'
analytics=''
cloudflare_token=D.get('analytics',{}).get('cloudflare_token','').strip()
if cloudflare_token:
    assert re.fullmatch(r'[a-fA-F0-9]{32}',cloudflare_token), 'Invalid Cloudflare Web Analytics site token.'
    beacon_config=e(json.dumps({'token':cloudflare_token},separators=(',',':')),quote=True)
    analytics=f'<!-- Cloudflare Web Analytics --><script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="{beacon_config}"></script><!-- End Cloudflare Web Analytics -->'
html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(P["page_title"])}</title><meta name="description" content="{e(description)}"><meta name="theme-color" content="#193e38"><meta property="og:title" content="{e(P["page_title"],quote=True)}"><meta property="og:description" content="{e(description)}"><meta property="og:type" content="profile"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css?v=full-byline-v1"></head><body><a class="skip" href="#main">Skip to content · 跳转正文</a><main id="main">{hero}{news}{experience}{publications}{patents}{awards}</main><footer><span>Updated <time datetime="{updated_at:%Y-%m}">{updated_label}</time></span></footer><script src="assets/news-ribbon.js?v=20261209" defer></script>{analytics}</body></html>'''
(OUT/'index.html').write_text(html,encoding='utf-8')
# Previously shared addresses redirect into the single page.
for filename,anchor in [('experience.html','experience'),('publications.html','publications'),('patents.html','patents'),('cv.html','main')]:
    target='index.html#'+anchor
    (OUT/filename).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={target}"><title>{e(P["page_title"])}</title><link rel="canonical" href="{e(D["site_url"])}/"></head><body><p><a href="{target}">Continue to Hu Luo’s academic profile</a></p></body></html>',encoding='utf-8')
(OUT/'404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Page not found | Hu Luo</title></head><body><h1>Page not found</h1><p><a href="index.html">Return to Hu Luo’s academic profile</a></p></body></html>',encoding='utf-8')
(OUT/'.nojekyll').touch()
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+D['site_url']+'/sitemap.xml\n',encoding='utf-8')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'+e(D['site_url'])+'/</loc></url></urlset>',encoding='utf-8')
print('Built single-page academic CV and legacy URL redirects.')

