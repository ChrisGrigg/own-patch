"""Builds the Own Search design pages (.dc.html) and the GitHub Pages site files.

Usage: python3 sitegen.py <home.dc.html from the design> <design-out-dir> <repo-out-dir>
Change URL when the custom domain goes live.
"""
import html, json, re, sys

URL = 'https://chrisgrigg.github.io/own-patch/'
HOME_DC = 'Own Patch Landing.dc.html'
TEL = '<a href="tel:+447424059650"'
TODAY = '2026-11-30'
RES = ('<script>window.__resources={"https://unpkg.com/react@18.3.1/umd/react.production.min.js":"./vendor/react.production.min.js",'
       '"https://unpkg.com/react-dom@18.3.1/umd/react-dom.production.min.js":"./vendor/react-dom.production.min.js"};</script>\n')
VIEWPORT = '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
MUTED = 'color-mix(in srgb,var(--color-text) 70%,transparent)'
BODY = 'color-mix(in srgb,var(--color-text) 82%,transparent)'
EYEBROW = 'display:block;font-size:13px;line-height:14px;letter-spacing:0.08em;text-transform:uppercase;color:var(--color-accent-700)'

BUSINESS = {"@type": "ProfessionalService", "@id": URL + "#business", "name": "Own Search", "url": URL,
            "telephone": "+447424059650", "areaServed": {"@type": "Country", "name": "United Kingdom"}}
CHRIS = {"@type": "Person", "@id": URL + "#chris", "name": "Chris Grigg",
         "description": "Software engineer and entrepreneur; founder of Own Search and Reviews Pro AI."}

GUIDES = [  # slug, short label
    ('seo-for-tradesmen', 'SEO for tradesmen'),
    ('google-business-profile-optimisation', 'Google Business Profile optimisation'),
    ('free-local-seo-audit', 'Free local SEO audit'),
    ('how-to-rank-higher-on-google-maps', 'How to rank higher on Google Maps'),
    ('local-seo-cost', 'How much local SEO costs'),
]


def esc(t):
    return html.escape(t, quote=False)


def home_link(anchor, label, style='', cls=''):
    """Link to the home page; data-to is turned into ./#anchor in the site build."""
    c = f' class="{cls}"' if cls else ''
    s = f' style="{style}"' if style else ''
    return f'<a{c} href="{HOME_DC}" data-to="{anchor}"{s}>{label}</a>'


def p(t):
    return f'      <p style="font-size:17px;line-height:29px;margin:0 0 18px;color:{BODY}">{t}</p>\n'


def h2(t):
    return f'      <h2 style="font-family:var(--font-heading);font-weight:800;font-size:clamp(24px,2.6vw,30px);line-height:1.2;letter-spacing:-0.015em;margin:44px 0 16px">{t}</h2>\n'


def ul(items, ordered=False):
    tag = 'ol' if ordered else 'ul'
    lis = ''.join(f'        <li style="margin:0 0 10px">{i}</li>\n' for i in items)
    return f'      <{tag} style="font-size:17px;line-height:29px;margin:0 0 18px;padding-left:24px;color:{BODY}">\n{lis}      </{tag}>\n'


def table(head, rows):
    th = ''.join(f'<th scope="col" style="text-align:left;font-size:12px;letter-spacing:0.08em;text-transform:uppercase;padding:10px 12px 10px 0;border-bottom:2px solid var(--color-divider)">{c}</th>' for c in head)
    trs = ''.join('<tr>' + ''.join(f'<td style="padding:12px 12px 12px 0;border-bottom:1px solid var(--color-divider);vertical-align:top">{c}</td>' for c in r) + '</tr>\n' for r in rows)
    return f'      <div style="overflow-x:auto;margin:0 0 18px"><table style="width:100%;border-collapse:collapse;font-size:16px;line-height:24px"><thead><tr>{th}</tr></thead><tbody>\n{trs}</tbody></table></div>\n'


def faq_block(faqs):
    out = h2('Common questions')
    for q, a in faqs:
        out += (f'      <div style="border-top:1px solid var(--color-divider);padding:20px 0">\n'
                f'        <h3 style="font-family:var(--font-heading);font-weight:800;font-size:18px;line-height:26px;margin:0">{esc(q)}</h3>\n'
                f'        <p style="font-size:16px;line-height:27px;margin:8px 0 0;color:{BODY}">{esc(a)}</p>\n      </div>\n')
    return out


PAGES = {}

PAGES['seo-for-tradesmen'] = dict(
    title='SEO for Tradesmen UK | More Calls from Google Maps | Own Search',
    desc='SEO for tradesmen in the UK: get into the Google Maps top three for your trade in your town. One trade per town. Start with a free video audit.',
    eyebrow='Local SEO for trades', h1='SEO for tradesmen: get the calls from Google Maps',
    lead='When someone searches “plumber near me” or “electrician in” your town, Google shows three businesses on a map before anything else. SEO for tradesmen is the work of becoming one of those three.',
    kind='Service', service='SEO for tradesmen',
    body=lambda: (
        h2('Why Google Maps matters more than your website') +
        p('Most people looking for a trade do not scroll. They search on their phone, look at the three businesses on the map, check the reviews and ring one. If you are not in that group of three, a better website will not win you the call.') +
        p('That makes your Google Business Profile the most important thing you own online. It is free from Google, and most trades have one that is half filled in, with the wrong category and reviews from years ago.') +
        h2('What SEO for a trade involves') +
        ul(['<strong>The right category.</strong> “Boiler repair service” and “plumber” appear for different searches. The primary category decides which ones you are eligible for.',
            '<strong>Recent reviews.</strong> A steady flow of new reviews does more than a large number of old ones.',
            '<strong>A page for each town and service.</strong> One “areas covered” list does not rank. A real page for each town you work in does.',
            '<strong>Matching details everywhere.</strong> Your name, address and phone number should be identical on Google, Bing, Yell, Facebook and your own site.',
            '<strong>Local links and listings.</strong> Trade bodies, suppliers and local directories that mention you.']) +
        h2('One trade per town') +
        p('Own Search works with one business per trade in each town. If you are the heating engineer we work with in your town, we will not take on another one there. Only three businesses fit in the map pack, so working for two competitors would mean working against one of them.') +
        h2('Which trades this suits') +
        p('Any trade that travels to its customers: plumbers, heating engineers, electricians, roofers, builders, locksmiths, landscapers, decorators, drainage, pest control and similar. Sole traders and firms are treated the same way by Google Maps, because it ranks the profile and not the size of the business.') +
        h2('What it costs') +
        p(f'The video audit is free. A one-off profile setup is £495, and ongoing monthly work is £495 a month with no contract and a 30-day money-back guarantee. See {home_link("pricing", "all prices")} or the guide to <a href="local-seo-cost.dc.html">what local SEO costs</a>.') +
        h2('Who does the work') +
        p('Chris Grigg, a software engineer who also runs his own businesses. Most agencies send a list of fixes for your web person. Chris makes the fixes himself, and you deal with him directly.')),
    faqs=[('Do I need a website as a tradesman?', 'You can appear on Google Maps with only a Google Business Profile. A website helps, because Google reads its pages when deciding who is relevant for a search, and a page for each town you cover is one of the strongest signals you can add.'),
          ('How long does SEO take for a trade business?', 'Allow around three months to see the full benefit. Fixes to your profile tend to show first, and reviews and website pages build up over the following months.'),
          ('Is SEO better than paying for leads?', 'They work differently. Lead sites and directories charge for each lead or a membership, and the customer often sees other trades alongside you. Calls from Google Maps come to you directly and do not carry a cost per lead. Many trades use both.')])

PAGES['google-business-profile-optimisation'] = dict(
    title='Google Business Profile Optimisation UK | Own Search',
    desc='Google Business Profile optimisation for UK small businesses: categories, services, service area, photos and listings fixed once, properly. £495 one-off.',
    eyebrow='Google Business Profile', h1='Google Business Profile optimisation',
    lead='Google Business Profile optimisation means filling in and correcting your free Google listing so that Google shows it for the right searches, and customers choose it when it appears.',
    kind='Service', service='Google Business Profile optimisation',
    body=lambda: (
        h2('What a well-optimised profile has') +
        ul(['<strong>The right primary category</strong>, plus secondary categories for the other work you do.',
            '<strong>Every service listed</strong>, in the words customers search with.',
            '<strong>An accurate service area or address</strong>, and opening hours that are kept up to date.',
            '<strong>Recent photos</strong> of your work, your premises or your team.',
            '<strong>A steady flow of reviews</strong>, with replies.',
            '<strong>The same name, address and phone number</strong> as your website and other listings.',
            '<strong>No duplicates</strong>: old or second listings for the same business split your reviews and confuse Google.']) +
        h2('What the Own Search setup covers') +
        p('The one-off Profile & reviews setup is £495. It covers your Google Business Profile optimisation (categories, services, service area and photos) and cleaning up duplicate and wrong listings. It is done once, properly, so that any monthly work has something to build on.') +
        p(f'It starts with a <a href="free-local-seo-audit.dc.html">free video audit</a>, so you see what is wrong before you pay for anything. {home_link("pricing", "See all prices")}.') +
        h2('Why the category matters so much') +
        p('The primary category is the first thing Google uses to decide which searches your profile can appear for. A profile set to a broad category such as “contractor” will struggle to show for a specific search such as “boiler repair”. It is the most common fault we find, and one of the quickest to fix.') +
        h2('Doing it yourself') +
        p(f'You can do much of this yourself for free. The <a href="how-to-rank-higher-on-google-maps.dc.html">guide to ranking higher on Google Maps</a> goes through the steps in order, and the {home_link("self-check", "free 5-point check")} shows where you stand in a couple of minutes.')),
    faqs=[('Is Google Business Profile free?', 'Yes. Google does not charge for a Business Profile. You only pay if you ask someone to set it up or manage it for you.'),
          ('Why is my Google Business Profile not showing up?', 'The usual reasons are that the profile is not verified, it has been suspended, the primary category does not match the search, there is a duplicate listing, or you are searching from too far away. A new profile can also take a while to appear.'),
          ('How long do changes to a profile take to show?', 'Most edits appear within a few days. Google reviews some changes, such as a new name, address or category, before publishing them.'),
          ('Is Google Business Profile the same as Google My Business?', 'Yes. Google renamed Google My Business to Google Business Profile. It is the same free listing.')])

PAGES['free-local-seo-audit'] = dict(
    title='Free Local SEO Audit on Video | Own Search',
    desc='A free local SEO audit for UK small businesses: a five-minute video of your Google Business Profile with the fixes in order. No card, no sales call.',
    eyebrow='Free · no card · no sales call', h1='Free local SEO audit, on video',
    lead='Send your business name and town, and Chris records a five-minute video of your Google Business Profile: where you rank, what is holding you back, and the fixes in the order to do them. It arrives within 72 hours and is yours to keep.',
    kind='Service', service='Free local SEO audit',
    body=lambda: (
        h2('What the audit covers') +
        p('Thirty-two checks across five areas:') +
        table(['Area', 'What we look at', 'Checks'],
              [['Google Business Profile', 'Categories, services, service area, hours, photos, products, Q&amp;A, suspension risk', '9'],
               ['Reviews', 'Volume and pace against the top three, how recent they are, reply rate, how you ask for them', '6'],
               ['Website', 'Town pages, service pages, titles, internal links, structured data, mobile speed, call tracking', '8'],
               ['Citations &amp; competitors', 'Whether your name, address and phone match everywhere, directory coverage, and who ranks where across your town', '5'],
               ['AI answers', 'Who ChatGPT and Google\'s AI Overview name for your trade in your town', '4']]) +
        h2('What you receive') +
        ul(['A screen-recorded video of about five minutes, with no jargon.',
            'Your Google Maps ranking grid as an image: where you appear from different points across your town.',
            'The three most important fixes, written out so you can forward them.']) +
        h2('How it works') +
        ul([f'{home_link("book", "Fill in three fields")}: your name, your email and your business name and town.',
            'Chris records the video himself.',
            'It arrives in your inbox within 72 hours.',
            'You decide what to do next. There is no card to enter, no call booked and no follow-up sequence.'], ordered=True) +
        p('We work with one trade per town. If your trade is already taken in your town, we will tell you straight away instead of recording a video.') +
        h2('Prefer to check yourself first?') +
        p(f'The {home_link("self-check", "free 5-point check")} takes a couple of minutes and needs no email address. The <a href="how-to-rank-higher-on-google-maps.dc.html">guide to ranking higher on Google Maps</a> explains each point.')),
    faqs=[('Is the local SEO audit really free?', 'Yes. There is no charge, no card and no obligation. The video is yours to keep whether or not you ever reply.'),
          ('Who records the audit?', 'Chris Grigg, who runs Own Search. He is a software engineer and records every audit video himself.'),
          ('What do you need from me?', 'Your name, an email address to send the video to, and either your Google Business Profile link or your business name and town.'),
          ('What happens after the audit?', 'Nothing unless you want it to. The video ends with a recommendation, and you can do the fixes yourself or ask Own Search to do them.')])

PAGES['how-to-rank-higher-on-google-maps'] = dict(
    title='How to Rank Higher on Google Maps (7 Steps) | Own Search',
    desc='How to rank higher on Google Maps: seven steps a small business can take, in order, from the right category to reviews and website pages.',
    eyebrow='Guide', h1='How to rank higher on Google Maps',
    lead='To rank higher on Google Maps, choose the right primary category, complete your Google Business Profile, earn a steady flow of recent reviews, give each service or town its own page on your website, and keep your business details identical everywhere. The seven steps below are in the order to do them.',
    kind='Article',
    body=lambda: (
        h2('How Google decides who ranks') +
        p('Google says local results are based mainly on three things: relevance (how well your profile matches the search), distance (how far you are from the person searching) and prominence (how well known your business is, including reviews and links). You cannot change distance, so the work is on relevance and prominence.') +
        h2('The seven steps') +
        ul(['<strong>Claim and verify your profile.</strong> An unverified profile will not rank. Check there is only one for your business.',
            '<strong>Choose the right primary category.</strong> Pick the most specific category that matches your main service, and add secondary categories for the rest.',
            '<strong>Complete every section.</strong> Services, service area or address, opening hours, description, and photos of real work.',
            '<strong>Ask every customer for a review.</strong> New reviews, arriving regularly, count for more than a large number of old ones. Reply to them.',
            '<strong>Give each service and town its own page</strong> on your website, with real detail and prices. If customers come to you, make a page for each thing you sell.',
            '<strong>Make your details match everywhere.</strong> Name, address and phone number should be identical on Google, Bing, Yell, Facebook and your website.',
            '<strong>Keep it active.</strong> Add photos and posts, answer questions, and correct anything Google or the public changes.'], ordered=True) +
        h2('How to check where you rank') +
        p('Searching from your own premises is misleading, because Google favours whatever is closest. Check on a phone, off your wifi, from a couple of miles away in different directions. Ranking at your front door is not the same as ranking across your town.') +
        h2('How long it takes') +
        p('Profile fixes tend to show first. Reviews, website pages and links build over months, so allow around three months to see the full benefit.') +
        h2('Want someone to look at yours?') +
        p(f'The <a href="free-local-seo-audit.dc.html">free video audit</a> shows where you rank across your town and which of these steps would help most. For a quick self-assessment, use the {home_link("self-check", "5-point check")}.')),
    faqs=[('Can I pay Google to rank higher on Maps?', 'Not in the normal results. Google sells adverts that appear on Maps and are labelled as sponsored, but the unpaid ranking cannot be bought.'),
          ('Do reviews help you rank on Google Maps?', 'Yes. Google lists review count and score among the things that affect local ranking, and recent reviews also persuade people to choose you.'),
          ('Why does a competitor outrank me with fewer reviews?', 'Usually because they are closer to the person searching, their category matches the search better, or their website supports their profile with pages about that service or place.')])

PAGES['local-seo-cost'] = dict(
    title='How Much Does Local SEO Cost in the UK? | Own Search',
    desc='How much local SEO costs in the UK, what you should get for the money, and Own Search prices: free audit, £495 setup, £495 a month, no contract.',
    eyebrow='Guide', h1='How much does local SEO cost in the UK?',
    lead='Own Search charges £495 for a one-off Google Business Profile setup and £495 a month for ongoing local SEO, with a free video audit first and no contract. Across the UK, one agency guide puts typical local SEO packages at roughly £400 to £2,500 a month.',
    kind='Article',
    body=lambda: (
        h2('Own Search prices') +
        table(['Service', 'Price', 'What it is'],
              [['Free video audit', '£0', 'A five-minute video of your Google Business Profile with the fixes in order'],
               ['Profile &amp; reviews setup', '£495 one-off', 'Google Business Profile optimisation and listings clean-up'],
               ['Local growth', '£495 a month', 'Ongoing local SEO. No contract, cancel any time, 30-day money-back guarantee'],
               ['Local website', 'From £1,950', 'A fast website with service and town pages']]) +
        p(f'There is no VAT to add. {home_link("pricing", "See the full price list")}.') +
        h2('What other UK agencies charge') +
        p('Prices vary a lot. <a href="https://profiletree.com/local-seo-packages/" target="_blank" rel="noopener">ProfileTree\'s guide to UK local SEO packages</a> gives a range of roughly £400 to £2,500 a month. One-off profile setups are cheaper, from under £100 on freelancer sites to a few hundred pounds from an agency.') +
        h2('What changes the price') +
        ul(['<strong>How many places you cover.</strong> One shop in one town needs less work than a trade covering ten towns.',
            '<strong>How competitive your trade is</strong> where you are.',
            '<strong>The state of your website.</strong> Missing pages and slow loading take time to put right.',
            '<strong>Whether review collection is included</strong>, or sold as a separate tool.']) +
        h2('What you should get for a monthly fee') +
        ul(['Work on your reviews, website pages, listings and links, not only posts on your profile.',
            'A plain-English report showing your map rankings and the calls they produce.',
            'A named person who does the work and answers your questions.',
            'Honest timescales: local SEO takes around three months to show its full benefit.']) +
        h2('Contracts') +
        p('Many agencies ask for a six or twelve month minimum. Own Search does not: the monthly plan runs month to month, you can cancel at any time, and it comes with a 30-day money-back guarantee.') +
        h2('Find out what yours needs') +
        p('The <a href="free-local-seo-audit.dc.html">free video audit</a> shows what is wrong and what it would take to fix, before you spend anything.')),
    faqs=[('Is local SEO a one-off cost or monthly?', 'Both exist. Fixing your Google Business Profile is a one-off job. Earning reviews, adding website pages and building links is ongoing, which is why most local SEO is charged monthly.'),
          ('Can I do local SEO myself for free?', 'Yes. A Google Business Profile is free and most of the basics need time, not money. Paying someone makes sense when you do not have the time or the profile is not improving.'),
          ('Is cheap local SEO worth it?', 'Be careful with very cheap monthly packages. Ask exactly what is done each month and how results are reported. Bought reviews or bulk low-quality links can get a profile suspended.')])


def nav():
    link = 'font-family:var(--font-heading);font-weight:800;font-size:13px;letter-spacing:0.04em;text-transform:uppercase;color:var(--color-text)'
    return ('<nav class="nav" style="padding:14px clamp(20px,5vw,72px);position:sticky;top:0;background:var(--band-white);border-bottom:1px solid color-mix(in srgb,var(--color-text) 12%,transparent);z-index:5">\n'
            f'  <a class="nav-brand" href="{HOME_DC}" data-to="" style="margin-right:auto;font-size:18px;color:var(--color-text)">Own Search</a>\n'
            '  <div style="display:flex;align-items:center;justify-content:flex-end;flex-wrap:wrap;gap:8px 18px">\n'
            f'    {home_link("", "Home", link)}\n    {home_link("pricing", "Pricing", link)}\n'
            f'    {TEL} style="font-family:var(--font-heading);font-weight:800;font-size:15px;white-space:nowrap;color:var(--color-text)">07424 059650</a>\n'
            f'    {home_link("book", "Get my free video audit", "color:var(--color-bg);font-size:14px", "btn btn-primary")}\n'
            '  </div>\n</nav>\n')


def guide_links(current=None, sep=' · '):
    return sep.join(f'<a href="{slug}.dc.html">{label}</a>' for slug, label in GUIDES if slug != current)


def footer(current=None):
    return ('<section style="background:var(--color-accent);color:var(--color-bg)">\n'
            '  <div style="max-width:1200px;margin:0 auto;padding:72px clamp(20px,5vw,72px)">\n'
            '    <p style="font-family:var(--font-heading);font-weight:800;font-size:clamp(30px,3.8vw,48px);line-height:1.08;letter-spacing:-0.015em;margin:0">One trade, one town. Yours is still open.</p>\n'
            '    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:32px">\n'
            f'      {home_link("book", "Get my free video audit", "color:var(--color-bg);border:1px solid var(--color-bg);padding:10px 16px", "btn")}\n'
            f'      {home_link("self-check", "Run the free 5-point check", "color:var(--color-bg);border:1px solid var(--color-bg);padding:10px 16px", "btn")}\n'
            '    </div>\n  </div>\n</section>\n\n'
            '<div style="max-width:1200px;margin:0 auto;padding:0 clamp(20px,5vw,72px)">\n'
            f'  <footer style="padding:48px 0;font-size:13px;line-height:28px;color:{MUTED}">\n'
            f'    <p style="margin:0 0 8px"><strong style="color:var(--color-text)">Guides:</strong> {guide_links(current)}</p>\n'
            f'    <p style="margin:0">Own Search — ownsearch.co.uk · Local SEO for small business across the UK · {TEL}>07424 059650</a> · {home_link("", "Home")}</p>\n'
            '  </footer>\n</div>\n')


def page_dc(slug, pg, helmet):
    crumbs = f'{home_link("", "Home", "color:inherit")} / {esc(pg["h1"].split(":")[0])}'
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
{VIEWPORT}<title>{esc(pg["title"])}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{helmet}

<div style="max-width:100%">

{nav()}
<div style="background:var(--band-beige)">
  <header style="max-width:820px;margin:0 auto;padding:clamp(40px,6vw,84px) clamp(20px,5vw,72px) 56px">
    <p style="font-size:13px;line-height:20px;margin:0 0 28px;color:{MUTED}">{crumbs}</p>
    <span style="{EYEBROW};margin:0 0 18px">{esc(pg["eyebrow"])}</span>
    <h1 style="font-family:var(--font-heading);font-weight:800;font-size:clamp(34px,4.6vw,56px);line-height:1.08;letter-spacing:-0.02em;margin:0">{esc(pg["h1"])}</h1>
    <p style="font-size:19px;line-height:31px;margin:26px 0 0">{esc(pg["lead"])}</p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px">
      {home_link("book", "Get my free video audit", "color:var(--color-bg)", "btn btn-primary")}
      {home_link("pricing", "See prices", "color:var(--color-text)", "btn btn-secondary")}
    </div>
  </header>
</div>

<div style="background:var(--band-white)">
  <article style="max-width:820px;margin:0 auto;padding:20px clamp(20px,5vw,72px) 72px">
{pg["body"]()}{faq_block(pg["faqs"])}      <p style="font-size:14px;line-height:22px;margin:36px 0 0;color:{MUTED}">Written by Chris Grigg, founder of Own Search. Last updated 30 November 2026.</p>
  </article>
</div>

{footer(slug)}
</div>

</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


def page_ld(slug, pg):
    url = URL + slug
    graph = [dict(BUSINESS), dict(CHRIS),
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": URL},
                 {"@type": "ListItem", "position": 2, "name": pg['h1'], "item": url}]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pg['faqs']]}]
    if pg['kind'] == 'Service':
        graph.append({"@type": "Service", "name": pg['service'], "serviceType": pg['service'], "url": url, "description": pg['desc'],
                      "provider": {"@id": URL + "#business"}, "areaServed": {"@type": "Country", "name": "United Kingdom"}})
    else:
        graph.append({"@type": "Article", "headline": pg['h1'], "description": pg['desc'], "url": url, "inLanguage": "en-GB",
                      "datePublished": TODAY, "dateModified": TODAY, "author": {"@id": URL + "#chris"}, "publisher": {"@id": URL + "#business"}})
    return {"@context": "https://schema.org", "@graph": graph}


def head(title, desc, url, ld):
    j = json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t, d = html.escape(title), html.escape(desc)
    return (f'<meta name="description" content="{d}">\n<link rel="canonical" href="{url}">\n'
            '<meta name="robots" content="index, follow, max-image-preview:large">\n'
            '<meta property="og:type" content="website">\n<meta property="og:site_name" content="Own Search">\n<meta property="og:locale" content="en_GB">\n'
            f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{URL}honey-and-pearls-shopfront.jpg">\n<meta name="twitter:card" content="summary">\n'
            f'<script type="application/ld+json">{j}</script>\n{RES}')


def to_site(dc):
    """Rewrite design links (.dc.html) to site links."""
    dc = re.sub(r'href="' + re.escape(HOME_DC) + r'" data-to="([^"]*)"', lambda m: 'href="./' + ('#' + m.group(1) if m.group(1) else '') + '"', dc)
    return re.sub(r'href="([a-z0-9-]+)\.dc\.html"', r'href="\1"', dc)


def one(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)


def build_home(home):
    """Home-page changes that belong in the design: guide links and opening at a #section."""
    if 'Guides:' not in home:
        home = one(home, '  <footer style="padding:56px 0;font-size:13px;line-height:28px;color:color-mix(in srgb,var(--color-text) 70%,transparent);display:flex;gap:28px;flex-wrap:wrap;justify-content:space-between">\n',
                   '  <footer style="padding:56px 0;font-size:13px;line-height:28px;color:color-mix(in srgb,var(--color-text) 70%,transparent);display:flex;gap:8px 28px;flex-wrap:wrap;justify-content:space-between">\n'
                   f'    <span style="flex:1 0 100%"><strong style="color:var(--color-text)">Guides:</strong> {guide_links()}</span>\n')
    if 'componentDidMount' not in home:
        home = one(home, '  get page() {', '''  componentDidMount() {
    const id = (window.location.hash || "").slice(1);
    if (id === "book" || id === "self-check") this.go("Audit", id);
    else if (id === "audit") this.go("Audit");
    else if (id === "pricing" || id === "about" || id === "faq") this.go("Home", id);
  }

  get page() {''')
    return home


def main(home_path, design_dir, repo_dir):
    home = build_home(open(home_path).read())
    helmet = home[home.index('<helmet>'):home.index('</helmet>') + len('</helmet>')].replace('<script src="./image-slot.js"></script>\n', '')
    open(f'{design_dir}/{HOME_DC}', 'w').write(home)

    # home page of the site keeps the head built earlier; only the body comes from the design
    old_index = open(f'{repo_dir}/index.html').read()
    old_head = old_index[old_index.index(VIEWPORT) + len(VIEWPORT):old_index.index('<script src="./support.js">')]
    open(f'{repo_dir}/index.html', 'w').write(to_site(one(home, VIEWPORT, VIEWPORT + old_head)))

    urls = [URL]
    for slug, pg in PAGES.items():
        dc = page_dc(slug, pg, helmet)
        open(f'{design_dir}/{slug}.dc.html', 'w').write(dc)
        site = to_site(dc)
        site = one(site, '<script src="./support.js"></script>\n</head>', head(pg['title'], pg['desc'], URL + slug, page_ld(slug, pg)) + '<script src="./support.js"></script>\n</head>')
        open(f'{repo_dir}/{slug}.html', 'w').write(site)
        urls.append(URL + slug)
        print(slug, len(pg['title']), len(pg['desc']))
    sm = ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)
    open(f'{repo_dir}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + sm + '</urlset>\n')


if __name__ == '__main__':
    main(*sys.argv[1:4])
