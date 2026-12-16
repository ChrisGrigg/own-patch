"""Builds the Own Search design pages (.dc.html) and the GitHub Pages site files.

Usage: python3 sitegen.py <home.dc.html from the design> <design-out-dir> <repo-out-dir>
Change URL when the custom domain goes live.
"""
import html, json, re, sys

URL = 'https://ownsearch.co.uk/'
HOME_DC = 'Own Patch Landing.dc.html'
MAILTO = '<a href="mailto:hello@ownsearch.co.uk"'
TODAY = '2026-12-16'
RES = ('<script>window.__resources={"https://unpkg.com/react@18.3.1/umd/react.production.min.js":"./vendor/react.production.min.js",'
       '"https://unpkg.com/react-dom@18.3.1/umd/react-dom.production.min.js":"./vendor/react-dom.production.min.js"};</script>\n')
VIEWPORT = '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
MUTED = 'color-mix(in srgb,var(--color-text) 70%,transparent)'
BODY = 'color-mix(in srgb,var(--color-text) 82%,transparent)'
EYEBROW = 'display:block;font-size:13px;line-height:14px;letter-spacing:0.08em;text-transform:uppercase;color:var(--color-accent-700)'

BUSINESS = {"@type": "ProfessionalService", "@id": URL + "#business", "name": "Own Search", "url": URL,
            "email": "hello@ownsearch.co.uk", "areaServed": {"@type": "Country", "name": "United Kingdom"}}
CHRIS = {"@type": "Person", "@id": URL + "#chris", "name": "Chris Grigg",
         "description": "Software engineer and entrepreneur; founder of Own Search and Reviews Pro AI."}

# Prices live in one place per offer: local SEO on the home page (#pricing), SEO services on
# seo-services (#pricing). Other pages link to those tables instead of repeating the figures.
PRICES_UPDATED = '11 December 2026'

GUIDES = [  # slug, short label
    ('seo-for-tradesmen', 'SEO for tradesmen'),
    ('seo-for-plumbers', 'SEO for plumbers'),
    ('google-business-profile-optimisation', 'Google Business Profile optimisation'),
    ('free-local-seo-audit', 'Free local SEO audit'),
    ('how-to-rank-higher-on-google-maps', 'How to rank higher on Google Maps'),
    ('local-seo-cost', 'How much local SEO costs'),
    ('best-value-local-seo-services', 'Best-value local SEO services'),
    ('google-my-business-is-now-google-business-profile', 'Google My Business is now Google Business Profile'),
]

SERVICES = [  # slug, short label
    ('seo-services', 'SEO services'),
]

TOOLS = [  # slug, short label
    ('google-review-calculator', 'Google review calculator'),
    ('google-business-profile-suspended', 'Suspended profile checklist'),
    ('google-review-qr-code-generator', 'Review QR code generator'),
    ('google-review-removal', 'Review removal checker'),
    ('customer-lifetime-value-calculator', 'Customer value calculator'),
]

# Visitor tracking (Gojiberry, Microsoft Clarity and Google Tag Manager) loads only after the visitor accepts the banner.
CONSENT = """<script>
(function(){
  var KEY='os-consent';
  function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  function start(){
    if(window.__osTracking)return;window.__osTracking=true;
    window.GojiberryVisitors=window.GojiberryVisitors||{init:function(){window.GojiberryVisitors.initCalled=true}};
    var s=document.createElement('script');s.async=true;
    s.src='https://visitor.wv.gojiberry.ai/wv.js?uid=2392&aid=47141';
    document.head.appendChild(s);
    window.GojiberryVisitors.init();
    (function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zna7xefkyc");
    window.clarity('consentv2',{ad_Storage:'denied',analytics_Storage:'granted'});
    window.dataLayer=window.dataLayer||[];
    window.gtag=window.gtag||function(){window.dataLayer.push(arguments)};
    window.gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
    window.gtag('js',new Date());
    window.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});
    var g=document.createElement('script');g.async=true;
    g.src='https://www.googletagmanager.com/gtm.js?id=GTM-T8C5CP78';
    document.head.appendChild(g);
  }
  function banner(){
    if(document.getElementById('os-consent-banner'))return;
    var b=document.createElement('div');b.id='os-consent-banner';
    b.setAttribute('role','region');b.setAttribute('aria-label','Visitor analytics consent');
    b.style.cssText='position:fixed;left:16px;right:16px;bottom:16px;z-index:50;max-width:560px;margin:0 auto;background:#fff;color:#201e1d;border:2px solid #201e1d;padding:16px 18px;font:15px/22px system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.18)';
    var p=document.createElement('p');p.style.cssText='margin:0 0 12px';
    p.textContent='We would like to use visitor analytics tools (Gojiberry, Microsoft Clarity and Google Analytics) to see which companies visit this site and how it is used. They only switch on if you accept.';
    function btn(label,primary,fn){var x=document.createElement('button');x.type='button';x.textContent=label;
      x.style.cssText='font:700 14px/1.2 system-ui,sans-serif;padding:10px 16px;margin-right:10px;cursor:pointer;border:2px solid #201e1d;background:'+(primary?'#201e1d':'#fff')+';color:'+(primary?'#fff':'#201e1d');
      x.onclick=function(){fn();b.remove()};return x}
    b.appendChild(p);
    b.appendChild(btn('Accept',true,function(){set('yes');start()}));
    b.appendChild(btn('Decline',false,function(){set('no');if(window.__osTracking)location.reload()}));
    document.body.appendChild(b);
  }
  document.addEventListener('click',function(e){var t=e.target&&e.target.closest&&e.target.closest('[data-privacy-choices]');if(t){e.preventDefault();banner()}});
  var c=get();
  if(c==='yes')start();
  else if(c!=='no'){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',banner);else banner();}
})();
</script>
"""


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


def h3(t):
    return f'      <h3 style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:28px;letter-spacing:-0.01em;margin:30px 0 10px">{t}</h3>\n'


def ext(url, label):
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'


def steps(items):
    lis = ''.join(f'        <li style="border:2px solid var(--color-divider);padding:16px 16px 18px;display:flex;flex-direction:column;gap:8px"><span aria-hidden="true" style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:1;color:var(--color-accent)">{n}</span><span style="font-family:var(--font-heading);font-weight:800;font-size:16px;line-height:22px">{i}</span></li>\n' for n, i in enumerate(items, 1))
    return f'      <ol style="list-style:none;margin:0 0 22px;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:12px">\n{lis}      </ol>\n'


def takeaways(items):
    lis = ''.join(f'        <li style="margin:0 0 10px"><strong>{a}</strong> {b}</li>\n' for a, b in items)
    return ('      <div style="background:var(--band-beige);border-left:4px solid var(--color-accent);padding:24px 26px 16px;margin:32px 0 8px">\n'
            '        <h2 style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:26px;margin:0 0 14px">Key takeaways</h2>\n'
            f'        <ul style="font-size:16.5px;line-height:27px;margin:0;padding-left:22px;color:{BODY}">\n{lis}        </ul>\n      </div>\n')


def ul(items, ordered=False):
    tag = 'ol' if ordered else 'ul'
    lis = ''.join(f'        <li style="margin:0 0 10px">{i}</li>\n' for i in items)
    return f'      <{tag} style="font-size:17px;line-height:29px;margin:0 0 18px;padding-left:24px;color:{BODY}">\n{lis}      </{tag}>\n'


def table(head, rows):
    th = ''.join(f'<th scope="col" style="text-align:left;font-size:12px;letter-spacing:0.08em;text-transform:uppercase;padding:10px 12px 10px 0;border-bottom:2px solid var(--color-divider)">{c}</th>' for c in head)
    trs = ''.join('<tr>' + ''.join(f'<td style="padding:12px 12px 12px 0;border-bottom:1px solid var(--color-divider);vertical-align:top">{c}</td>' for c in r) + '</tr>\n' for r in rows)
    return f'      <div style="overflow-x:auto;margin:0 0 18px"><table style="width:100%;border-collapse:collapse;font-size:16px;line-height:24px"><thead><tr>{th}</tr></thead><tbody>\n{trs}</tbody></table></div>\n'


def faq_block(faqs, title='Common questions'):
    out = h2(title)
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
        p(f'The video audit is free. The one-off profile setup and the monthly plan are on the {home_link("pricing", "local SEO price list")}, with no contract and a 30-day money-back guarantee. The guide to <a href="local-seo-cost.dc.html">what local SEO costs</a> compares them with other UK agencies.') +
        h2('Who does the work') +
        p('Chris Grigg, a software engineer who also runs his own businesses. Most agencies send a list of fixes for your web person. Chris makes the fixes himself, and you deal with him directly.')),
    faqs=[('Do I need a website as a tradesman?', 'You can appear on Google Maps with only a Google Business Profile. A website helps, because Google reads its pages when deciding who is relevant for a search, and a page for each town you cover is one of the strongest signals you can add.'),
          ('How long does SEO take for a trade business?', 'Allow around three months to see the full benefit. Fixes to your profile tend to show first, and reviews and website pages build up over the following months.'),
          ('Is SEO better than paying for leads?', 'They work differently. Lead sites and directories charge for each lead or a membership, and the customer often sees other trades alongside you. Calls from Google Maps come to you directly and do not carry a cost per lead. Many trades use both.')])

PAGES['seo-for-plumbers'] = dict(
    title='SEO for Plumbers: How UK Plumbers Get More Google Maps Calls | Own Search',
    desc='SEO for plumbers in the UK: improve your Google Business Profile, reviews, service pages and local rankings to generate more qualified Map Pack calls.',
    eyebrow='Local SEO for plumbers', h1='SEO for plumbers: how to get more Google Maps calls',
    lead='SEO for plumbers is the work of making a plumbing business easier for Google and nearby customers to understand. It starts with accurate profile information, genuine reviews, clear service pages and a way to measure calls rather than only rankings.',
    kind='Article', date='2026-12-04', updated='4 December 2026',
    body=lambda: (
        h2('What Google needs to understand') +
        p('Google needs clear evidence that the business performs the advertised work, covers the stated area, is available when it says it is and receives recent customer feedback. Your profile and website should tell the same story.') +
        p('Before spending on new content or directory listings, check for mismatches. A profile set to “plumbing” but a website only for bathroom installations creates mixed signals. Outdated hours or an address that does not match other listings can also create confusion.') +
        h2('1. Choose the primary plumbing category carefully') +
        p('For most plumbing businesses, the primary Google Business Profile category is <strong>Plumber</strong>. Add secondary categories only for real services, such as Emergency Plumber, Drainage Service, Boiler Repair Service or Water Damage Restoration Service.') +
        p('Do not add categories simply to appear for every possible search. Reinforce the category with a complete service list and real pages on the website. A category helps establish relevance; it does not guarantee a ranking.') +
        h2('2. Complete the profile around customer decisions') +
        ul(['<strong>Opening and emergency hours:</strong> keep them accurate and update them for holidays.',
            '<strong>Service area:</strong> list only the towns and postcode areas you genuinely cover.',
            '<strong>Services:</strong> describe real jobs, such as leak repair, blocked drains, boiler diagnostics and radiator repairs.',
            '<strong>Photos:</strong> use real vehicles, team members and completed work instead of repeated stock images.',
            '<strong>Contact details:</strong> use one clear customer-facing number and a working website link.']) +
        p('The goal is not to fill every field with keywords. It is to give a customer enough evidence to choose the business confidently.') +
        h2('3. Give emergency and planned work separate answers') +
        p('Emergency searches usually ask whether the plumber can arrive today, whether they cover the postcode and what happens next. A planned bathroom or boiler job asks about scope, qualifications, process and cost.') +
        table(['Search need', 'What the page should answer', 'Best page'],
              [['Emergency plumber near me', 'Availability, postcode coverage, call-out process', 'Emergency plumbing page'],
               ['Blocked drain', 'Common causes, likely action, when to call', 'Drain unblocking page'],
               ['Boiler repair', 'Diagnosis, repair or replacement, qualification', 'Boiler or heating repair page'],
               ['Bathroom plumbing', 'Scope, process, estimate and timeframe', 'Bathroom plumbing page']]) +
        p('A general services page may cover several jobs in a sentence, but it rarely answers these questions as clearly as a focused page. Build useful service pages first, rather than publishing dozens of thin town pages.') +
        h2('4. Build town pages only when they are genuinely useful') +
        p('A location page should explain the services available in that area, the postcode coverage and the useful local details a customer needs. It should not be a repeated generic paragraph with only the town name changed.') +
        p('If a plumber has limited service-area coverage, a clear coverage section on the homepage and main service pages may be enough. If the business has real references or experience in several towns, dedicated pages can support local relevance.') +
        h2('5. Use a consistent review process') +
        p('Recent, genuine reviews support prominence and help customers make a decision. Request feedback after real jobs, ask all suitable customers in the same way and give them a simple route to leave their own review.') +
        p('Do not offer incentives for positive reviews, filter out unhappy customers or create fake feedback. A review system should make honest requesting faster, not turn artificial reviews into customer evidence.') +
        p('A good process asks at a sensible time, leaves the review wording to the customer and replies to relevant positive or negative feedback promptly.') +
        h2('6. Keep business details consistent') +
        p('Use one accurate record of the business name, customer-facing name, phone number, website, address or service area and opening hours. Then check Google, the website, social profiles, Yell, Checkatrade and trade-association listings.') +
        p('Prioritise the listings with the most customer exposure and strongest authority. Bulk directory submissions can create new conflicts rather than fix the original ones.') +
        h2('7. Add local trust signals that are true') +
        ul(['Qualifications and professional memberships',
            'Insurance or public-liability information',
            'Gas Safe registration where relevant',
            'Real work and vehicle photos',
            'Verifiable service-area and operating details',
            'Helpful replies to customer reviews']) +
        p('Do not imply qualifications or memberships that the business does not hold. Trust is more useful than empty phrases such as “the number one local plumber”.') +
        h2('8. Measure calls and qualified enquiries') +
        p('A ranking screenshot is not enough to prove business value. Measure calls, missed calls, direction requests, form submissions, emergency enquiries and jobs booked.') +
        p('Keep a baseline before work begins: current Map Pack positions from several points across the service area, review volume and recency, profile interaction counts, calls and qualified website enquiries. Compare trends over time rather than reacting to one-day changes.') +
        h2('The right order of work') +
        steps(['Fix profile and information conflicts',
               'Choose honest categories and services',
               'Create the strongest service pages',
               'Add useful location detail',
               'Build a compliant review process',
               'Correct priority listings',
               'Measure qualified calls']) +
        p('This avoids the common mistake of publishing many thin town pages while the profile still has the wrong category, incomplete services or no consistent review process.') +
        h2('How long does SEO take for plumbers?') +
        p('Profile edits can be processed quickly, but meaningful local results often take several months. Competition, location, review activity, website quality and the current state of the profile all affect the outcome. No responsible provider can promise a guaranteed Map Pack position.') +
        h2('Do plumbers need a website for local SEO?') +
        p('A verified Google Business Profile can appear without a large website, but the website gives Google and customers room to understand services, areas, qualifications and operating processes. It is usually useful for a plumber covering several services or towns.') +
        h2('Is SEO better than Google Ads for plumbers?') +
        p('They solve different problems. Ads can create calls while the campaign is running. Local SEO takes longer to build but can create durable Map and organic visibility. Many plumbing businesses use both according to season, urgency and budget.') +
        h2('Where to start') +
        p(f'The free <a href="free-local-seo-audit.dc.html">local SEO audit</a> can show whether category selection, reviews, service pages or listing data is holding the profile back. It gives a specific order of work without requiring a purchase first.')),
        faqs=[
            ('How long does SEO take for a plumber?', 'Allow around three months for meaningful movement, but this varies with competition, location and the state of the current profile.'),
            ('How many reviews does a plumber need?', 'There is no universal number. Compare relevant competitors and build a steady flow of genuine reviews rather than manufacturing a sudden increase.'),
            ('Can SEO guarantee an emergency plumber ranking?', 'No. Search location and Google’s algorithm affect visibility. SEO can improve relevance and prominence, but it cannot guarantee a position.'),
            ('Do Google Ads and local SEO compete?', 'No. Ads can bring immediate paid calls while SEO builds organic and Map Pack visibility over time.')
        ])
def h2i(t, anchor):
    return f'      <h2 id="{anchor}" style="scroll-margin-top:80px;font-family:var(--font-heading);font-weight:800;font-size:clamp(24px,2.6vw,30px);line-height:1.2;letter-spacing:-0.015em;margin:44px 0 16px">{t}</h2>\n'


GBP = 'google-business-profile-optimisation.dc.html'

# The setup, verification and optimisation guide lives here. The rename page links to these sections.
PAGES['google-business-profile-optimisation'] = dict(
    title='Google Business Profile Setup & Optimisation | Own Search',
    desc='How to set up, verify and optimise a Google Business Profile in the UK: claim or create it, verification, categories, services and reviews.',
    eyebrow='Google Business Profile', h1='Google Business Profile optimisation: set up, verify and improve your profile',
    lead='Google Business Profile optimisation means setting up, verifying, filling in and correcting your free Google listing, so that Google shows it for the right searches and customers choose it when it appears. This guide covers every step, in order.',
    kind='Service', service='Google Business Profile optimisation', updated=PRICES_UPDATED,
    body=lambda: (
        p('Profile optimisation is part of local SEO: the work that gets a business found by customers nearby, on Google Maps. If you sell online or across the UK, see <a href="seo-services.dc.html">SEO services</a> instead. The profile used to be called Google My Business; <a href="google-my-business-is-now-google-business-profile.dc.html">what changed with the new name</a> is covered separately.') +
        h2('What a well-optimised profile has') +
        ul(['<strong>The right primary category</strong>, plus secondary categories for the other work you do.',
            '<strong>Every service listed</strong>, in the words customers search with.',
            '<strong>An accurate service area or address</strong>, and opening hours that are kept up to date.',
            '<strong>Recent photos</strong> of your work, your premises or your team.',
            '<strong>A steady flow of reviews</strong>, with replies.',
            '<strong>The same name, address and phone number</strong> as your website and other listings.',
            '<strong>No duplicates</strong>: old or second listings for the same business split your reviews and confuse Google.']) +
        h2i('Who can have a profile, including home-based trades', 'eligibility') +
        p("You're eligible if you make in-person contact with customers during stated hours, either at a location or by travelling to them. That covers shopfronts, service-area businesses such as plumbers, electricians and cleaners, home-based businesses, and hybrids that do both. Online-only businesses, lead-generation companies and businesses using only a P.O. box or remote mailbox are generally ineligible.") +
        p(f"If you run a trade from home and customers don't visit, {ext('https://support.google.com/business/answer/2853879?hl=en', 'hide your home address')} and set the business up as a service-area business. Google may still need the real address privately for verification, but it won't show publicly.") +
        h2i('Claim or create your profile', 'claim') +
        p('You either claim an existing listing or create a new one, and both are free. Search your business name and town in Google Maps before you create anything. Google asks for one profile per business in the area it serves, and duplicate profiles can lead to suspension.') +
        h3('Claiming an existing listing') +
        ul(['Sign in to the Google Account you want to manage the business.',
            'Search Google Maps for the exact business name and town.',
            'Select the correct listing, choose <strong>Claim this business</strong>, then <strong>Manage now</strong>.',
            'Pick a verification method Google offers and follow the instructions.'], ordered=True) +
        p(f"If someone else has already verified the listing, choose {ext('https://support.google.com/business/answer/4566671/', 'Request ownership')} instead of creating a new profile. Google sends the request to the current owner. If they don't respond within three days, you may be offered the chance to verify and claim it yourself.") +
        h3('Creating a new profile from scratch') +
        ul(['Sign in to a Google Account, or create one.',
            'Go to business.google.com/add and select <strong>Add your business to Google</strong>.',
            'Enter your business name and choose the most accurate category.',
            'Say whether customers can visit: <strong>Yes</strong> for a staffed shopfront or office, <strong>No</strong> if you travel to them.',
            f"Enter your address or {ext('https://support.google.com/business/answer/9157481', 'service areas (up to 20)')}, then your phone number and website.",
            'Select <strong>Finish</strong>, then choose <strong>Verify now</strong> or <strong>Verify later</strong>.'], ordered=True) +
        p('Take a Leeds electrician with a van and no shopfront. They pick “No” for customer visits and list the postcodes they serve. Their home address stays out of public view.') +
        h2i('Verify your profile', 'verify') +
        p(f"Google decides which {ext('https://support.google.com/business/answer/7107242?hl=en', 'verification methods your profile can use')}. Where it offers more than one, you can choose the one that suits you. To start, open the profile in Search or Maps, select <strong>Get verified</strong> and follow the method Google presents. You may see one or more of these:") +
        ul(["<strong>Phone or SMS:</strong> Google calls or texts a code to the profile's number.",
            "<strong>Email:</strong> a code goes to the business email, if you're eligible.",
            "<strong>Video recording:</strong> you submit one continuous video. According to Google's help pages, review takes up to 5 business days.",
            '<strong>Live video call:</strong> a Google representative joins you in real time, typically through Google Meet.',
            '<strong>Postcard:</strong> a code is mailed to the business address. According to Google, most arrive within 14 days.']) +
        p("Businesses managing 10 or more locations can request bulk verification, but that won't apply to most trades.") +
        h3('What a tradesperson shows on a verification video') +
        p("Show proof that the business exists and that you run it: your branded van, tools, equipment, signage and any business documents. Have these ready beforehand so you aren't hunting for them mid-recording. Google asks for one continuous take, so follow the recording instructions shown during verification.") +
        h3('What to avoid while you wait') +
        p("Don't change the business name, address or category while you wait for a postcard, because that can invalidate the code. If no verification method appears at all, contact Google Business Profile support. Available methods depend on your business, location and account history.") +
        h2i('Choose the right primary category', 'category') +
        p('The primary category is the first thing Google uses to decide which searches your profile can appear for. A profile set to a broad category such as “contractor” will struggle to show for a specific search such as “boiler repair”. It is the most common fault we find, and one of the quickest to fix.') +
        p("So be specific: “Roofing contractor” says far more than “Contractor”. Pick the closest category Google lists for your trade, and describe specialisms such as emergency call-outs in your services and description. Add secondary categories only where they're true for your business.") +
        h2i('List your services and write the description', 'services') +
        p("Add each real service with a short description: boiler repair, rewires, loft conversions, flat roof repairs. Then write a business description in plain English for customers. Don't stuff it with keywords.") +
        h2i('Keep the profile current', 'edit') +
        p(f"Search your business name on Google, select <strong>Edit profile</strong> (or tap <strong>Business</strong> in the Maps app), make your changes and save. You can update {ext('https://support.google.com/business/answer/3039617?hl=en', 'hours, phone, website, photos and description')}, and publish posts for offers or updates. Use real photos of finished jobs. These management features only work once the profile is claimed and verified.") +
        h2i('Ask for reviews and reply to them', 'reviews') +
        p("Send your profile's review link to every customer once a job is finished, not just the ones you know are pleased. Google prohibits offering incentives for reviews and selectively asking only for positive ones, so keep the request honest and consistent. The free <a href=\"google-review-qr-code-generator.dc.html\">review QR code generator</a> turns the link into a code and a card. To reply, open your profile, select <strong>Reviews</strong>, find the review and select <strong>Reply</strong>. Your answer appears beneath it with the label “Response from the owner”.") +
        p("For a negative review, keep it calm and short. Thank them for the feedback, say you're sorry the job fell short, state the facts without arguing, and invite them to contact you directly to put it right.") +
        h2i('The most common profile mistakes', 'mistakes') +
        ul(['<strong>Duplicate listings:</strong> they risk suspension and split your reviews.',
            '<strong>Wrong or too-broad primary category:</strong> it may make it harder for Google to understand which searches you should appear for.',
            '<strong>Home address left public:</strong> a privacy problem for home-based trades.',
            "<strong>Missing services:</strong> customers can't see the jobs you do.",
            '<strong>Thin review volume:</strong> you may look less established than competitors.',
            "<strong>Unanswered reviews:</strong> it can suggest you aren't paying attention.",
            '<strong>Edits made mid-verification:</strong> they can invalidate a postcard code.']) +
        h2('What the Own Search setup covers') +
        p('The one-off Profile & reviews setup covers your Google Business Profile optimisation (categories, services, service area and photos) and cleaning up duplicate and wrong listings. It is done once, properly, so that any monthly work has something to build on.') +
        p(f'It starts with a <a href="free-local-seo-audit.dc.html">free video audit</a>, so you see what is wrong before you pay for anything. The price is on the {home_link("pricing", "local SEO price list")}, updated {PRICES_UPDATED}, with no VAT to add.') +
        h2('Doing it yourself') +
        p(f'You can do all of this yourself for free. The <a href="how-to-rank-higher-on-google-maps.dc.html">guide to ranking higher on Google Maps</a> puts it in order, and the {home_link("self-check", "free 5-point check")} shows where you stand in a couple of minutes.')),
    faqs=[('Is Google Business Profile free?', 'Yes. Google does not charge for a Business Profile. You only pay if you ask someone to set it up or manage it for you.'),
          ('Why is my Google Business Profile not showing up?', 'The usual reasons are that the profile is not verified, it has been suspended, the primary category does not match the search, there is a duplicate listing, or you are searching from too far away. A new profile can also take a while to appear.'),
          ('What if someone else has claimed my business listing?', 'You can select Request ownership rather than creating a new profile. Google sends your request to the current owner, and if they do not respond within three days, you may be offered the chance to verify and claim it yourself.'),
          ('Can I keep my home address private on my profile?', 'Yes, you can hide your home address if customers do not visit and set up your profile as a service-area business. Google may still need your real address privately for verification.'),
          ('How long do changes to a profile take to show?', 'Most edits appear within a few days. Google reviews some changes, such as a new name, address or category, before publishing them.'),
          ('Can I delete a negative review from my profile?', 'No, you cannot delete reviews, but you can reply to them. Keep your response calm and short, state the facts without arguing and invite the customer to contact you directly.')])


PAGES['free-local-seo-audit'] = dict(
    title='Free Local SEO Audit on Video | Own Search',
    desc='A free local SEO audit for UK small businesses: a 3 to 5 minute video of your Google Business Profile with the fixes in order. No card, no sales call.',
    eyebrow='Free · no card · no sales call', h1='Free local SEO audit, on video',
    lead='Send your business name and town, and Chris records a 3 to 5 minute video of your Google Business Profile: where you rank, what is holding you back, and the fixes in the order to do them. It arrives within 72 hours and is yours to keep.',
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
        ul(['A screen-recorded video of 3 to 5 minutes, with no jargon.',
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
            '<strong>Ask every customer for a review.</strong> New reviews, arriving regularly, count for more than a large number of old ones. Reply to them. The <a href="google-review-calculator.dc.html">Google review calculator</a> shows how many you need to lift your rating.',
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
    lead='Own Search charges £495 for a one-off Google Business Profile setup and £495 a month for ongoing local SEO, the work that gets a business found on Google Maps, with a free video audit first and no contract. Across the UK, one agency guide puts typical local SEO packages at roughly £400 to £2,500 a month.',
    kind='Article', updated=PRICES_UPDATED, modified='2026-12-11',
    body=lambda: (
        p('This guide covers local SEO only: getting a business with customers nearby into Google Maps and the local results. SEO for a website that sells online or across the UK is a different service, with its own prices on the <a href="seo-services.dc.html">SEO services</a> page.') +
        h2('Own Search local SEO prices') +
        p(f'The free video audit, the one-off Profile &amp; reviews setup, the monthly Local growth plan and local websites are on the {home_link("pricing", "local SEO price list")}, with what each one includes. Prices were last updated on {PRICES_UPDATED}. There is no VAT to add: the price you see is the price you pay.') +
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
        p('The <a href="free-local-seo-audit.dc.html">free video audit</a> shows what is wrong and what it would take to fix, before you spend anything.') +
        p('To see whether a monthly fee would pay for itself, the <a href="customer-lifetime-value-calculator.dc.html">customer value calculator</a> works out what one new customer is worth to you.')),
    faqs=[('Is local SEO a one-off cost or monthly?', 'Both exist. Fixing your Google Business Profile is a one-off job. Earning reviews, adding website pages and building links is ongoing, which is why most local SEO is charged monthly.'),
          ('Can I do local SEO myself for free?', 'Yes. A Google Business Profile is free and most of the basics need time, not money. Paying someone makes sense when you do not have the time or the profile is not improving.'),
          ('Is cheap local SEO worth it?', 'Be careful with very cheap monthly packages. Ask exactly what is done each month and how results are reported. Bought reviews or bulk low-quality links can get a profile suspended.')])

PAGES['best-value-local-seo-services'] = dict(
    title='Which Local SEO Services Offer the Best Value? | Own Search',
    desc='Which local SEO services give a single-location business the best value: what to buy first, what UK agencies charge, and what to check before you sign.',
    eyebrow='Blog', h1='Which Local SEO Services Offer the Best Value for a Single-Location Business?',
    lead='For most single-location businesses, the best value comes from Google Business Profile optimisation, review management and consistent business listings. Local landing pages and ongoing agency support are worth paying for too, but usually once those foundations are fixed.',
    kind='Article', date='2026-12-01', modified='2026-12-11', updated=PRICES_UPDATED, faq_title='Frequently asked questions',
    body=lambda: (
        p(f'This article is about local SEO for a business with one location: getting found by customers nearby on Google Maps and in local results. The prices it quotes are other UK providers’ published ranges, not Own Search prices, which are on the {home_link("pricing", "local SEO price list")}.') +
        p('Your priorities shift with your existing gaps and how tough your local competition is. A plumber in a quiet town needs different work from a dentist in a major city. This article ends with a way to find your own gaps before you spend anything.') +
        takeaways([('Foundations first:', 'Profile optimisation, reviews and listings are a sensible place to start, because they target the basics that local searchers see first.'),
                   ('Retainers need a reason:', 'Pay for ongoing support when competition or a lack of time justifies it.'),
                   ('Scope beats price:', 'Compare what each package includes, not the headline monthly fee.'),
                   ('Check the exit:', 'Own your accounts and know your cancellation terms before you sign.'),
                   ('Audit before spending:', "Find your actual gaps first, so you don't pay for the wrong service.")]) +
        h2('Which local SEO services give a single-location business the most for its money?') +
        p('Three services usually give the most for the money: Google Business Profile optimisation, review management and listings clean-up. They target high-intent local searches and are relatively cheap to maintain.') +
        h3('Start with Google Business Profile optimisation') +
        p('Your profile is usually the most important local visibility asset you have. Get the primary category right, complete the services list, keep hours current, add quality photos and update it regularly. Our guide to <a href="google-business-profile-optimisation.dc.html">Google Business Profile optimisation</a> covers each part.') +
        p("Prominent placement in the Google Maps top three can bring you more calls and direction requests. Sitting lower doesn't shut you out, since organic results and other channels also generate leads, but a weak profile does hand attention to competitors.") +
        h3('Review management comes next') +
        p('Ask all your customers for honest reviews consistently, rather than only those you expect to be happy, and respond professionally to every one. Never incentivise or fabricate reviews. It damages trust and puts your profile at risk.') +
        p('If competitors above you have noticeably more reviews, closing that gap may be a useful priority, because the fix is a process rather than a project.') +
        h3('Consistent business listings protect the foundations') +
        p('Your name, address and phone number should match across directories, industry sites and local organisations. Cleaning up inconsistent listings beats paying for mass-produced directory submissions, which add volume rather than accuracy.') +
        h3('The recommended order of spend') +
        p('Work through this sequence, and skip ahead only with a good reason:') +
        steps(['Google Business Profile', 'Reviews', 'Citation clean-up', 'Core service and location pages', 'Local links and ongoing measurement']) +
        p('Skipping ahead to link building while your profile has the wrong category is how budgets get wasted.') +
        h2('How do local landing pages and ongoing agency support compare?') +
        p("Both add value, but they tend to pay off later than the foundations. Useful service pages can be a strong investment, and they work best alongside a well-maintained profile. A retainer works when you can't, or shouldn't, do the work yourself.") +
        h3('What local landing pages actually add') +
        p('Service and location pages give Google and customers distinct, useful content about what you do and where. Build them only for areas you genuinely serve, and avoid near-duplicate city pages that swap one place name for another.') +
        h3('When ongoing agency support earns its fee') +
        p('A retainer pays off in competitive markets, or where you lack the time for regular profile management, local content, link building and reporting. If your market is quiet and your gaps are small, a one-off fix is an option worth considering before you commit to a monthly fee.') +
        h3('Comparison table: where each service sits on value') +
        p('The cost levels, speeds and risks below are general guides to help you prioritise. They are not guarantees, and results vary by market and provider.') +
        table(['Service', 'Typical cost level', 'Speed of impact', 'Best suited to', 'Risk of wasted spend'],
              [['Google Business Profile optimisation', 'Low', 'Often quicker', 'Almost every single-location business', 'Low'],
               ['Review management', 'Low to medium', 'Varies', 'Businesses with fewer or weaker reviews than rivals', 'Low'],
               ['Listings clean-up', 'Low', 'Varies', 'Businesses with inconsistent details', 'Low, unless it becomes bulk submissions'],
               ['Local landing pages', 'Medium', 'Often slower', 'Firms with several services or genuine service areas', 'Medium, high if pages are duplicates'],
               ['Ongoing agency support', 'Highest', 'Gradual', 'Competitive markets or time-poor owners', 'Medium to high without clear deliverables']]) +
        h2('What does local SEO cost in the UK and what should be included?') +
        p('Published UK ranges overlap because each provider is describing a different level of work. Grouped by what the fee buys, they look like this:') +
        table(['Level of work', 'What it usually covers', 'Published range', 'Source'],
              [['Overall', 'Most single-location local SEO', '£300 to £1,500 a month', 'Get-Found'],
               ['Basic', 'Profile work, citations, review support and reporting', '£300 to £600 a month', 'Maps SEO'],
               ['Hands-on', 'Regular management, local content, website improvements and some links', '£500 to £1,000 a month', 'Nexranking'],
               ['Competitive', 'Major cities and sectors such as legal, dental or healthcare', '£1,000 to £1,500 or more a month', 'Grwthhub'],
               ['Freelance', 'Work charged by the hour', '£30 to £100 an hour', 'Boltclicks']]) +
        p(f'These are each provider’s published figures when this article was written, so check current prices and whether VAT applies before you compare quotes. What the fee includes matters more than the number itself. Own Search’s own local SEO prices are on the {home_link("pricing", "local SEO price list")}.') +
        h3('What published packages include') +
        p('The difference lies in whether profile management, reviews, service pages, citations, link building, call tracking and reporting are included or charged extra. Line up two quotes against that list and the real price gap appears. For a single-location business with a weak profile and few reviews, an entry package that covers those basics is likely to be better value than a larger plan. A firm in a competitive market that needs fresh pages and links is more likely to see the extra work in a growth-level package pay off.') +
        h3('Why very cheap packages disappoint') +
        p('Maps SEO says packages of around £50 to £200 a month often mean automated directory submissions and basic reporting rather than substantial work. You pay little, but you also buy little. If a price looks very low, ask what specific work is done each month and what the report will show.') +
        h2('How can you judge whether a local SEO service will pay for itself?') +
        p('Run a break-even calculation, track outcomes that reflect real business, and check the evidence behind any provider.') +
        h3('Work out a simple return calculation') +
        p("Break-even depends on the profit you make from each job, not the job's full value. Take the job price and subtract the direct costs of doing it, such as materials, labour and travel. What remains is the contribution each extra job adds. Then divide your monthly fee by that figure.") +
        p(f'Then ask whether your improved visibility could realistically bring you that many extra enquiries. Acute SEO says {ext("https://www.getrankonmap.com/blog/how-long-to-rank-in-the-map-pack", "reaching the top three")} usually takes about three to six months of consistent work, though timelines vary by competition and rankings are never guaranteed, so judge the fee over a sensible period.') +
        h3('Track outcomes that matter') +
        p("Rankings alone don't pay the bills. Agree these measures at the start:") +
        ul(['Phone calls and form submissions', 'Direction requests and bookings', 'Google Business Profile interactions',
            'Rankings for agreed service-and-location searches, measured from several points across your service area']) +
        h3('Check reviews and evidence properly') +
        p("Give more weight to independent platforms such as Clutch, Google and G2 than to testimonials on an agency's own site. Value can vary widely by provider, and some reviewers on those platforms allege billing problems after cancellation. Treat those as reviewers' claims rather than verified findings, and read several reviews before drawing conclusions. A useful way to test a provider is to look for measurable results over around six months, although the right timeframe depends on your market.") +
        h2('What contract terms and hidden fees should you check before you sign?') +
        p('Insist on a written scope, clear ownership of your accounts and a straightforward exit. Treat vague deliverables and guaranteed rankings as warning signs.') +
        h3('Scope, term and cancellation') +
        p(f'Ask for specific monthly deliverables rather than “SEO services”. Find out whether the agreement is month to month or fixed term, and check the {ext("https://localpanda.ai/blog/how-to-choose-a-local-seo-agency/", "notice period, auto-renewal and any early-termination fee")}. No one can guarantee rankings, so walk away from anyone who does. Also ask whether they work with competitors in your area.') +
        h3('Ownership and access') +
        p('You should own the domain, website, Google Business Profile, Analytics and Search Console, with the provider holding delegated access only. Confirm what you keep if you cancel: content, account access, listings, data and website changes.') +
        h3('Reporting and extra costs') +
        p('Require a monthly report with a work log and business outcomes, and ask for a sample before signing. Then ask for an itemised list of extras. Common ones are setup fees, content and photography, web development, software and call tracking, link building and ad spend.') +
        p('Use this as your test question: “What will we receive each month, what costs extra, what will the report show, and what do we keep if we cancel?”') +
        h2('Where should you start? A free video audit from Own Search') +
        p('Start with an audit. It shows which of the services above you need before you pay for any of them.') +
        h3('Why an audit comes before any retainer') +
        p("The cheapest way to avoid paying for the wrong service is to find your actual gaps first. Your priorities depend on your existing profile and on who you're competing against.") +
        h3('What the Own Search video audit covers') +
        p('We record a <a href="free-local-seo-audit.dc.html">free, personalised 3 to 5 minute video teardown</a> of your Google Business Profile and deliver it within 72 hours. It covers three things:') +
        ul(['A local ranking comparison of your visibility across town against the top three competitors',
            'A review of your categories, services and review gaps',
            'A prioritised list of fixes, in the order you should implement them']) +
        h3('Flexible support if you want it') +
        p("You can fix things yourself using the list. If you'd rather have help, we offer flexible local SEO support with no long-term contract. Either way, the audit needs no contract, so you can request it and decide afterwards.") +
        h2('Conclusion: spend on the foundations first, then scale') +
        p(f'The best value for a single-location business is Google Business Profile optimisation, {ext("https://www.pinnacles.ai/blog/local-seo-for-small-business", "review management and consistent listings")} first. Add landing pages and ongoing support where your competition justifies the cost.') +
        p(f'Before you sign anything, run three checks: an itemised scope, measurable outcomes and a clean exit. Then {home_link("book", "claim your free Own Search video audit")} and see which fixes will move the needle for your business.')),
    faqs=[('Can I improve my local SEO without signing a long-term contract?', 'Yes, you can fix your local SEO gaps yourself or choose flexible support without a long-term contract. We offer a free video audit with a prioritised list of fixes, so you can decide what to do afterwards.'),
          ('How long does local SEO take to show results?', 'Local SEO timelines vary by competition, and rankings are never guaranteed. Acute SEO says reaching the top three usually takes about three to six months of consistent work.'),
          ('Should I offer customers an incentive to leave a review?', 'No, you should never incentivise or fabricate reviews. Ask all your customers for honest reviews consistently and respond professionally to every one.'),
          ('How do I calculate how many extra jobs I need to cover my SEO fee?', 'Divide your monthly SEO fee by the contribution from each extra job. To find that contribution, subtract direct costs such as materials, labour and travel from the job price.')])


# The rename page: the 2021 name change and today's terminology only. Setup steps link to the guide above.
PAGES['google-my-business-is-now-google-business-profile'] = dict(
    title='Google My Business Is Now Google Business Profile | Own Search',
    desc='Google My Business was renamed Google Business Profile in November 2021. What changed, what the old names mean now, and whether you need to do anything.',
    eyebrow='Blog', h1='Google My Business Is Now Google Business Profile: What UK Businesses Need to Know',
    lead="Google My Business (GMB) was renamed Google Business Profile on 4 November 2021. It's the same free listing on Google Search and Google Maps, and a profile set up under the old name carried straight over. This page explains what changed and what the old names mean now.",
    kind='Article', date='2026-12-01', modified='2026-12-11', updated='11 December 2026', faq_title='Frequently asked questions',
    body=lambda: (
        p("We're Own Search, a local SEO agency that works with UK small businesses and trades. Plenty of business owners, suppliers and older guides still call it GMB, so here is what the change means in practice.") +
        takeaways([('Same product:', 'Google My Business and Google Business Profile are one tool. “GMB” is just the old name.'),
                   ('Nothing to redo:', 'A profile claimed and verified under the old name kept its reviews, photos and verification.'),
                   ('No separate app:', 'The Google My Business app was retired in 2022. You edit the profile in Google Search or the Google Maps app.'),
                   ('Many locations:', 'The old dashboard is now Business Profile Manager, for businesses with lots of locations.'),
                   ('Setting one up?', f'The steps are in our guide to <a href="{GBP}">Google Business Profile optimisation</a>.')]) +
        h2('Is Google My Business the same thing as Google Business Profile?') +
        p('Yes. Google announced the rename on 4 November 2021, and the two names refer to one product. Google Business Profile is the free tool for managing how an eligible business appears on Google Search and Google Maps.') +
        h3("What changed with the 2021 rename (and what didn't)") +
        p('The name changed, and management moved into Search and Maps. A single-location business can edit its profile directly there. Older guides, software and suppliers still say “GMB”, but they mean the current profile.') +
        p(f"The Google My Business app went too. Google {ext('https://support.google.com/business/answer/9274959', 'retired it in 2022')}, and the Business tab in the Google Maps app now does most of what it did.") +
        p("Business Profile Manager, the renamed dashboard, is for businesses with many locations, so a one-van electrician doesn't need it.") +
        h2('Old names and what they mean now') +
        table(['Old or everyday name', 'What it means now'],
              [['Google My Business, GMB', 'Google Business Profile: the same free listing'],
               ['Google My Business app', 'Retired in 2022. Use Google Search, or the Business tab in the Google Maps app'],
               ['Google My Business dashboard', 'Business Profile Manager, for businesses with many locations'],
               ['Google listing, Maps listing', 'Everyday names for your Business Profile'],
               ['Google Places', 'An older name for the same listing, from before Google My Business']]) +
        h2('Do you need to do anything because of the rename?') +
        p("No. If you claimed and verified your listing as Google My Business, it is still yours, with the same reviews, photos and verification. The only difference is where you edit it: search your business name on Google, or open the Business tab in the Google Maps app.") +
        p("If you never claimed it, or you are not sure who has access, that is a setup job rather than a rename question.") +
        h2('Setting up or improving your profile') +
        p(f'The practical steps are kept in one place, our guide to <a href="{GBP}">Google Business Profile optimisation</a>:') +
        ul([f'<a href="{GBP}#eligibility">Who can have a profile</a>, including home-based trades',
            f'<a href="{GBP}#claim">Claiming an existing listing or creating a new one</a>',
            f'<a href="{GBP}#verify">Verification</a>: the methods Google offers and what to show on a video',
            f'<a href="{GBP}#category">Choosing the right primary category</a> and <a href="{GBP}#services">listing your services</a>',
            f'<a href="{GBP}#reviews">Asking for reviews and replying to them</a>',
            f'<a href="{GBP}#mistakes">The most common profile mistakes</a>']) +
        h2('Where Own Search can help') +
        p("Our <a href=\"free-local-seo-audit.dc.html\">free, 3 to 5 minute video audit</a> looks at your Google Business Profile, recorded personally and delivered within 72 hours. It compares your visibility across town with the top three competitors, checks your categories, services and reviews, and gives you the fixes in the order to do them.") +
        p(f"There's no contract and no lock-in. You can take the list and do the work yourself, or ask us about local SEO support, which also carries no long-term contract. To request yours, {home_link('book', 'get your free video audit')}.")),
    faqs=[('Is Google My Business still available?', 'Not under that name. Google renamed it Google Business Profile in November 2021 and retired the Google My Business app in 2022. You manage the same profile in Google Search or the Google Maps app.'),
          ('Do I need to verify my profile again because of the rename?', 'No. A profile that was claimed and verified as Google My Business stayed claimed and verified when the name changed.'),
          ('What is Business Profile Manager?', 'It is the renamed Google My Business dashboard. Google keeps it for businesses that manage many locations. A single-location business can manage its profile in Search or Maps instead.'),
          ('Do I need to pay for help with my profile?', 'No, you can claim, verify and manage your profile yourself for free. If you would like a prioritised list of fixes, our free personalised video audit comes with no contract or lock-in.')])


CALC_LABEL = f'display:block;font-size:13px;line-height:18px;letter-spacing:0.04em;text-transform:uppercase;color:color-mix(in srgb,var(--color-text) 75%,transparent);margin:0 0 8px'
CALC_INPUT = 'min-height:44px;font-size:17px;background:var(--band-white)'
CALC_HINT = f'display:block;font-size:13px;line-height:20px;margin:6px 0 0;color:{MUTED}'
CALC_TARGETS = ['4.5', '4.6', '4.7', '4.8', '4.9', '5.0']
CALC_FACT = 'border-top:1px solid var(--color-divider);padding:14px 0'
CALC_FACT_LABEL = f'display:block;font-size:13px;line-height:20px;color:{MUTED}'
CALC_FACT_VALUE = 'display:block;font-family:var(--font-heading);font-weight:800;font-size:16px;line-height:24px'


def review_calculator():
    """The calculator itself. Bindings ({{ ... }}) are filled by CALC_SCRIPT."""
    opts = ''.join(f'              <label class="seg-opt" style="font-size:15px;padding:10px 12px"><input type="radio" name="rc-target" checked="{{{{ tg{i} }}}}" onChange="{{{{ pk{i} }}}}" style="position:absolute;opacity:0" />{t}</label>\n'
                   for i, t in enumerate(CALC_TARGETS))
    return f'''      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:32px clamp(24px,5vw,56px);align-items:start;margin:36px 0 12px">
        <div style="display:grid;gap:24px">
          <div>
            <label for="rc-rating" style="{CALC_LABEL}">Your Google rating now</label>
            <input id="rc-rating" class="input" type="text" inputmode="decimal" autocomplete="off" value="{{{{ rating }}}}" onChange="{{{{ setRating }}}}" style="{CALC_INPUT}" />
            <span style="{CALC_HINT}">Between 1.0 and 5.0, as it shows on your profile</span>
          </div>
          <div>
            <label for="rc-count" style="{CALC_LABEL}">Number of reviews</label>
            <input id="rc-count" class="input" type="text" inputmode="numeric" autocomplete="off" value="{{{{ count }}}}" onChange="{{{{ setCount }}}}" style="{CALC_INPUT}" />
            <span style="{CALC_HINT}">The figure in brackets next to your stars</span>
          </div>
          <div>
            <span id="rc-target-label" style="{CALC_LABEL}">Rating you want to show</span>
            <div class="seg" role="radiogroup" aria-labelledby="rc-target-label" style="background:var(--band-white)">
{opts}            </div>
          </div>
          <div>
            <label for="rc-pace" style="{CALC_LABEL}">New reviews you get each month</label>
            <input id="rc-pace" class="input" type="text" inputmode="numeric" autocomplete="off" value="{{{{ pace }}}}" onChange="{{{{ setPace }}}}" style="{CALC_INPUT}" />
            <span style="{CALC_HINT}">A rough guess is fine. Leave it blank to skip.</span>
          </div>
        </div>
        <div aria-live="polite" style="background:var(--band-beige);border-left:4px solid var(--color-accent);padding:26px 26px 26px">
          <sc-if value="{{{{ showNeed }}}}" hint-placeholder-val="{{{{ true }}}}">
          <div>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:clamp(44px,5vw,64px);line-height:1;color:var(--color-accent);margin:0">{{{{ needed }}}}</p>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:12px 0 0">{{{{ needLine }}}}</p>
            <p style="font-size:15.5px;line-height:26px;margin:12px 0 0;color:{BODY}">{{{{ rangeLine }}}}</p>
          </div>
          </sc-if>
          <sc-if value="{{{{ showDone }}}}" hint-placeholder-val="{{{{ false }}}}">
          <div>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:0">{{{{ doneLine }}}}</p>
            <p style="font-size:15.5px;line-height:26px;margin:12px 0 0;color:{BODY}">Try a higher target. Your rating is only one part of it: how many reviews you have and how recent they are matter too.</p>
          </div>
          </sc-if>
          <sc-if value="{{{{ showError }}}}" hint-placeholder-val="{{{{ false }}}}">
          <p style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:0">{{{{ errorLine }}}}</p>
          </sc-if>
          <div style="margin-top:22px;border-bottom:1px solid var(--color-divider)">
            <sc-if value="{{{{ showPace }}}}" hint-placeholder-val="{{{{ true }}}}">
            <div>
              <div style="{CALC_FACT}"><span style="{CALC_FACT_LABEL}">{{{{ paceLabel }}}}</span><span style="{CALC_FACT_VALUE}">{{{{ paceValue }}}}</span></div>
              <div style="{CALC_FACT}"><span style="{CALC_FACT_LABEL}">At double that pace</span><span style="{CALC_FACT_VALUE}">{{{{ doubleValue }}}}</span></div>
            </div>
            </sc-if>
            <sc-if value="{{{{ showUndo }}}}" hint-placeholder-val="{{{{ true }}}}">
            <div style="{CALC_FACT}"><span style="{CALC_FACT_LABEL}">What one 1-star review costs you</span><span style="{CALC_FACT_VALUE}">{{{{ undoValue }}}}</span></div>
            </sc-if>
          </div>
          <p style="font-size:15.5px;line-height:26px;margin:22px 0 16px;color:{BODY}">Want to see how your reviews compare with the businesses ranking above you? The free video audit shows the gap and what to fix first.</p>
          {home_link("book", "Get my free video audit", "color:var(--color-bg);min-height:44px", "btn btn-primary")}
        </div>
      </div>
'''


# Logic for the calculator page. Google shows the average to one decimal place, so a target of
# 4.8 is met at a true average of 4.75; the rating typed in is itself rounded, hence the range.
CALC_SCRIPT = '''class Component extends DCLogic {
  state = { rating: "4.3", count: "38", target: 3, pace: "2" };

  renderVals() {
    const TARGETS = [4.5, 4.6, 4.7, 4.8, 4.9, 5.0];
    const num = (n) => n.toLocaleString("en-GB");
    const plural = (n, word) => num(n) + " " + word + (n === 1 ? "" : "s");
    const clamp = (x) => Math.min(5, Math.max(1, x));
    // New 5-star reviews needed to lift a true average across n reviews to the threshold.
    const need = (avg, n, threshold) => {
      const a = Math.round(avg * 1000), t = Math.round(threshold * 1000);
      return a >= t ? 0 : Math.ceil((n * (t - a)) / (5000 - t) - 1e-9);
    };
    const duration = (months) => {
      if (months <= 1) return "About a month";
      if (months < 12) return "About " + months + " months";
      const y = Math.floor(months / 12), m = months % 12;
      return "About " + plural(y, "year") + (m ? " and " + plural(m, "month") : "");
    };

    const target = TARGETS[this.state.target];
    const rawRating = parseFloat(this.state.rating), count = parseInt(this.state.count, 10), pace = parseFloat(this.state.pace);
    const vals = {
      rating: this.state.rating, count: this.state.count, pace: this.state.pace,
      setRating: (e) => this.setState({ rating: e.target.value }),
      setCount: (e) => this.setState({ count: e.target.value }),
      setPace: (e) => this.setState({ pace: e.target.value }),
      showNeed: false, showDone: false, showError: false, showPace: false, showUndo: false,
      needed: "", needLine: "", rangeLine: "", doneLine: "", errorLine: "", paceLabel: "", paceValue: "", doubleValue: "", undoValue: ""
    };
    TARGETS.forEach((t, i) => {
      vals["tg" + i] = this.state.target === i;
      vals["pk" + i] = () => this.setState({ target: i });
    });

    if (!(rawRating >= 1 && rawRating <= 5)) {
      vals.showError = true;
      vals.errorLine = "Enter your rating as a number between 1.0 and 5.0.";
      return vals;
    }
    if (!(count >= 1)) {
      vals.showError = true;
      vals.errorLine = "Enter how many reviews you have. It needs to be at least 1.";
      return vals;
    }

    const rating = Math.round(rawRating * 10) / 10;
    const threshold = target - 0.05;
    const likely = need(rating, count, threshold);
    const best = need(clamp(rating + 0.049), count, threshold);
    const worst = need(clamp(rating - 0.05), count, threshold);

    if (rating >= target) {
      vals.showDone = true;
      vals.doneLine = "You already show " + rating.toFixed(1) + ", which meets a target of " + target.toFixed(1) + ".";
    } else {
      vals.showNeed = true;
      vals.needed = num(likely);
      vals.needLine = "more 5-star review" + (likely === 1 ? "" : "s") + " to show " + target.toFixed(1);
      vals.rangeLine = best === worst
        ? "That takes you from " + plural(count, "review") + " to " + num(count + likely) + "."
        : "It could be anywhere from " + num(best) + " to " + num(worst) + ". Google only shows your rating to one decimal place, so the exact number depends on your true average.";
      if (pace > 0) {
        vals.showPace = true;
        vals.paceLabel = "At " + plural(pace, "new review") + " a month";
        vals.paceValue = duration(Math.ceil(likely / pace));
        vals.doubleValue = duration(Math.ceil(likely / (pace * 2)));
      }
    }
    if (rating < 5) {
      vals.showUndo = true;
      vals.undoValue = plural(Math.ceil((rating - 1) / (5 - rating) - 1e-9), "more 5-star review") + " to get your average back to where it is now";
    }
    return vals;
  }
}'''

PAGES['google-review-calculator'] = dict(
    title='Google Review Calculator: 5-Star Reviews Needed | Own Search',
    desc='Free Google review calculator. Enter your rating and review count to see how many 5-star reviews you need to show 4.8, 4.9 or 5.0. No email needed.',
    eyebrow='Free tool · no email needed', h1='Google review calculator: how many 5-star reviews do you need?',
    lead='Type in your Google rating and review count as they show on your profile, then pick the rating you want customers to see. The calculator works out how many new 5-star reviews it takes to get there.',
    kind='Tool', tool='Google review calculator', date='2026-12-08', updated='8 December 2026',
    buttons=False, script=CALC_SCRIPT,
    body=lambda: (
        review_calculator() +
        h2('How the calculator works') +
        p(f'Google says a {ext("https://support.google.com/business/answer/4801187", "review score")} is the average of all the ratings published on Google for a business, and profiles show it to one decimal place. Google does not publish how it rounds, so the calculator assumes ordinary rounding: a true average of 4.75 or more shows as 4.8. Treat the result as a close estimate.') +
        p('The rating you see now is rounded as well. A profile showing 4.3 could be anywhere from 4.25 to just under 4.35, which is why you get a range as well as a single number. Every new review is assumed to be 5 stars. If some are lower, you will need more.') +
        h2('What the number does not tell you') +
        p('A better rating helps customers choose you, but it is not the only thing that counts. New reviews arriving regularly matter as well as the average, and so do your category, your profile and your website. <a href="how-to-rank-higher-on-google-maps.dc.html">How to rank higher on Google Maps</a> covers the rest, in order.') +
        p('Do not buy reviews, and do not ask only your happiest customers. Both break Google\'s rules and can get reviews removed or a <a href="google-business-profile-suspended.dc.html">profile suspended</a>. Ask every customer, and reply to the reviews you get. The <a href="google-review-qr-code-generator.dc.html">review QR code generator</a> gives you a code and a card to ask with.')),
    faqs=[('How many 5-star reviews does it take to cancel out a 1-star review?', 'It depends on your average. At 4.5 it takes seven 5-star reviews to bring the average back to where it was. At 4.8 it takes nineteen. The higher your rating, the more one bad review costs.'),
          ('How does Google work out your star rating?', 'Google says the review score is the average of all the ratings published on Google for the business. Profiles show that average to one decimal place.'),
          ('Why has my rating not changed after a new review?', 'Google says it can take up to two weeks for the review score to update after someone leaves a new review.'),
          ('Can I ask only happy customers for a review?', 'No. Google does not allow businesses to discourage negative reviews or to ask only the customers they expect to be positive. Ask every customer.')])


SUSP_ITEMS = [  # what is true of the profile, detail, the fix, proof to gather
    ('The name on your profile has extra words in it',
     'A town, a service or a slogan added to the real business name, such as “Whitfield Heating Boiler Repair Stroud”.',
     'Change it to the name you really trade under. Google says the name should match the one on your shopfront, website and stationery.',
     'A photo of your signage or van, and a registration or tax document showing the same name.'),
    ('The address is a virtual office, PO box or mailbox',
     'Somewhere you receive post but do not work from.',
     'Google does not accept these. Use the address you really work from. If you travel to your customers, set the profile up as a service-area business.',
     'A utility bill or business document showing the real address.'),
    ('You work at your customers’ premises and your home address is showing',
     'Most trades: plumbers, electricians, roofers and mobile services.',
     'Hide the address and set a service area. Google says a business that travels to its customers should not show its address.',
     'A registration or tax document for the business, and photos of your van, tools or recent jobs.'),
    ('You are based in a shared or co-working office',
     'A desk or a room in a building used by other businesses.',
     'Google only allows this if you have clear signage, see customers there during your opening hours and have your own staff there in those hours. If that is not you, list as a service-area business.',
     'Photos of your signage at the building, and a lease or licence agreement in the business name.'),
    ('There is more than one profile for the business',
     'An old listing, a second one at the same address, or one a past employee set up.',
     'Google allows one profile per business. Decide which is the real one and have the others removed.',
     'Registration and address documents for the profile you are keeping.'),
    ('Your service area is very wide',
     'Whole counties or regions you rarely travel to.',
     'Google says a service area should not stretch more than about two hours’ drive from where you are based. Cut it back to the towns you really cover.',
     'Nothing extra. Fix the area before you appeal.'),
    ('You changed the name, address, phone number or category shortly before the suspension',
     'Including a move to new premises.',
     'Local SEO specialists report that edits to these core details can trigger a review. Check the new details are right and match your website.',
     'Something dated that shows the new details, such as a utility bill or lease at the new address.'),
    ('Someone outside the business manages the profile',
     'An agency, a web designer or a past employee.',
     'Specialists report that a problem with a manager’s Google account can take down the profiles it manages. Check who has access, and ask whether their account has been restricted.',
     'Nothing extra, but appeal from the Google account that owns the profile.'),
]

SUSP_TICK = '''        <button type="button" aria-pressed="{{ @K@.on }}" onClick="{{ @K@.toggle }}" style="width:100%;display:grid;grid-template-columns:26px minmax(0,1fr);gap:18px;align-items:start;text-align:left;background:transparent;border:0;border-top:1px solid var(--color-divider);padding:20px 0;cursor:pointer;font-family:var(--font-body);color:var(--color-text)" style-hover="background:color-mix(in srgb, var(--color-text) 4%, transparent)">
          <span style="width:22px;height:22px;flex:none;border:2px solid var(--color-divider);display:grid;place-items:center;background:{{ @K@.bg }};border-color:{{ @K@.border }}"><span style="display:block;width:6px;height:11px;margin-top:-3px;border-style:solid;border-color:{{ @K@.fg }};border-width:0 2.5px 2.5px 0;transform:rotate(45deg)"></span></span>
          <span>
            <span style="display:block;font-family:var(--font-heading);font-weight:800;font-size:17px;line-height:26px;letter-spacing:-0.01em">@TITLE@</span>
            <span style="display:block;font-size:14px;line-height:24px;margin-top:6px;color:@MUTED@">@DETAIL@</span>
          </span>
        </button>
'''

SUSP_FIX = '''          <sc-if value="{{ @K@.on }}" hint-placeholder-val="{{ false }}">
          <div style="border-top:1px solid var(--color-divider);padding:18px 0">
            <p style="font-family:var(--font-heading);font-weight:800;font-size:17px;line-height:25px;letter-spacing:-0.01em;margin:0">@TITLE@</p>
            <p style="font-size:15.5px;line-height:26px;margin:8px 0 0;color:@BODY@"><strong>Fix:</strong> @FIX@</p>
            <p style="font-size:15.5px;line-height:26px;margin:6px 0 0;color:@BODY@"><strong>Proof to gather:</strong> @PROOF@</p>
          </div>
          </sc-if>
'''


SUSP_REASONS = ['Deceptive content', 'Suspicious activity', 'Quality issues', 'Something else or not sure']

# Help request form under the suspension checklist. Posts to the same Formspree form as the audit request.
SUSP_FORM = '''      <div id="help" style="border:2px solid var(--color-divider);padding:28px clamp(20px,4vw,32px) 30px;margin:28px 0 12px">
        <sc-if value="{{ sent }}" hint-placeholder-val="{{ false }}">
        <div role="status">
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:26px;line-height:34px;letter-spacing:-0.015em;margin:0 0 14px">Got it. I will email you back.</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0;color:@BODY@">Thanks. I have your details and what you ticked. Hold off appealing until you hear from me if you can.</p>
          <p style="font-size:15px;line-height:24px;margin:16px 0 0">Anything to add? Email <a href="mailto:hello@ownsearch.co.uk" style="font-weight:600;white-space:nowrap">hello@ownsearch.co.uk</a>.</p>
        </div>
        </sc-if>
        <sc-if value="{{ notSent }}" hint-placeholder-val="{{ true }}">
        <div>
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:26px;line-height:34px;letter-spacing:-0.015em;margin:0 0 12px">Want help getting your profile back?</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0 0 24px;color:@BODY@">Send me your details and I will look at your profile and email you what I would fix before you appeal. What you ticked above is sent with the form.</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px">
            <label class="field"><span>Your name</span><input class="input" type="text" name="name" autocomplete="name" placeholder="Dan Whitfield" value="{{ fName }}" onChange="{{ setName }}" /></label>
            <label class="field"><span>Your email</span><input class="input" type="email" name="email" autocomplete="email" placeholder="dan@whitfieldheating.co.uk" value="{{ fEmail }}" onChange="{{ setEmail }}" /></label>
            <label class="field" style="grid-column:1/-1"><span>Your business name and town, or your Google Business Profile link</span><input class="input" type="text" placeholder="“Whitfield Heating, Stroud”" value="{{ biz }}" onChange="{{ setBiz }}" /></label>
          </div>
          <div style="margin-top:24px">
            <span id="help-reason-label" style="display:block;font-size:11px;letter-spacing:0.08em;text-transform:uppercase;color:color-mix(in srgb,var(--color-text) 60%,transparent);margin-bottom:10px">What reason did Google give?</span>
            <div class="seg" role="radiogroup" aria-labelledby="help-reason-label" style="flex-wrap:wrap">
@REASONS@            </div>
          </div>
          <div style="margin-top:26px;display:flex;align-items:center;gap:16px;flex-wrap:wrap">
            <button type="button" class="btn btn-primary" style="min-height:44px" disabled="{{ sending }}" onClick="{{ send }}">Ask for help with my suspension</button>
            <sc-if value="{{ sending }}" hint-placeholder-val="{{ false }}"><span role="status" style="font-size:14px;font-weight:600">Sending…</span></sc-if>
          </div>
          <sc-if value="{{ hasError }}" hint-placeholder-val="{{ false }}">
          <div role="alert" style="font-size:15px;line-height:24px;margin:18px 0 0;padding:12px 16px;border:2px solid var(--color-accent-700);color:var(--color-accent-800);background:var(--color-accent-100)">
            <sc-if value="{{ errName }}" hint-placeholder-val="{{ false }}"><span>Please add your name.</span></sc-if>
            <sc-if value="{{ errEmail }}" hint-placeholder-val="{{ false }}"><span>Please add an email address so I know where to reply.</span></sc-if>
            <sc-if value="{{ errBiz }}" hint-placeholder-val="{{ false }}"><span>Please add your business name and town, or your Google Business Profile link.</span></sc-if>
            <sc-if value="{{ errSend }}" hint-placeholder-val="{{ false }}"><span>Sorry, that did not send. Please try again, or email hello@ownsearch.co.uk.</span></sc-if>
          </div>
          </sc-if>
          <p style="font-size:15px;line-height:24px;margin:22px 0 0">Have a question first? Email <a href="mailto:hello@ownsearch.co.uk" style="font-weight:600;white-space:nowrap">hello@ownsearch.co.uk</a>.</p>
        </div>
        </sc-if>
      </div>
'''.replace('@REASONS@', ''.join(f'              <label class="seg-opt"><input type="radio" name="reason" checked="{{{{ rs{i} }}}}" onChange="{{{{ pr{i} }}}}" style="position:absolute;opacity:0" />{r}</label>\n' for i, r in enumerate(SUSP_REASONS)))


def suspension_checklist():
    """The tick list and its result panel. Bindings ({{ ... }}) are filled by SUSP_SCRIPT."""
    def fill(t, i, item):
        title, detail, fix, proof = (esc(x) for x in item)
        for a, b in (('@K@', f'k{i}'), ('@TITLE@', title), ('@DETAIL@', detail), ('@FIX@', fix), ('@PROOF@', proof), ('@MUTED@', MUTED), ('@BODY@', BODY)):
            t = t.replace(a, b)
        return t
    ticks = ''.join(fill(SUSP_TICK, i, it) for i, it in enumerate(SUSP_ITEMS))
    fixes = ''.join(fill(SUSP_FIX, i, it) for i, it in enumerate(SUSP_ITEMS))
    big = 'font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:0'
    return (h2('Tick everything that is true of your profile') +
            f'      <div style="border-bottom:1px solid var(--color-divider);margin:0 0 32px">\n{ticks}      </div>\n'
            '      <div aria-live="polite" style="background:var(--band-beige);border-left:4px solid var(--color-accent);padding:26px 26px 24px;margin:0 0 12px">\n'
            '          <sc-if value="{{ none }}" hint-placeholder-val="{{ true }}">\n          <div>\n'
            f'            <p style="{big}">Nothing ticked yet</p>\n'
            f'            <p style="font-size:15.5px;line-height:26px;margin:12px 0 0;color:{BODY}">Each thing you tick adds a fix and the proof to gather. If none of them apply, your profile may have been caught by an automated check. You can still appeal: gather proof that the business is real and that the details on the profile are accurate.</p>\n'
            '          </div>\n          </sc-if>\n'
            '          <sc-if value="{{ some }}" hint-placeholder-val="{{ false }}">\n          <div style="margin:0 0 20px">\n'
            '            <p style="font-family:var(--font-heading);font-weight:800;font-size:clamp(44px,5vw,64px);line-height:1;color:var(--color-accent);margin:0">{{ count }}</p>\n'
            f'            <p style="{big};margin:12px 0 0">{{{{ countLine }}}}</p>\n'
            '          </div>\n          </sc-if>\n'
            f'{fixes}'
            '      </div>\n' + SUSP_FORM.replace('@BODY@', BODY).replace('@MUTED@', MUTED))


SUSP_SCRIPT = '''class Component extends DCLogic {
  state = { ticks: [@TICKS@], fName: "", fEmail: "", biz: "", reason: 0, sending: false, sent: false, formError: "" };

  send() {
    if (this.state.sending) return;
    const ITEMS = @ITEMS@;
    const REASONS = @REASONS@;
    const name = this.state.fName.trim(), email = this.state.fEmail.trim(), biz = this.state.biz.trim();
    let formError = "";
    if (!name) formError = "name";
    else if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) formError = "email";
    else if (!biz) formError = "biz";
    if (formError) { this.setState({ formError }); return; }
    const ticked = ITEMS.filter((t, i) => this.state.ticks[i]).join("; ") || "Nothing ticked";
    this.setState({ sending: true, formError: "" });
    fetch("https://formspree.io/f/xkjrkqpo", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ name, email, business: biz, reason: REASONS[this.state.reason], ticked, page: "Suspended profile checklist", _subject: "Suspended profile help: " + biz })
    }).then((r) => {
      if (!r.ok) throw new Error("send failed");
      this.setState({ sending: false, sent: true });
    }).catch(() => {
      this.setState({ sending: false, formError: "send" });
    });
  }

  renderVals() {
    const vals = {};
    this.state.ticks.forEach((on, i) => {
      vals["k" + i] = {
        on,
        bg: on ? "var(--color-accent)" : "transparent",
        fg: on ? "var(--color-bg)" : "transparent",
        border: on ? "var(--color-accent)" : "var(--color-divider)",
        toggle: () => this.setState(s => {
          const ticks = s.ticks.slice();
          ticks[i] = !ticks[i];
          return { ticks };
        })
      };
    });
    const count = this.state.ticks.filter(Boolean).length;
    vals.none = count === 0;
    vals.some = count > 0;
    vals.count = String(count);
    vals.countLine = (count === 1 ? "thing" : "things") + " to fix before you appeal";
    const err = this.state.formError;
    Object.assign(vals, {
      fName: this.state.fName, fEmail: this.state.fEmail, biz: this.state.biz,
      setName: (e) => this.setState({ fName: e.target.value }),
      setEmail: (e) => this.setState({ fEmail: e.target.value }),
      setBiz: (e) => this.setState({ biz: e.target.value }),
      send: () => this.send(),
      sending: this.state.sending, sent: this.state.sent, notSent: !this.state.sent,
      hasError: !!err, errName: err === "name", errEmail: err === "email", errBiz: err === "biz", errSend: err === "send"
    });
    @REASON_VALS@.forEach((i) => {
      vals["rs" + i] = this.state.reason === i;
      vals["pr" + i] = () => this.setState({ reason: i });
    });
    return vals;
  }
}'''.replace('@TICKS@', ', '.join(['false'] * len(SUSP_ITEMS))).replace('@ITEMS@', json.dumps([it[0] for it in SUSP_ITEMS], ensure_ascii=False)).replace('@REASONS@', json.dumps(SUSP_REASONS)).replace('@REASON_VALS@', json.dumps(list(range(len(SUSP_REASONS)))))

GOOGLE_SUSPENDED = 'https://support.google.com/business/answer/4569145'
GOOGLE_GUIDELINES = 'https://support.google.com/business/answer/3038177'

PAGES['google-business-profile-suspended'] = dict(
    title='Google Business Profile Suspended? Fix and Appeal Checklist | Own Search',
    desc='Google Business Profile suspended? Tick what applies to your profile to see what to fix, what proof to gather and how to appeal. Free, no email needed.',
    eyebrow='Free tool · no email needed', h1='Google Business Profile suspended: what to fix before you appeal',
    lead='Tick what is true of your profile and the checklist shows what to fix and what proof to gather. Do this before you appeal: an appeal goes better when the problem is already put right.',
    kind='Tool', tool='Google Business Profile suspension checklist', date='2026-12-08', updated='8 December 2026',
    buttons=False, script=SUSP_SCRIPT,
    body=lambda: (
        suspension_checklist() +
        h2('Proof to have ready') +
        p(f'Google’s own {ext(GOOGLE_SUSPENDED, "help page on suspended profiles")} gives these as examples of evidence that strengthens an appeal:') +
        ul(['Official business registration', 'A business licence', 'Tax certificates']) +
        p('It also helps to have a utility bill at the business address and photos of your signage, premises or van. Save everything as files before you start. The older appeal process gave you only 60 minutes to add evidence after submitting, and some of Google’s help pages still describe it that way.') +
        h2('How to appeal') +
        ul(['<strong>Fix the profile first.</strong> Work through anything you ticked above.',
            f'<strong>Open the {ext("https://support.google.com/business/?p=manage_appeals", "Google Business Profile appeals tool")}</strong> while signed in to the Google account that owns the profile.',
            '<strong>Select the suspended profile.</strong> The tool shows the reason Google gives and a link to the policy it says was broken. Read both.',
            '<strong>Submit the appeal and add your evidence</strong> when you are asked for it.',
            '<strong>Wait for the email.</strong> Google says it reviews most appeals within three to five days.',
            f'<strong>If the appeal is not approved</strong>, you can {ext("https://support.google.com/business/contact/local_appeals", "ask Google for an additional review")} and add anything you left out the first time.'], ordered=True) +
        p('Do not set up a new profile to get round the suspension. Google allows one profile per business, and a second one is likely to be suspended as well.') +
        h2('What the suspension reasons mean') +
        p(f'Google does not publish exactly what each reason covers. The appeals tool links to the policy involved, and the rules themselves are in Google’s {ext(GOOGLE_GUIDELINES, "guidelines for representing your business")}. This is how local SEO specialists usually read the three most common reasons:') +
        ul(['<strong>Deceptive content.</strong> The profile does not match the real business. Check the name, the address, the category and whether the business is eligible for a profile at all.',
            '<strong>Suspicious activity.</strong> This is usually about the account or recent changes: several edits to core details in a short time, or a problem with the account of someone who manages the profile.',
            '<strong>Quality issues.</strong> The broadest of the three. Work through the whole checklist above.']) +
        h2('Suspended after changing your address') +
        p('A change of address is one of the edits specialists most often see followed by a suspension. If you have really moved, appeal with something dated that shows the business at the new address, such as a utility bill or a lease. If you travel to your customers, hide the address and set a service area instead.')),
    faqs=[('How long does a Google Business Profile appeal take?', 'Google says it reviews most appeals within three to five days and sends one email with the decision.'),
          ('What evidence does Google accept for an appeal?', 'Google gives official business registration, a business licence and tax certificates as examples. A utility bill at the business address and photos of your signage or van also help.'),
          ('What if my appeal is not approved?', 'You can ask Google for an additional review using its appeals form and add evidence you left out the first time. Fix anything on the profile that breaks the guidelines before you ask.'),
          ('Should I create a new Google Business Profile instead?', 'No. Google allows one profile per business, and a new profile set up to replace a suspended one is likely to be suspended as well.'),
          ('Why was my profile suspended when I did nothing wrong?', 'Google uses automated checks as well as reports from other people, and they can catch genuine businesses. If your profile follows the guidelines, appeal with proof that the business is real and the details are accurate.')])


QR_HEADINGS = ['Leave us a Google review', 'How did we do?', 'Happy with the job?']
QR_BIG = 'font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:0'

QR_TOOL = '''      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:32px clamp(24px,5vw,56px);align-items:start;margin:36px 0 12px">
        <div style="display:grid;gap:24px">
          <div>
            <label for="qr-link" style="@LABEL@">Your Google review link</label>
            <input id="qr-link" class="input" type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="https://g.page/r/…/review" value="{{ link }}" onChange="{{ setLink }}" style="@INPUT@" />
            <span style="@HINT@">From Read reviews, then Get more reviews, in your Business Profile. A Place ID works too.</span>
          </div>
          <div>
            <label for="qr-biz" style="@LABEL@">Business name for the card</label>
            <input id="qr-biz" class="input" type="text" autocomplete="organization" placeholder="Whitfield Heating" value="{{ biz }}" onChange="{{ setBiz }}" style="@INPUT@" />
          </div>
          <div>
            <span id="qr-heading-label" style="@LABEL@">Line above the code</span>
            <div class="seg" role="radiogroup" aria-labelledby="qr-heading-label" style="background:var(--band-white);display:grid">
@HEADINGS@            </div>
          </div>
        </div>
        <div aria-live="polite" style="background:var(--band-beige);border-left:4px solid var(--color-accent);padding:26px">
          <span style="@LABEL@">Card preview</span>
          <div style="background:#fff;box-shadow:0 1px 2px rgba(0,0,0,0.06),0 8px 24px rgba(0,0,0,0.08);width:min(100%,240px);aspect-ratio:105/148;margin:4px 0 0;padding:22px 18px 16px;display:flex;flex-direction:column;align-items:center;text-align:center;box-sizing:border-box">
            <p style="font-family:var(--font-heading);font-weight:800;font-size:12px;line-height:16px;margin:0;color:#111;overflow-wrap:anywhere">{{ bizShow }}</p>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:19px;line-height:22px;letter-spacing:-0.01em;margin:10px 0 0;color:#111">{{ headLine }}</p>
            <div style="flex:1;display:flex;align-items:center;justify-content:center;width:100%;min-height:0">
              <sc-if value="{{ ok }}" hint-placeholder-val="{{ false }}">
              <div role="img" aria-label="QR code for your Google review link" style="width:150px;max-width:100%;aspect-ratio:1;background-color:#fff;background-size:contain;background-repeat:no-repeat;image-rendering:pixelated;background-image:url({{ qrSrc }})"></div>
              </sc-if>
              <sc-if value="{{ noCode }}" hint-placeholder-val="{{ true }}">
              <div style="width:150px;max-width:100%;aspect-ratio:1;border:2px dashed color-mix(in srgb,#111 22%,transparent);display:flex;align-items:center;justify-content:center;padding:12px;box-sizing:border-box;font-size:12px;line-height:17px;color:color-mix(in srgb,#111 55%,transparent)">Your QR code appears here</div>
              </sc-if>
            </div>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:10px;line-height:14px;margin:0;color:#111">Scan with your phone camera</p>
          </div>
          <sc-if value="{{ empty }}" hint-placeholder-val="{{ true }}">
          <p style="font-size:15.5px;line-height:26px;margin:20px 0 0;color:@BODY@">Paste your review link and the code appears on the card. Nothing is sent anywhere: the code is made in your browser.</p>
          </sc-if>
          <sc-if value="{{ bad }}" hint-placeholder-val="{{ false }}">
          <p role="alert" style="font-size:15px;line-height:24px;margin:20px 0 0;padding:12px 16px;border:2px solid var(--color-accent-700);color:var(--color-accent-800);background:var(--color-accent-100)">{{ badLine }}</p>
          </sc-if>
          <sc-if value="{{ ok }}" hint-placeholder-val="{{ false }}">
          <div>
            <p style="font-size:13px;line-height:20px;margin:18px 0 0;overflow-wrap:anywhere;color:@MUTED@">{{ cleanLink }}</p>
            <sc-if value="{{ profileLink }}" hint-placeholder-val="{{ false }}">
            <p style="font-size:14.5px;line-height:24px;margin:10px 0 0;color:@BODY@">This looks like a link to your profile, not to the review box. It will work, but customers have one more tap to make. The link from Get more reviews is better.</p>
            </sc-if>
            <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px">
              <a class="btn btn-primary" href="{{ qrSrc }}" download="google-review-qr-code.png" style="color:var(--color-bg);min-height:44px">Download QR code</a>
              <a class="btn btn-secondary" href="{{ cleanLink }}" target="_blank" rel="noopener" style="color:var(--color-text);min-height:44px;background:var(--band-white)">Test the link</a>
            </div>
          </div>
          </sc-if>
        </div>
      </div>
      <div id="card" style="scroll-margin-top:80px;background:var(--band-beige);padding:32px clamp(20px,4vw,36px) 34px;margin:40px 0 12px">
        <sc-if value="{{ sent }}" hint-placeholder-val="{{ false }}">
        <div role="status">
          <span style="display:block;font-size:13px;line-height:14px;letter-spacing:0.08em;text-transform:uppercase;color:var(--color-accent-700);margin:0 0 18px">Print-ready card</span>
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:36px;letter-spacing:-0.015em;margin:0 0 14px">Your card is downloading.</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0 0 22px;max-width:56ch;color:@BODY@">It is an A6 image ready to print. Scan it with your own phone before you print a batch. Change the name or the line above and download it again as often as you like.</p>
          <button type="button" class="btn btn-secondary" style="min-height:44px;background:var(--band-white)" onClick="{{ card }}">Download the card again</button>
        </div>
        </sc-if>
        <sc-if value="{{ notSent }}" hint-placeholder-val="{{ true }}">
        <div>
          <span style="display:block;font-size:13px;line-height:14px;letter-spacing:0.08em;text-transform:uppercase;color:var(--color-accent-700);margin:0 0 18px">Free print-ready card</span>
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:36px;letter-spacing:-0.015em;margin:0 0 12px">Get the card in the preview, ready to print.</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0 0 26px;max-width:58ch;color:@BODY@">An A6 card for the counter, the van window or to leave with the customer. Tell me who you are and it downloads straight away. I will email you once to offer a free video audit of your profile.</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px">
            <label class="field"><span>Your name</span><input class="input" type="text" name="name" autocomplete="name" placeholder="Dan Whitfield" value="{{ fName }}" onChange="{{ setName }}" style="background:var(--band-white)" /></label>
            <label class="field"><span>Your email</span><input class="input" type="email" name="email" autocomplete="email" placeholder="dan@whitfieldheating.co.uk" value="{{ fEmail }}" onChange="{{ setEmail }}" style="background:var(--band-white)" /></label>
          </div>
          <div style="margin-top:26px;display:flex;align-items:center;gap:16px;flex-wrap:wrap">
            <button type="button" class="btn btn-primary" style="min-height:44px" disabled="{{ sending }}" onClick="{{ send }}">Download my card →</button>
            <sc-if value="{{ sending }}" hint-placeholder-val="{{ false }}"><span role="status" style="font-size:14px;font-weight:600">Sending…</span></sc-if>
            <span style="font-size:13px;color:@MUTED@">One email. No drip sequence.</span>
          </div>
          <sc-if value="{{ hasError }}" hint-placeholder-val="{{ false }}">
          <div role="alert" style="font-size:15px;line-height:24px;margin:18px 0 0;padding:12px 16px;border:2px solid var(--color-accent-700);color:var(--color-accent-800);background:var(--color-accent-100)">
            <sc-if value="{{ errLink }}" hint-placeholder-val="{{ false }}"><span>Paste your Google review link at the top of the page first.</span></sc-if>
            <sc-if value="{{ errBiz }}" hint-placeholder-val="{{ false }}"><span>Please add your business name. It is printed on the card.</span></sc-if>
            <sc-if value="{{ errName }}" hint-placeholder-val="{{ false }}"><span>Please add your name.</span></sc-if>
            <sc-if value="{{ errEmail }}" hint-placeholder-val="{{ false }}"><span>Please add an email address.</span></sc-if>
            <sc-if value="{{ errSend }}" hint-placeholder-val="{{ false }}"><span>Sorry, that did not send. Please try again, or email hello@ownsearch.co.uk.</span></sc-if>
          </div>
          </sc-if>
        </div>
        </sc-if>
      </div>
'''


def review_qr_tool():
    """The QR generator and the card form. Bindings ({{ ... }}) are filled by QR_SCRIPT."""
    headings = ''.join(f'              <label class="seg-opt" style="font-size:15px;padding:10px 12px{";border-left:none;border-top:1px solid var(--color-divider)" if i else ""}"><input type="radio" name="qr-heading" checked="{{{{ hd{i} }}}}" onChange="{{{{ ph{i} }}}}" style="position:absolute;opacity:0" />{esc(t)}</label>\n'
                       for i, t in enumerate(QR_HEADINGS))
    t = QR_TOOL
    for a, b in (('@HEADINGS@', headings), ('@LABEL@', CALC_LABEL), ('@INPUT@', CALC_INPUT), ('@HINT@', CALC_HINT), ('@BIG@', QR_BIG), ('@BODY@', BODY), ('@MUTED@', MUTED)):
        t = t.replace(a, b)
    return t


# Logic for the QR generator. The code is drawn in the browser with vendor/qrcode.js and holds the
# review link itself, so it does not depend on this site once it is printed.
QR_SCRIPT = '''class Component extends DCLogic {
  state = { link: "", biz: "", heading: 0, fName: "", fEmail: "", sending: false, sent: false, formError: "" };

  // Turn what was pasted into a link. Returns { url, direct } or { error }.
  parse(raw) {
    const text = raw.trim();
    if (!text) return { empty: true };
    if (/^[A-Za-z0-9_-]{20,}$/.test(text)) return { url: "https://search.google.com/local/writereview?placeid=" + text, direct: true };
    let u;
    try { u = new URL(/^https?:\\/\\//i.test(text) ? text : "https://" + text); } catch (e) { u = null; }
    const host = u ? u.hostname.toLowerCase() : "";
    const google = /(^|\\.)google\\.[a-z.]+$/.test(host) || /(^|\\.)(g\\.page|goo\\.gl|g\\.co)$/.test(host);
    if (!u || !google) return { error: "That is not a Google link. Paste the review link from your Business Profile." };
    const direct = /\\/review\\/?$/.test(u.pathname) || /writereview/.test(u.pathname);
    return { url: u.href, direct };
  }

  // Draw the QR code for a link on a canvas, about `size` pixels wide with a quiet border.
  draw(url, size) {
    const qr = qrcode(0, "M");
    qr.addData(url);
    qr.make();
    const n = qr.getModuleCount(), quiet = 4;
    const scale = Math.max(1, Math.floor(size / (n + quiet * 2)));
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = (n + quiet * 2) * scale;
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#000000";
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
      if (qr.isDark(r, c)) ctx.fillRect((c + quiet) * scale, (r + quiet) * scale, scale, scale);
    }
    return canvas;
  }

  // A blob: address for the code image, remade only when the link changes.
  qrSrc(url) {
    if (!this._qr || this._qr.url !== url) {
      if (this._qr) URL.revokeObjectURL(this._qr.src);
      const bin = atob(this.draw(url, 1000).toDataURL("image/png").split(",")[1]);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      this._qr = { url, src: URL.createObjectURL(new Blob([bytes], { type: "image/png" })) };
    }
    return this._qr.src;
  }

  // The A6 card at 300 dpi: business name, the chosen line, the code and a short instruction.
  card() {
    const HEADINGS = @HEADINGS@;
    const parsed = this.parse(this.state.link);
    if (!parsed.url) return;
    const W = 1240, H = 1748, font = (px) => "800 " + px + "px Archivo, system-ui, sans-serif";
    const make = () => {
      const canvas = document.createElement("canvas");
      canvas.width = W; canvas.height = H;
      const ctx = canvas.getContext("2d");
      ctx.fillStyle = "#ffffff"; ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = "#111111"; ctx.textAlign = "center"; ctx.textBaseline = "alphabetic";
      const fit = (text, px, min, y, maxLines) => {
        // shrink until the wrapped text fits the lines allowed, then draw it
        for (; px >= min; px -= 4) {
          ctx.font = font(px);
          const lines = [];
          let line = "";
          text.split(/\\s+/).forEach((word) => {
            const next = line ? line + " " + word : word;
            if (ctx.measureText(next).width > W - 200 && line) { lines.push(line); line = word; } else line = next;
          });
          lines.push(line);
          const wide = lines.some((l) => ctx.measureText(l).width > W - 200);
          if ((lines.length <= maxLines && !wide) || px === min) {
            lines.slice(0, maxLines).forEach((l, i) => ctx.fillText(l, W / 2, y + i * px * 1.12));
            return y + (Math.min(lines.length, maxLines) - 1) * px * 1.12;
          }
        }
        return y;
      };
      const nameEnd = fit(this.state.biz.trim(), 64, 40, 200, 2);
      const headEnd = fit(HEADINGS[this.state.heading], 108, 64, nameEnd + 190, 2);
      const code = this.draw(parsed.url, 860);
      const top = Math.max(headEnd + 90, 600);
      ctx.drawImage(code, (W - code.width) / 2, top);
      ctx.font = font(46);
      ctx.fillText("Scan with your phone camera", W / 2, Math.min(top + code.height + 110, H - 90));
      const a = document.createElement("a");
      a.href = canvas.toDataURL("image/png");
      a.download = "google-review-card.png";
      document.body.appendChild(a); a.click(); a.remove();
    };
    // wait for the page font so the card matches; draw anyway if it cannot load
    if (document.fonts && document.fonts.load) document.fonts.load(font(108)).then(make, make); else make();
  }

  send() {
    if (this.state.sending) return;
    const parsed = this.parse(this.state.link);
    const name = this.state.fName.trim(), email = this.state.fEmail.trim(), biz = this.state.biz.trim();
    let formError = "";
    if (!parsed.url) formError = "link";
    else if (!biz) formError = "biz";
    else if (!name) formError = "name";
    else if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) formError = "email";
    if (formError) { this.setState({ formError }); return; }
    this.setState({ sending: true, formError: "" });
    fetch("https://formspree.io/f/xkjrkqpo", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ name, email, business: biz, review_link: parsed.url, page: "Review QR code generator", _subject: "Review QR card: " + biz })
    }).then((r) => {
      if (!r.ok) throw new Error("send failed");
      this.setState({ sending: false, sent: true });
      this.card();
    }).catch(() => {
      this.setState({ sending: false, formError: "send" });
    });
  }

  renderVals() {
    const parsed = this.parse(this.state.link);
    const err = this.state.formError;
    const vals = {
      link: this.state.link, biz: this.state.biz, fName: this.state.fName, fEmail: this.state.fEmail,
      setLink: (e) => this.setState({ link: e.target.value }),
      setBiz: (e) => this.setState({ biz: e.target.value }),
      setName: (e) => this.setState({ fName: e.target.value }),
      setEmail: (e) => this.setState({ fEmail: e.target.value }),
      empty: !!parsed.empty, bad: !!parsed.error, badLine: parsed.error || "", ok: !!parsed.url, noCode: !parsed.url,
      bizShow: this.state.biz.trim() || "Your business name", headLine: @HEADINGS_JS@[this.state.heading],
      qrSrc: parsed.url ? this.qrSrc(parsed.url) : "", cleanLink: parsed.url || "", profileLink: !!parsed.url && !parsed.direct,
      send: () => this.send(), card: () => this.card(),
      sending: this.state.sending, sent: this.state.sent, notSent: !this.state.sent,
      hasError: !!err, errLink: err === "link", errBiz: err === "biz", errName: err === "name", errEmail: err === "email", errSend: err === "send"
    };
    @HEADING_VALS@.forEach((i) => {
      vals["hd" + i] = this.state.heading === i;
      vals["ph" + i] = () => this.setState({ heading: i });
    });
    return vals;
  }
}'''.replace('@HEADINGS@', json.dumps(QR_HEADINGS)).replace('@HEADINGS_JS@', json.dumps(QR_HEADINGS)).replace('@HEADING_VALS@', json.dumps(list(range(len(QR_HEADINGS)))))

GOOGLE_REVIEW_LINK = 'https://support.google.com/business/answer/16816815'

PAGES['google-review-qr-code-generator'] = dict(
    title='Google Review QR Code Generator: Free Printable Card | Own Search',
    desc='Free Google review QR code generator. Paste your review link to get a QR code and a print-ready card for your counter, van or invoices. Works on a phone.',
    eyebrow='Free tool · the QR code needs no email', h1='Google review QR code generator: make a code and a printable card',
    lead='Paste your Google review link and get a QR code your customers can scan to leave a review. The code is free to download with no email. The A6 card with your business name on it is free too: it asks for your name and email, and I send one follow-up email.',
    kind='Tool', tool='Google review QR code generator', date='2026-12-10', updated='10 December 2026',
    buttons=False, script=QR_SCRIPT, vendor=['qrcode.js'],
    body=lambda: (
        review_qr_tool() +
        h2('Where to find your Google review link') +
        p(f'Google gives every Business Profile its own review link. These are {ext(GOOGLE_REVIEW_LINK, "Google’s steps")}:') +
        ul(['<strong>Go to your Business Profile.</strong> Search for your business name on Google while signed in to the account that manages it.',
            '<strong>Select Read reviews, then Get more reviews.</strong>',
            '<strong>Copy the link</strong> and paste it into the box at the top of this page.'], ordered=True) +
        p('Google shows its own QR code on that screen too, but only in a computer browser. This page works on a phone as well, and gives you a card you can print.') +
        h2('Where to put the code') +
        ul(['<strong>On a card you leave with the customer</strong> when the job is finished, while it is still fresh.',
            '<strong>On invoices, quotes and receipts.</strong>',
            '<strong>In the van window or on the counter.</strong>',
            '<strong>In thank-you emails.</strong> Use the link itself there, not the code.']) +
        p('Scan a printed copy with your own phone before you print a batch.') +
        h2('Ask the right way') +
        p('Ask every customer, not only the ones you expect to be happy, and do not offer anything in return. Google says business owners should not offer incentives for reviews. The <a href="google-review-calculator.dc.html">Google review calculator</a> shows how many 5-star reviews it takes to lift your rating.')),
    faqs=[('Is the QR code free, and will it stop working?', 'It is free. The code holds your Google review link itself and does not pass through this site, so it keeps working for as long as Google keeps your link working.'),
          ('Does Google make its own review QR code?', 'Yes. In your Business Profile, select Read reviews and then Get more reviews. Google shows a link and a QR code there, but the QR code only appears in a computer browser.'),
          ('Can I offer a discount for a review?', 'No. Google says business owners should not offer incentives to customers to leave reviews.'),
          ('What is a Place ID?', 'It is the ID Google gives each place on Google Maps. If you paste a Place ID instead of a link, the tool builds the review link from it.'),
          ('How big should I print the QR code?', 'Bigger is safer. Keep the white border around it, and scan a printed copy with your own phone before you print a batch.')])


# Review removal checker. Each item: what is true of the review, detail, verdict, Google's rule, what to do.
# Verdicts: 'likely' (a named Google rule covers it), 'possible' (covered, but Google weighs the evidence), 'unlikely'.
RR_ITEMS = [
    ('It was written by someone who works or worked for you',
     'A current or former employee, or someone they asked to post it.',
     'likely', 'Conflict of interest. Google does not allow reviews based on current or former employment.',
     'Note when they worked for you, and anything that links the account to them, such as the name or photo on the review.'),
    ('It was written by a competitor',
     'Another business in your trade, or someone connected to one.',
     'likely', 'Conflict of interest. Google does not allow reviews from industry competitors, or reviews posted to damage a rival’s reputation.',
     'Gather anything that links the reviewer to the other business, such as a matching name or photo, or their other reviews.'),
    ('It is meant for a different business',
     'It describes a job you did not do, something you do not sell, or a business with a similar name.',
     'likely', 'Off-topic. Google says a review must reflect a real experience of the business it is posted on.',
     'Note what the review describes that you do not offer, and which business it was probably meant for.'),
    ('It swears or uses obscene language',
     'Even if the rest of the review is a genuine complaint.',
     'likely', 'Obscenity and profanity. Google does not allow profanity or obscenity used to offend or to emphasise criticism.',
     'Take a screenshot of the review before you report it.'),
    ('It threatens, abuses or attacks someone',
     'Threats of harm, abuse aimed at a person, or attacks on someone’s race, religion, sex, disability or similar.',
     'likely', 'Harassment or hate speech. Google removes both.',
     'Take a screenshot. If anyone has been threatened with harm, tell the police as well.'),
    ('It shares someone’s private details',
     'A home address, a personal phone number, or someone’s financial or medical information.',
     'likely', 'Personal information. Google does not allow personal details about other people posted without their consent.',
     'Take a screenshot, and note whose details they are.'),
    ('It is not about their experience with you',
     'Politics, a news story, a rant about something unrelated, or an argument with someone else.',
     'likely', 'Off-topic. Google does not allow political or social commentary or personal rants in reviews.',
     'Take a screenshot of the review before you report it.'),
    ('It contains an advert, a link or a phone number',
     'Promoting another business, a website or a social media account.',
     'likely', 'Advertising and solicitation. Google does not allow promotional content, links, email addresses or phone numbers in reviews.',
     'Take a screenshot of the review before you report it.'),
    ('Several bad reviews arrived at once',
     'A burst of 1-star reviews in a few days, or the same wording from different accounts.',
     'likely', 'Rating manipulation and repetitive content. Google does not allow unusual volumes or patterns of reviews meant to manipulate a rating, or the same content posted from several accounts.',
     'List each review with its date and reviewer name, and report every one of them.'),
    ('Someone wants money to stop or remove bad reviews',
     'A message threatening more bad reviews unless you pay, or offering to take reviews down for a fee.',
     'likely', 'Review extortion. Google has a separate way to report it from its review removal help page.',
     'Do not pay or reply. Keep every message, with the dates.'),
    ('You have no record of them as a customer',
     'No job, quote, call or message under that name, and nothing in the review you recognise.',
     'possible', 'Fake engagement. Google says a review must be based on a real experience. But Google cannot see your records, so this is hard to prove on its own.',
     'Search your records for the name and the date. It is a stronger case alongside another sign on this list.'),
    ('It accuses you of a crime',
     'Fraud, theft or another crime, stated as fact and not just as how they felt.',
     'possible', 'Offensive content. Google does not allow unsubstantiated allegations of criminal wrongdoing. But “they ripped me off” from a real customer often stays up.',
     'Keep the records that show what really happened. Google also has a separate route for legal complaints, such as defamation: take legal advice before you use it.'),
    ('It is a real customer who is unhappy',
     'Even if you think it is unfair, exaggerated or gets the facts wrong.',
     'unlikely', 'Not a policy break. Google says not to report a review just because you disagree with it, and that it does not get involved in disputes between businesses and customers.',
     'Reply calmly and publicly with your side, and offer to put it right. People choosing a business read the reply as well as the review.'),
    ('It is a star rating with no words',
     'Usually one star, with nothing written.',
     'unlikely', 'Usually nothing to judge. Without any words, there is rarely anything in it that breaks Google’s rules.',
     'Unless you can show they were never a customer, the best answer is more new reviews from real customers.'),
]
RR_VERDICT = {'likely': 'Likely breaks Google’s rules', 'possible': 'Might break Google’s rules', 'unlikely': 'Unlikely to be removed'}
RR_VERDICT_COLOUR = {'likely': 'var(--color-accent-700)', 'possible': 'var(--color-text)', 'unlikely': MUTED}

RR_FIX = '''          <sc-if value="{{ @K@.on }}" hint-placeholder-val="{{ false }}">
          <div style="border-top:1px solid var(--color-divider);padding:18px 0">
            <p style="font-size:13px;line-height:18px;font-weight:700;margin:0 0 6px;color:@VCOL@">@VERDICT@</p>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:17px;line-height:25px;letter-spacing:-0.01em;margin:0">@TITLE@</p>
            <p style="font-size:15.5px;line-height:26px;margin:8px 0 0;color:@BODY@"><strong>Google’s rule:</strong> @RULE@</p>
            <p style="font-size:15.5px;line-height:26px;margin:6px 0 0;color:@BODY@"><strong>What to do:</strong> @DO@</p>
          </div>
          </sc-if>
'''

# Help request form under the checker. Posts to the same Formspree form as the audit request.
RR_FORM = '''      <div id="help" style="scroll-margin-top:80px;background:var(--band-beige);padding:32px clamp(20px,4vw,36px) 34px;margin:40px 0 12px">
        <sc-if value="{{ sent }}" hint-placeholder-val="{{ false }}">
        <div role="status">
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:36px;letter-spacing:-0.015em;margin:0 0 14px">Got it. I will email you back.</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0;max-width:58ch;color:@BODY@">Thanks. I have the review and what you ticked. If you have not reported it yet, you can wait until you hear from me.</p>
          <p style="font-size:15px;line-height:24px;margin:16px 0 0">Anything to add? Email <a href="mailto:hello@ownsearch.co.uk" style="font-weight:600;white-space:nowrap">hello@ownsearch.co.uk</a>.</p>
        </div>
        </sc-if>
        <sc-if value="{{ notSent }}" hint-placeholder-val="{{ true }}">
        <div>
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:36px;letter-spacing:-0.015em;margin:0 0 12px">Want a second opinion on the review?</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0 0 26px;max-width:58ch;color:@BODY@">Send me the review and I will email you whether I think it breaks Google’s rules, and how I would word the report. What you ticked above is sent with the form. Only Google can remove a review, so nobody can promise it will come down.</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px">
            <label class="field"><span>Your name</span><input class="input" type="text" name="name" autocomplete="name" placeholder="Dan Whitfield" value="{{ fName }}" onChange="{{ setName }}" style="background:var(--band-white)" /></label>
            <label class="field"><span>Your email</span><input class="input" type="email" name="email" autocomplete="email" placeholder="dan@whitfieldheating.co.uk" value="{{ fEmail }}" onChange="{{ setEmail }}" style="background:var(--band-white)" /></label>
            <label class="field" style="grid-column:1/-1"><span>Your business name and town, or your Google Business Profile link</span><input class="input" type="text" placeholder="“Whitfield Heating, Stroud”" value="{{ biz }}" onChange="{{ setBiz }}" style="background:var(--band-white)" /></label>
            <label class="field" style="grid-column:1/-1"><span>The review: paste it, or give the reviewer’s name and the date</span><textarea class="input" rows="4" value="{{ review }}" onChange="{{ setReview }}" style="background:var(--band-white);resize:vertical;font:inherit;line-height:24px"></textarea></label>
          </div>
          <div style="margin-top:26px;display:flex;align-items:center;gap:16px;flex-wrap:wrap">
            <button type="button" class="btn btn-primary" style="min-height:44px" disabled="{{ sending }}" onClick="{{ send }}">Ask for a second opinion</button>
            <sc-if value="{{ sending }}" hint-placeholder-val="{{ false }}"><span role="status" style="font-size:14px;font-weight:600">Sending…</span></sc-if>
          </div>
          <sc-if value="{{ hasError }}" hint-placeholder-val="{{ false }}">
          <div role="alert" style="font-size:15px;line-height:24px;margin:18px 0 0;padding:12px 16px;border:2px solid var(--color-accent-700);color:var(--color-accent-800);background:var(--color-accent-100)">
            <sc-if value="{{ errName }}" hint-placeholder-val="{{ false }}"><span>Please add your name.</span></sc-if>
            <sc-if value="{{ errEmail }}" hint-placeholder-val="{{ false }}"><span>Please add an email address so I know where to reply.</span></sc-if>
            <sc-if value="{{ errBiz }}" hint-placeholder-val="{{ false }}"><span>Please add your business name and town, or your Google Business Profile link.</span></sc-if>
            <sc-if value="{{ errReview }}" hint-placeholder-val="{{ false }}"><span>Please paste the review, or give the reviewer’s name and the date.</span></sc-if>
            <sc-if value="{{ errSend }}" hint-placeholder-val="{{ false }}"><span>Sorry, that did not send. Please try again, or email hello@ownsearch.co.uk.</span></sc-if>
          </div>
          </sc-if>
        </div>
        </sc-if>
      </div>
'''


def review_removal_checker():
    """The tick list, the verdict panel and the help form. Bindings ({{ ... }}) are filled by RR_SCRIPT."""
    def fill(t, i, item):
        title, detail, verdict, rule, todo = item
        for a, b in (('@K@', f'k{i}'), ('@TITLE@', esc(title)), ('@DETAIL@', esc(detail)), ('@RULE@', esc(rule)), ('@DO@', esc(todo)),
                     ('@VERDICT@', esc(RR_VERDICT[verdict])), ('@VCOL@', RR_VERDICT_COLOUR[verdict]), ('@MUTED@', MUTED), ('@BODY@', BODY)):
            t = t.replace(a, b)
        return t
    ticks = ''.join(fill(SUSP_TICK, i, it) for i, it in enumerate(RR_ITEMS))
    fixes = ''.join(fill(RR_FIX, i, it) for i, it in enumerate(RR_ITEMS))
    big = 'font-family:var(--font-heading);font-weight:800;font-size:22px;line-height:29px;letter-spacing:-0.01em;margin:0'
    small = f'font-size:15.5px;line-height:26px;margin:10px 0 0;color:{BODY}'
    return (h2('Tick everything that is true of the review') +
            f'      <div style="border-bottom:1px solid var(--color-divider);margin:0 0 32px">\n{ticks}      </div>\n'
            '      <div aria-live="polite" style="background:var(--band-beige);border-left:4px solid var(--color-accent);padding:26px 26px 24px;margin:0 0 12px">\n'
            '          <sc-if value="{{ none }}" hint-placeholder-val="{{ true }}">\n          <div>\n'
            f'            <p style="{big}">Nothing ticked yet</p>\n'
            f'            <p style="{small}">Tick what is true of the review and this shows whether Google is likely to remove it, which of Google’s rules applies and what to gather before you report it.</p>\n'
            '          </div>\n          </sc-if>\n'
            '          <sc-if value="{{ vLikely }}" hint-placeholder-val="{{ false }}">\n          <div style="margin:0 0 18px">\n'
            f'            <p style="{big}">Worth reporting to Google</p>\n'
            f'            <p style="{small}">{{{{ likelyLine }}}} Report it once, under the closest reason, then check its status in Google’s Reviews Management Tool.</p>\n'
            '          </div>\n          </sc-if>\n'
            '          <sc-if value="{{ vPossible }}" hint-placeholder-val="{{ false }}">\n          <div style="margin:0 0 18px">\n'
            f'            <p style="{big}">Worth reporting, but it may stay up</p>\n'
            f'            <p style="{small}">What you ticked is covered by Google’s rules, but Google has to be convinced. Report it with the clearest reason you have, and reply to it publicly while you wait.</p>\n'
            '          </div>\n          </sc-if>\n'
            '          <sc-if value="{{ vUnlikely }}" hint-placeholder-val="{{ false }}">\n          <div style="margin:0 0 18px">\n'
            f'            <p style="{big}">This review will probably stay up</p>\n'
            f'            <p style="{small}">Nothing you ticked breaks Google’s rules. A calm public reply and a steady flow of new reviews will do more for you than a report.</p>\n'
            '          </div>\n          </sc-if>\n'
            f'{fixes}'
            '      </div>\n' + RR_FORM.replace('@BODY@', BODY).replace('@MUTED@', MUTED))


RR_SCRIPT = '''class Component extends DCLogic {
  state = { ticks: [@TICKS@], fName: "", fEmail: "", biz: "", review: "", sending: false, sent: false, formError: "" };

  send() {
    if (this.state.sending) return;
    const ITEMS = @ITEMS@;
    const name = this.state.fName.trim(), email = this.state.fEmail.trim(), biz = this.state.biz.trim(), review = this.state.review.trim();
    let formError = "";
    if (!name) formError = "name";
    else if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) formError = "email";
    else if (!biz) formError = "biz";
    else if (!review) formError = "review";
    if (formError) { this.setState({ formError }); return; }
    const ticked = ITEMS.filter((t, i) => this.state.ticks[i]).join("; ") || "Nothing ticked";
    this.setState({ sending: true, formError: "" });
    fetch("https://formspree.io/f/xkjrkqpo", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ name, email, business: biz, review, ticked, page: "Review removal checker", _subject: "Review removal help: " + biz })
    }).then((r) => {
      if (!r.ok) throw new Error("send failed");
      this.setState({ sending: false, sent: true });
    }).catch(() => {
      this.setState({ sending: false, formError: "send" });
    });
  }

  renderVals() {
    const VERDICTS = @VERDICTS@;
    const vals = {};
    this.state.ticks.forEach((on, i) => {
      vals["k" + i] = {
        on,
        bg: on ? "var(--color-accent)" : "transparent",
        fg: on ? "var(--color-bg)" : "transparent",
        border: on ? "var(--color-accent)" : "var(--color-divider)",
        toggle: () => this.setState(s => {
          const ticks = s.ticks.slice();
          ticks[i] = !ticks[i];
          return { ticks };
        })
      };
    });
    const count = (v) => this.state.ticks.filter((on, i) => on && VERDICTS[i] === v).length;
    const likely = count("likely"), possible = count("possible"), unlikely = count("unlikely");
    vals.none = likely + possible + unlikely === 0;
    vals.vLikely = likely > 0;
    vals.vPossible = likely === 0 && possible > 0;
    vals.vUnlikely = likely === 0 && possible === 0 && unlikely > 0;
    vals.likelyLine = likely === 1 ? "One thing you ticked is covered by Google’s review rules." : likely + " things you ticked are covered by Google’s review rules.";
    const err = this.state.formError;
    Object.assign(vals, {
      fName: this.state.fName, fEmail: this.state.fEmail, biz: this.state.biz, review: this.state.review,
      setName: (e) => this.setState({ fName: e.target.value }),
      setEmail: (e) => this.setState({ fEmail: e.target.value }),
      setBiz: (e) => this.setState({ biz: e.target.value }),
      setReview: (e) => this.setState({ review: e.target.value }),
      send: () => this.send(),
      sending: this.state.sending, sent: this.state.sent, notSent: !this.state.sent,
      hasError: !!err, errName: err === "name", errEmail: err === "email", errBiz: err === "biz", errReview: err === "review", errSend: err === "send"
    });
    return vals;
  }
}'''.replace('@TICKS@', ', '.join(['false'] * len(RR_ITEMS))).replace('@ITEMS@', json.dumps([it[0] for it in RR_ITEMS], ensure_ascii=False)).replace('@VERDICTS@', json.dumps([it[2] for it in RR_ITEMS]))

GOOGLE_REVIEW_REMOVAL = 'https://support.google.com/business/answer/4596773'
GOOGLE_REVIEW_POLICY = 'https://support.google.com/contributionpolicy/answer/7400114'
GOOGLE_REVIEWS_TOOL = 'https://support.google.com/business/workflow/9945796'

PAGES['google-review-removal'] = dict(
    title='Google Review Removal: Will Google Take It Down? | Own Search',
    desc='Will Google remove a bad review? Tick what is true of it to see which Google rule applies, what to gather and how to report and appeal. Free, no email needed.',
    eyebrow='Free tool · no email needed', h1='Google review removal: check if Google will take a review down',
    lead='Google only removes reviews that break its rules, not reviews that are just negative. Tick what is true of the review and the checker shows which rule applies, what to gather and how to report it.',
    kind='Tool', tool='Google review removal checker', date='2026-12-15', updated='15 December 2026',
    buttons=False, script=RR_SCRIPT,
    body=lambda: (
        review_removal_checker() +
        h2('How to report a review to Google') +
        p(f'These are the steps on Google’s {ext(GOOGLE_REVIEW_REMOVAL, "help page for reporting reviews")}, checked on 15 December 2026. Sign in to the Google account that manages your Business Profile first.') +
        ul([f'<strong>Open the {ext(GOOGLE_REVIEWS_TOOL, "Reviews Management Tool")}</strong> and confirm the account, or switch to the one that manages the profile.',
            '<strong>Select your business</strong>, then Continue, then Report a new review for removal.',
            '<strong>Select Report next to the review</strong> and choose the reason that fits best.',
            '<strong>Submit it.</strong> Report each review once. Reporting it again does not speed things up.'], ordered=True) +
        p('You can also report a review from your Business Profile: select Read reviews, then the report icon next to the review.') +
        h2('Checking on a report, and appealing') +
        p('Go back to the Reviews Management Tool to see the status. Google says a decision typically takes several days. The status will say one of these:') +
        ul(['<strong>Decision pending.</strong> Google has not looked at it yet.',
            '<strong>Report reviewed – no policy violation.</strong> Google has decided to leave it up.',
            '<strong>Escalated – check your email for updates.</strong> You appealed, and Google will email you the final decision.']) +
        p('If Google leaves a review up, you get one appeal. In the Reviews Management Tool, choose to check the status of a review you reported before, then Appeal eligible reviews. You can appeal up to 10 reviews at a time. Add anything you did not include the first time: this is your last chance.') +
        h2('Should you pay a review removal service?') +
        p('Only Google can remove a review. A removal service reports it through the same tool you can use, against the same rules. A service that knows the rules well can word a report better, but nobody can promise a review will come down.') +
        p('Be wary of anyone who guarantees removal, and never pay someone who contacts you out of the blue offering to take reviews down. That is the review extortion scam Google warns about on its help page.') +
        h2('When the review is staying up') +
        p('Most bad reviews come from real customers and stay. Reply calmly, once, with your side of it and an offer to put things right. People choosing between businesses read the reply as well as the review.') +
        p('Then outweigh it. You can ask the customer to update the review once you have fixed the problem, but you cannot offer anything in return: Google bans incentives for changing or removing a negative review. Ask every customer for a review, and the bad one sinks under the new ones.')),
    faqs=[('Can I delete a Google review myself?', 'No. Only the person who wrote a review can delete it. As the business, you can report it, and Google removes it if it breaks Google’s rules.'),
          ('Will Google remove a review just because it is negative?', 'No. Google says only reviews that break its policies can be removed, and asks businesses not to report a review just because they disagree with it.'),
          ('How long does Google take to decide on a reported review?', 'Google says it typically takes several days, and gives no fixed deadline. You can check the status in the Reviews Management Tool.'),
          ('What if Google says there is no policy violation?', 'You can make a one-time appeal through the Reviews Management Tool, for up to 10 reviews at a time. Google emails you the result.'),
          ('Can I offer a customer something to change a bad review?', 'No. Google does not allow businesses to offer payment, discounts or free goods or services for revising or removing a negative review.')])


# The review tools link to each other as a small cluster, at the end of each tool's page.
REVIEW_TOOLS = [
    ('google-review-calculator', 'Google review calculator', 'how many 5-star reviews it takes to reach the rating you want.'),
    ('google-review-qr-code-generator', 'Review QR code generator', 'a QR code and a printable card that take customers straight to your review box.'),
    ('google-review-removal', 'Review removal checker', 'whether Google is likely to remove a review, and how to report it.'),
]


def review_cluster(current):
    return h2('More free review tools') + ul([f'<a href="{s}.dc.html">{label}</a>: {d}' for s, label, d in REVIEW_TOOLS if s != current])


for _slug, _label, _d in REVIEW_TOOLS:
    PAGES[_slug]['body'] = (lambda body, slug: lambda: body() + review_cluster(slug))(PAGES[_slug]['body'], _slug)


# Customer value calculator. Inputs are typed by the visitor; nothing here is a promised result.
CLV_CALLS = ['1', '2', '3', '5']

CLV_TOOL = '''      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:32px clamp(24px,5vw,56px);align-items:start;margin:36px 0 12px">
        <div style="display:grid;gap:22px">
@FIELDS@          <div>
            <span id="clv-calls-label" style="@LABEL@">If Google Maps brought you this many more calls a week</span>
            <div class="seg" role="radiogroup" aria-labelledby="clv-calls-label" style="background:var(--band-white)">
@CALLS@            </div>
          </div>
        </div>
        <div aria-live="polite" style="background:var(--band-beige);border-left:4px solid var(--color-accent);padding:26px">
          <sc-if value="{{ showError }}" hint-placeholder-val="{{ false }}">
          <p style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:0">{{ errorLine }}</p>
          </sc-if>
          <sc-if value="{{ showResult }}" hint-placeholder-val="{{ true }}">
          <div>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:clamp(44px,5vw,64px);line-height:1;color:var(--color-accent);margin:0">{{ clv }}</p>
            <p style="font-family:var(--font-heading);font-weight:800;font-size:20px;line-height:27px;letter-spacing:-0.01em;margin:12px 0 0">{{ clvLine }}</p>
            <div style="margin-top:22px;border-bottom:1px solid var(--color-divider)">
              <div style="@FACT@"><span style="@FLABEL@">{{ profitLabel }}</span><span style="@FVALUE@">{{ profit }}</span></div>
              <div style="@FACT@"><span style="@FLABEL@">{{ callsLabel }}</span><span style="@FVALUE@">{{ callsValue }}</span></div>
              <div style="@FACT@"><span style="@FLABEL@">Their first jobs alone, in that year</span><span style="@FVALUE@">{{ firstYear }}</span></div>
              <div style="@FACT@"><span style="@FLABEL@">{{ spendLabel }}</span><span style="@FVALUE@">{{ spendValue }}</span></div>
            </div>
            <p style="font-size:14px;line-height:22px;margin:16px 0 0;color:@MUTED@">The extra calls are your own guess, not a forecast. Nobody can promise a number of calls from Google Maps.</p>
          </div>
          </sc-if>
        </div>
      </div>
      <div id="audit" style="scroll-margin-top:80px;background:var(--band-beige);padding:32px clamp(20px,4vw,36px) 34px;margin:40px 0 12px">
        <sc-if value="{{ sent }}" hint-placeholder-val="{{ false }}">
        <div role="status">
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:36px;letter-spacing:-0.015em;margin:0 0 14px">Got it. Your video audit is on its way.</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0;max-width:58ch;color:@BODY@">It arrives in your inbox within 72 hours. Your numbers from the calculator came with your request, so I can talk about what more calls would be worth to you.</p>
        </div>
        </sc-if>
        <sc-if value="{{ notSent }}" hint-placeholder-val="{{ true }}">
        <div>
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:36px;letter-spacing:-0.015em;margin:0 0 12px">Want to know how many calls you are missing?</h2>
          <p style="font-size:16.5px;line-height:28px;margin:0 0 26px;max-width:58ch;color:@BODY@">Send your business name and town, and I will record a 3 to 5 minute video of your Google Business Profile: where you rank across your town, how you compare with the top three, and the fixes in the order to do them. It arrives within 72 hours. Your numbers above are sent with the request.</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px">
            <label class="field"><span>Your name</span><input class="input" type="text" name="name" autocomplete="name" placeholder="Dan Whitfield" value="{{ fName }}" onChange="{{ setName }}" style="background:var(--band-white)" /></label>
            <label class="field"><span>Your email</span><input class="input" type="email" name="email" autocomplete="email" placeholder="dan@whitfieldheating.co.uk" value="{{ fEmail }}" onChange="{{ setEmail }}" style="background:var(--band-white)" /></label>
            <label class="field" style="grid-column:1/-1"><span>Your business name and town, or your Google Business Profile link</span><input class="input" type="text" placeholder="“Whitfield Heating, Stroud”" value="{{ biz }}" onChange="{{ setBiz }}" style="background:var(--band-white)" /></label>
          </div>
          <div style="margin-top:26px;display:flex;align-items:center;gap:16px;flex-wrap:wrap">
            <button type="button" class="btn btn-primary" style="min-height:44px" disabled="{{ sending }}" onClick="{{ send }}">Get my free video audit</button>
            <sc-if value="{{ sending }}" hint-placeholder-val="{{ false }}"><span role="status" style="font-size:14px;font-weight:600">Sending…</span></sc-if>
          </div>
          <sc-if value="{{ hasError }}" hint-placeholder-val="{{ false }}">
          <div role="alert" style="font-size:15px;line-height:24px;margin:18px 0 0;padding:12px 16px;border:2px solid var(--color-accent-700);color:var(--color-accent-800);background:var(--color-accent-100)">
            <sc-if value="{{ errName }}" hint-placeholder-val="{{ false }}"><span>Please add your name.</span></sc-if>
            <sc-if value="{{ errEmail }}" hint-placeholder-val="{{ false }}"><span>Please add an email address so I know where to send the video.</span></sc-if>
            <sc-if value="{{ errBiz }}" hint-placeholder-val="{{ false }}"><span>Please add your business name and town, or your Google Business Profile link.</span></sc-if>
            <sc-if value="{{ errSend }}" hint-placeholder-val="{{ false }}"><span>Sorry, that did not send. Please try again, or email hello@ownsearch.co.uk.</span></sc-if>
          </div>
          </sc-if>
        </div>
        </sc-if>
      </div>
'''

# id, label, hint, prefix/suffix shown in the label, inputmode, default
CLV_FIELDS = [
    ('job', 'Average value of a job (£)', 'What a typical customer pays you for one job', 'decimal', '350'),
    ('per', 'Jobs per customer each year', 'A yearly boiler service is 1. A cleaner every four weeks is 13. A one-off job is 1.', 'decimal', '1'),
    ('years', 'Years a customer stays with you', 'How long they keep coming back. Use 1 for one-off jobs.', 'decimal', '3'),
    ('refs', 'Customers each one refers to you', 'Over those years. 0.5 means one referral for every two customers.', 'decimal', '0.5'),
    ('margin', 'Profit margin (%)', 'What is left of a job’s price after materials, wages and running costs', 'decimal', '40'),
    ('conv', 'Calls that turn into jobs (%)', 'Out of every 10 calls, how many become paid work', 'decimal', '50'),
    ('spend', 'Monthly marketing cost to weigh up (£)', 'What you pay, or are thinking of paying, each month', 'decimal', '500'),
]


def customer_value_tool():
    fields = ''.join(f'''          <div>
            <label for="clv-{k}" style="{CALC_LABEL}">{esc(label)}</label>
            <input id="clv-{k}" class="input" type="text" inputmode="{mode}" autocomplete="off" value="{{{{ {k} }}}}" onChange="{{{{ set_{k} }}}}" style="{CALC_INPUT}" />
            <span style="{CALC_HINT}">{esc(hint)}</span>
          </div>
''' for k, label, hint, mode, _ in CLV_FIELDS)
    calls = ''.join(f'              <label class="seg-opt" style="font-size:15px;padding:10px 12px"><input type="radio" name="clv-calls" checked="{{{{ cl{i} }}}}" onChange="{{{{ pc{i} }}}}" style="position:absolute;opacity:0" />{c}</label>\n'
                    for i, c in enumerate(CLV_CALLS))
    t = CLV_TOOL
    for a, b in (('@FIELDS@', fields), ('@CALLS@', calls), ('@LABEL@', CALC_LABEL), ('@FACT@', CALC_FACT), ('@FLABEL@', CALC_FACT_LABEL),
                 ('@FVALUE@', CALC_FACT_VALUE), ('@BODY@', BODY), ('@MUTED@', MUTED)):
        t = t.replace(a, b)
    return t


CLV_SCRIPT = '''class Component extends DCLogic {
  state = Object.assign(@DEFAULTS@, { calls: 1, fName: "", fEmail: "", biz: "", sending: false, sent: false, formError: "" });

  // Every figure the page shows, or an error. Shared by the panel and the form.
  figures() {
    const CALLS = @CALLS@;
    const n = (k) => parseFloat(String(this.state[k]).replace(/[£,%\\s]/g, ""));
    const job = n("job"), per = n("per"), years = n("years"), refs = n("refs") || 0, margin = n("margin"), conv = n("conv"), spend = n("spend") || 0;
    if (!(job > 0)) return { error: "Enter what a typical job is worth, in pounds." };
    if (!(per > 0)) return { error: "Enter how many jobs a customer gives you each year. Use 1 for one-off jobs." };
    if (!(years > 0)) return { error: "Enter how many years a customer stays with you. Use 1 for one-off jobs." };
    if (refs < 0) return { error: "Referrals cannot be below 0." };
    if (!(margin > 0 && margin <= 100)) return { error: "Enter your profit margin as a percentage between 1 and 100." };
    if (!(conv > 0 && conv <= 100)) return { error: "Enter the share of calls that become jobs, between 1 and 100." };
    const jobs = Math.max(1, per * years);
    const clv = job * jobs * (1 + refs);
    const profit = clv * margin / 100;
    const calls = CALLS[this.state.calls];
    const customers = calls * 52 * conv / 100;
    return { job, per, years, refs, margin, conv, spend, calls, clv, profit, customers,
             yearValue: customers * clv, yearProfit: customers * profit, firstYear: customers * job };
  }

  send() {
    if (this.state.sending) return;
    const f = this.figures();
    const name = this.state.fName.trim(), email = this.state.fEmail.trim(), biz = this.state.biz.trim();
    let formError = "";
    if (!name) formError = "name";
    else if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) formError = "email";
    else if (!biz) formError = "biz";
    if (formError) { this.setState({ formError }); return; }
    const pounds = (x) => "£" + Math.round(x).toLocaleString("en-GB");
    const numbers = f.error ? "Calculator not filled in" :
      "Job " + pounds(f.job) + ", " + f.per + " a year for " + f.years + " years, " + f.refs + " referrals, " + f.margin + "% margin. " +
      "Customer worth " + pounds(f.clv) + " (" + pounds(f.profit) + " profit). " + f.calls + " more calls a week at " + f.conv + "% = " + Math.round(f.customers) + " customers a year.";
    this.setState({ sending: true, formError: "" });
    fetch("https://formspree.io/f/xkjrkqpo", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ name, email, business: biz, numbers, page: "Customer value calculator", _subject: "Free video audit request: " + biz })
    }).then((r) => {
      if (!r.ok) throw new Error("send failed");
      this.setState({ sending: false, sent: true });
    }).catch(() => {
      this.setState({ sending: false, formError: "send" });
    });
  }

  renderVals() {
    const KEYS = @KEYS@;
    const pounds = (x) => "£" + Math.round(x).toLocaleString("en-GB");
    const plural = (x, w) => x.toLocaleString("en-GB") + " " + w + (x === 1 ? "" : "s");
    const vals = {};
    KEYS.forEach((k) => {
      vals[k] = this.state[k];
      vals["set_" + k] = (e) => this.setState({ [k]: e.target.value });
    });
    @CALL_IDX@.forEach((i) => {
      vals["cl" + i] = this.state.calls === i;
      vals["pc" + i] = () => this.setState({ calls: i });
    });
    const f = this.figures();
    vals.showError = !!f.error;
    vals.showResult = !f.error;
    vals.errorLine = f.error || "";
    if (!f.error) {
      const yrs = f.years === 1 ? "a year" : f.years + " years";
      vals.clv = pounds(f.clv);
      vals.clvLine = "is what one new customer is worth to you over " + yrs + (f.refs > 0 ? ", including the customers they refer." : ".");
      vals.profitLabel = "Your profit from that customer, at " + f.margin + "%";
      vals.profit = pounds(f.profit);
      const cust = Math.round(f.customers);
      vals.callsLabel = "With " + plural(f.calls, "more call") + " a week, and " + f.conv + "% becoming jobs";
      vals.callsValue = "About " + plural(cust, "new customer") + " a year, worth " + pounds(f.yearValue) + " over time (" + pounds(f.yearProfit) + " profit)";
      vals.firstYear = pounds(f.firstYear);
      if (f.spend > 0) {
        const perMonth = f.spend / f.profit;
        vals.spendLabel = "To pay for " + pounds(f.spend) + " a month in marketing";
        const every = Math.floor(1 / perMonth);
        vals.spendValue = every >= 2
          ? "You need one new customer every " + every + " months"
          : "You need about " + plural(Math.max(1, Math.ceil(perMonth)), "new customer") + " a month";
      } else {
        vals.spendLabel = "Monthly marketing cost";
        vals.spendValue = "Add a monthly cost to see how many customers would pay for it";
      }
    }
    const err = this.state.formError;
    Object.assign(vals, {
      fName: this.state.fName, fEmail: this.state.fEmail, biz: this.state.biz,
      setName: (e) => this.setState({ fName: e.target.value }),
      setEmail: (e) => this.setState({ fEmail: e.target.value }),
      setBiz: (e) => this.setState({ biz: e.target.value }),
      send: () => this.send(),
      sending: this.state.sending, sent: this.state.sent, notSent: !this.state.sent,
      hasError: !!err, errName: err === "name", errEmail: err === "email", errBiz: err === "biz", errSend: err === "send"
    });
    return vals;
  }
}'''.replace('@DEFAULTS@', json.dumps({k: d for k, _, _, _, d in CLV_FIELDS})).replace('@KEYS@', json.dumps([f[0] for f in CLV_FIELDS])) \
    .replace('@CALLS@', json.dumps([int(c) for c in CLV_CALLS])).replace('@CALL_IDX@', json.dumps(list(range(len(CLV_CALLS)))))

PAGES['customer-lifetime-value-calculator'] = dict(
    title='Customer Lifetime Value Calculator for Trades | Own Search',
    desc='Free customer lifetime value calculator for trades and local businesses. See what one new customer is worth, and what more calls a week would add up to.',
    eyebrow='Free tool · no email needed', h1='Customer lifetime value calculator: what is one new customer worth?',
    lead='A new customer is worth more than their first job. Put in your own figures to see what one customer is worth over the years, including the people they send your way, and what a few more calls a week would add up to.',
    kind='Tool', tool='Customer lifetime value calculator', date='2026-12-16', updated='16 December 2026',
    buttons=False, script=CLV_SCRIPT,
    body=lambda: (
        customer_value_tool() +
        h2('How the calculator works') +
        p('Customer lifetime value is what a customer pays you over the whole time they use you. The calculator multiplies the value of a job by the number of jobs a customer gives you each year and the number of years they stay. It then adds the customers they refer, assuming each referral is worth the same as the customer who sent them.') +
        p('Profit is that figure multiplied by your margin. The extra calls are your own guess: the calculator turns them into customers using the share of calls that become jobs, and values each one at the same lifetime figure.') +
        p('It is a rough guide. It leaves out price rises, customers who leave early and referrals from referrals. Change the inputs to see which ones move the answer most.') +
        h2('Example figures for different trades') +
        p('These are examples to show how the inputs change, not averages. Use your own records where you can.') +
        ul(['<strong>A heating engineer</strong> might do an annual boiler service, so 1 job a year, for a customer who stays 5 years.',
            '<strong>A window cleaner</strong> might visit every four weeks: 13 jobs a year, worth much less each.',
            '<strong>An emergency plumber</strong> might see a customer once. Then most of the value is in that first job and the referrals.',
            '<strong>A builder</strong> might do one large job and rarely see the customer again, so the job value carries everything.']) +
        h2('What the number tells you about marketing') +
        p('Your profit from one customer is the most you could spend to win a customer without losing money over time. You will want to spend well under it. Comparing it with a monthly marketing cost tells you how many new customers that cost has to bring in to pay for itself.') +
        p(f'It also shows where the value is. If customers come back every year, keeping them and asking for referrals may be worth as much as finding new ones. If most of your work is one-off, every new call counts, and being in the top three on Google Maps matters more. The <a href="local-seo-cost.dc.html">guide to local SEO costs</a> explains what that work costs, and our own prices are on the {home_link("pricing", "price list")}.') +
        h2('How to raise the value of a customer') +
        ul(['<strong>Offer a service plan or a reminder.</strong> An annual service, a check-up or a seasonal reminder turns a one-off job into a repeat one.',
            '<strong>Ask for referrals.</strong> Ask when the job is finished and the customer is happiest.',
            '<strong>Ask for a review at the same time.</strong> The <a href="google-review-qr-code-generator.dc.html">review QR code generator</a> makes a card to leave with the customer.',
            '<strong>Check your prices.</strong> A small rise on every job adds up across every year a customer stays.'])),
    faqs=[('What is customer lifetime value?', 'It is the total a customer pays your business over the whole time they use you, not just their first job. Some versions also count the customers they refer.'),
          ('How do you calculate customer lifetime value?', 'Multiply the value of a typical job by the number of jobs a customer gives you each year, then by the number of years they stay. Multiply by your margin to get profit instead of takings.'),
          ('What is a good customer lifetime value?', 'There is no single good figure: it depends on your trade and your costs. What matters is that your profit from a customer is comfortably more than it costs you to win one.'),
          ('Why use profit and not takings?', 'Takings include materials, wages and running costs. Profit is what is left to pay for marketing, so it is the fairer figure to compare against what you spend to win customers.'),
          ('Does this calculator store my figures?', 'No. The figures stay in your browser unless you send the audit request form, which includes them so the video can talk about your numbers.')])


COMPANY = 'CAG Software Ltd (company number 17370510), registered in England at 19 Lower Heyshott, Petersfield, Hants, GU31 4PZ'
MAIL = '<a href="mailto:hello@ownsearch.co.uk">hello@ownsearch.co.uk</a>'

PAGES['privacy-policy'] = dict(
    title='Privacy Policy | Own Search',
    desc='How Own Search collects, uses and shares personal information, including audit requests and visitor analytics.',
    eyebrow='Last updated 15 December 2026', h1='Privacy Policy',
    lead='This policy explains what information Own Search collects through ownsearch.co.uk and its services, how it is used and who it is shared with.',
    kind='Legal', legal=True, faqs=[],
    body=lambda: (
        p(f'Own Search is owned and operated by {COMPANY}. “We”, “us” and “our” mean CAG Software Ltd. You can contact us at {MAIL}.') +
        h2('1. Information we collect') +
        ul(['<strong>Audit requests.</strong> When you ask for a free video audit we collect your name, your email address, your business name and town or Google Business Profile link, and what you would like us to look at.',
            '<strong>Free tool requests.</strong> When you ask for help through the suspended profile checklist or the review removal checker, we collect your name, your email address, your business name and town or Google Business Profile link, what you ticked and anything you add, such as the review. When you download the printable review card we collect your name, your email address, your business name and your review link.',
            '<strong>Client information.</strong> If you become a client we collect the business details, contact details and billing details we need to do the work and invoice you. With your permission we are given access to accounts such as your Google Business Profile and website.',
            '<strong>Messages.</strong> If you phone or email us, we keep the details you give us so we can reply.',
            '<strong>Visitor analytics, with your consent.</strong> If you accept the banner on this site, three tools switch on. Gojiberry collects technical information such as your IP address, browser and device type and the pages you view, and uses it to identify which companies visit the site. Microsoft Clarity records how visitors use the site, such as the pages viewed, clicks, scrolling and mouse movement, and shows us this as heatmaps and session replays. Google Tag Manager loads Google Analytics, which records the pages you visit, how you arrived and how long you stay, using cookies and your IP address. Advertising cookies stay off. If you decline, none of them loads.',
            '<strong>Technical logs.</strong> The site is hosted on GitHub Pages, which records IP addresses in its server logs for security.']) +
        h2('2. How we use it') +
        ul(['To record and send the video audit you asked for.',
            'To reply to help requests from the free tools, and to send the one follow-up email we say we will send when you download the printable review card.',
            'To provide the services you have bought, to invoice you and to give you support.',
            'To reply to your enquiries.',
            'To understand which companies visit the site and how the site is used, so we can improve it, where you have consented.']) +
        p('We rely on your consent for visitor analytics, on taking steps at your request and performing our contract with you for audits and client work, and on our legitimate interest in running and improving our business for everything else.') +
        h2('3. Sharing') +
        p('We do not sell, trade or rent your personal information. We share it only with the providers we rely on to run the site and deliver our services. Each handles it under its own privacy policy:') +
        ul(['<strong>Formspree</strong>, which delivers the audit request form and the free tool forms to us.',
            '<strong>Gojiberry</strong>, for visitor analytics, only if you accept.',
            f'<strong>Microsoft</strong>, which provides Clarity, only if you accept. See the {ext("https://www.microsoft.com/privacy/privacystatement", "Microsoft Privacy Statement")}.',
            f'<strong>Google</strong>, which provides Tag Manager and Analytics, only if you accept. See the {ext("https://policies.google.com/privacy", "Google Privacy Policy")}.',
            '<strong>GitHub</strong>, which hosts the site.',
            '<strong>Google</strong>, when we work on your Google Business Profile at your request.',
            f'<strong>Reviews Pro AI</strong>, our own review management service, if you choose to use it. It has its own {ext("https://www.reviewsproai.com/privacy-policy", "privacy policy")}.']) +
        h2('4. Cookies and your privacy choices') +
        p('The site stores your answer to the analytics banner in your browser so that it does not ask again. Gojiberry, Microsoft Clarity and Google Analytics use cookies or similar technologies, and only run if you accept. You can change your answer at any time using the <a href="#privacy-choices" data-privacy-choices>Privacy choices</a> link at the bottom of every page.') +
        h2('5. How long we keep it') +
        p('We keep audit requests, free tool requests and enquiries for as long as we need them to deal with your request and any work that follows. We keep client and billing records for as long as the law requires. You can ask us to delete your information at any time.') +
        h2('6. Your rights') +
        p(f'Under UK data protection law you can ask to see the personal information we hold about you, and ask us to correct it, delete it or stop using it. To do so, email {MAIL}. If you are unhappy with how we have handled your information you can complain to the Information Commissioner\'s Office at {ext("https://ico.org.uk", "ico.org.uk")}.') +
        h2('7. Children') +
        p('Our services are for businesses. They are not intended for anyone under 13, and we do not knowingly collect information from children.') +
        h2('8. Changes to this policy') +
        p('We may update this policy. Changes will be posted on this page, and we may email clients about significant changes.') +
        h2('9. Consent') +
        p('By using this site and our services you agree to this policy. If you do not agree, please do not use them.')))

PAGES['terms'] = dict(
    title='Terms and Conditions | Own Search',
    desc='The terms that apply to Own Search local SEO and SEO services: fees, cancellation, the 30-day guarantee, your responsibilities and liability.',
    eyebrow='Last updated 16 December 2026', h1='Terms and Conditions',
    lead='These terms apply when you use ownsearch.co.uk or buy services from Own Search.',
    kind='Legal', legal=True, faqs=[],
    body=lambda: (
        p(f'Own Search is owned and operated by {COMPANY}. “We”, “us” and “our” mean CAG Software Ltd. You can contact us at {MAIL}.') +
        h2('1. The service') +
        p('Own Search provides two services for UK businesses. Local SEO covers a free video audit of your Google Business Profile, a one-off profile setup, ongoing monthly local SEO and local websites. SEO services, for businesses that sell online or beyond one town, cover a free video audit of your website, a one-off SEO audit and fix plan, and ongoing monthly SEO. The current local SEO prices are shown on the <a href="' + HOME_DC + '" data-to="pricing">home page</a>, and the SEO services prices are on the <a href="seo-services.dc.html">SEO services page</a>.') +
        h2('2. Fees, cancellation and refunds') +
        ul(['The video audits are free and carry no obligation.',
            'Each monthly plan, for local SEO or SEO, is billed on a recurring monthly basis. There is no minimum term. You can cancel at any time, and cancellation takes effect at the end of the current billing period.',
            'Each monthly plan has a 30-day money-back guarantee: if you are not happy in your first 30 days, tell us within that time and we will refund your first payment in full.',
            'Apart from that guarantee, we do not offer refunds for part of a billing period, except where the law requires.',
            'The price and payment terms for one-off work, such as the profile setup, the SEO audit and fix plan or a website, are agreed in writing before the work starts.']) +
        h2('3. Results') +
        p('We will carry out the work with reasonable care and skill. Search rankings are decided by Google and other platforms, so we cannot and do not guarantee any ranking, position or number of enquiries. Timescales on this site are estimates.') +
        h2('4. Your responsibilities') +
        ul(['Give us accurate information about your business and the access we need to do the work.',
            'You keep ownership of your own accounts, including your domain, website and Google Business Profile. We hold delegated access only, and you can remove it at any time.',
            "Do not ask us to create fake, incentivised or misleading reviews, to ask only customers you expect to be happy for reviews, or to break the rules of any third-party platform, including Google's. We may stop work for a client who does."]) +
        h2('5. Third-party platforms') +
        p('Our work depends on platforms such as Google. They have their own terms, and we are not responsible for their outages, suspensions or changes to their features, rules or policies.') +
        h2('6. Reviews Pro AI') +
        p(f'Reviews Pro AI is a separate service operated by the same company. If you use it, its own {ext("https://www.reviewsproai.com/tos", "terms of service")} apply to that use.') +
        h2('7. Your information') +
        p('We store the information needed to provide our services. Our <a href="privacy-policy.dc.html">Privacy Policy</a> explains how we handle it.') +
        h2('8. This website') +
        p('The guides and articles on this site are general information, not advice for your particular business, and we do not promise that they are complete or up to date.') +
        h2('9. Disclaimer and liability') +
        p('Our services and this site are provided “as is”. To the extent the law allows, we are not liable for indirect or consequential losses, including lost profit or lost business. Nothing in these terms limits any liability that cannot be limited by law.') +
        h2('10. Governing law') +
        p('These terms are governed by the laws of England and Wales.') +
        h2('11. Changes to these terms') +
        p('We may update these terms. We will tell clients about material changes by email.')))


# ---------------------------------------------------------------------------------------------
# SEO services: a full landing page (hero, offer, pricing, about, audit form), not an article.

SEO_TICK = ('<li style="display:flex;gap:10px;align-items:flex-start"><span style="color:var(--color-accent);padding-top:5px;flex:none">'
            '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="square" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg></span><span>')

SEO_FAQS = [
    ('What is the difference between SEO and local SEO?', 'Local SEO gets a business found by people nearby, mainly on Google Maps, and centres on the Google Business Profile and reviews. SEO gets a website found in the main search results wherever the searcher is, and centres on technical fixes, content and links.'),
    ('How much do SEO services cost for a small business in the UK?', 'Published UK guides put most small businesses at roughly £500 to £2,500 a month. Own Search charges £995 a month for ongoing SEO services and £750 for a one-off audit and fix plan, with a free video audit first. There is no VAT to add. Local SEO for Google Maps is a separate service with its own prices.'),
    ('What do I get in the free SEO audit?', 'A 3 to 5 minute screen-recorded video of your website: the technical problems holding it back, the searches you could be winning, how you compare with the sites ranking above you, and the fixes in the order to do them. It arrives within 72 hours, with no card and no sales call.'),
    ('How long does SEO take to work?', 'Technical fixes can show within weeks. Rankings for competitive searches build more slowly, as content and links accumulate, so allow six to twelve months for the full effect.'),
    ('Is there a contract?', 'No. The monthly plan runs month to month, you can cancel at any time, and it comes with a 30-day money-back guarantee.'),
    ('Do you guarantee rankings?', 'No. Google decides rankings, so nobody can honestly guarantee them. We commit to the work, report what it achieves each month, and you can leave at any time.'),
    ('Which website platforms do you work with?', 'Most of them, including WordPress, Shopify, Wix, Squarespace and custom-built sites. Because Chris is a software engineer, fixes can be made in the code where the platform allows it.'),
    ('Can I have local SEO and SEO together?', 'Yes. Many businesses need both, for example a shop with local customers and an online store. The free video audit shows which will make the bigger difference first.'),
]


def seo_card(label, name, price, unit, blurb, items, primary, accent=False):
    lis = ''.join(SEO_TICK + i + '</span></li>' for i in items)
    border = 'var(--color-accent)' if accent else 'var(--color-divider)'
    btn = 'btn btn-primary' if primary else 'btn btn-secondary'
    color = 'color:var(--color-bg)' if primary else 'color:var(--color-text)'
    return f'''      <article style="border:2px solid {border};padding:28px 24px;display:flex;flex-direction:column;gap:14px;background:var(--band-white)">
        <span style="font-size:12px;line-height:14px;letter-spacing:0.08em;text-transform:uppercase;color:var(--color-accent-700)">{label}</span>
        <h3 style="font-family:var(--font-heading);font-weight:800;font-size:22px;line-height:28px;letter-spacing:-0.01em;margin:0">{name}</h3>
        <p style="margin:0;display:flex;align-items:baseline;gap:6px"><span style="font-family:var(--font-heading);font-weight:800;font-size:40px;line-height:44px;letter-spacing:-0.02em;font-feature-settings:'tnum' 1">{price}</span><span style="font-size:14px;color:{BODY}">{unit}</span></p>
        <p style="font-size:15px;line-height:24px;margin:0;color:{BODY}">{blurb}</p>
        <ul style="list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px;font-size:14.5px;line-height:22px">{lis}</ul>
        <div style="margin-top:auto;padding-top:8px"><a class="{btn}" href="#seo-audit" style="width:100%;{color}">Get my free SEO audit</a></div>
      </article>
'''


def seo_landing():
    H2 = 'font-family:var(--font-heading);font-weight:800;font-size:clamp(28px,3.2vw,40px);line-height:1.12;letter-spacing:-0.015em;margin:0'
    SEC = 'max-width:1200px;margin:0 auto;padding:84px clamp(20px,5vw,72px)'
    STAT_N = 'font-family:var(--font-heading);font-weight:800;font-size:clamp(34px,3.4vw,48px);line-height:56px;color:var(--color-accent);margin:0 0 0 -0.045em'
    STAT_L = f'font-size:13px;line-height:18px;letter-spacing:0.08em;text-transform:uppercase;color:{MUTED};margin:10px 0 0'
    ROW = 'display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px clamp(24px,4vw,72px);align-items:baseline;padding:42px 0'
    ROW_N = "font-family:var(--font-heading);font-weight:800;font-size:15px;line-height:28px;font-feature-settings:'tnum' 1;margin:0;color:var(--color-accent-700)"
    ROW_H = 'font-family:var(--font-heading);font-weight:800;font-size:24px;line-height:28px;letter-spacing:-0.01em;margin:0'
    ROW_P = f'font-size:15.5px;line-height:28px;margin:0;max-width:52ch;color:{BODY}'
    ABOUT_ROW = 'display:flex;flex-wrap:wrap;gap:6px 24px;align-items:baseline;border-top:1px solid var(--color-divider);padding:18px 0'
    ABOUT_L = 'flex:0 0 150px;font-size:13px;line-height:20px;letter-spacing:0.08em;text-transform:uppercase;color:var(--color-accent-700)'
    ABOUT_H = 'font-family:var(--font-heading);font-weight:800;font-size:17px;line-height:26px;margin:0'
    ABOUT_P = f'font-size:15.5px;line-height:26px;margin:6px 0 0;color:{BODY}'
    INBOX = 'display:flex;align-items:baseline;justify-content:space-between;gap:16px;border-bottom:1px solid var(--color-divider);padding:14px 0'
    FREE = '<span style="font-family:var(--font-heading);font-weight:800;font-size:15px">Free</span>'

    def row(n, h, t, first=False):
        top = '' if first else 'border-top:2px solid var(--color-divider);'
        return (f'    <div style="{top}{ROW}">\n      <div><p style="{ROW_N}">{n}</p><h2 style="{ROW_H}">{h}</h2></div>\n'
                f'      <p style="{ROW_P}">{t}</p>\n    </div>\n')

    def about(label, h, t):
        return (f'        <div style="{ABOUT_ROW}">\n          <span style="{ABOUT_L}">{label}</span>\n'
                f'          <div style="flex:1 1 260px;min-width:0"><p style="{ABOUT_H}">{h}</p><p style="{ABOUT_P}">{t}</p></div>\n        </div>\n')

    faqs = ''.join(f'''      <div style="border-top:1px solid var(--color-divider);padding:22px 0">
        <h3 style="font-family:var(--font-heading);font-weight:800;font-size:18px;line-height:26px;letter-spacing:-0.01em;margin:0">{esc(q)}</h3>
        <p style="font-size:15.5px;line-height:26px;margin:8px 0 0;color:{BODY}">{esc(a)}</p>
      </div>
''' for q, a in SEO_FAQS)

    cards = (seo_card('Start here', 'Free SEO audit', '£0', '', 'A 3 to 5 minute video teardown of your website, recorded by me.',
                      ['The technical problems holding your site back', 'The searches you could be winning', 'How you compare with the sites above you', 'In your inbox within 72 hours'], True) +
             seo_card('One-off', 'SEO audit and fix plan', '£750', 'one-off', 'The full picture, and the most urgent problems fixed.',
                      ['Full technical, content and competitor audit', 'Keyword research for what you sell', 'A prioritised plan you can follow or hand over', 'The most urgent technical fixes made for you'], False) +
             seo_card('Monthly', 'SEO growth', '£995', '/month', 'The ongoing work of moving up the results and holding your place.',
                      ['Technical fixes made in your site, not sent as a list', 'Two new or improved pages every month', 'Link outreach to relevant sites', 'AI search: structured data and clear answers', 'Plain-English monthly report: rankings, visitors, enquiries', 'Allow 6 to 12 months for full results. No contract: cancel any time', '30-day money-back guarantee'], True, accent=True))

    rows = row('01', 'A site Google can read', 'Slow pages, pages Google has not indexed, broken links, duplicate content and missing structured data. These hold back everything else, so they come first, and they are fixed in the code instead of being sent to your developer as a list.', first=True) + row('02', 'Pages that answer the search', 'We research what your customers type, who ranks for it now and which searches you can realistically win first. Then we write or improve the pages that answer them: service and product pages first, then guides and questions.') + row('03', 'Links you earn', 'Google still reads links from other sites as a vote of confidence. We find relevant sites and pitch them one by one.')
    abouts = about('Engineer', 'I build the fix myself', 'Slow templates, pages Google cannot render, lost redirects, broken structured data. I fix them in the code instead of passing them on.') + about('SEO', 'I work on what moves rankings', 'Technical health first, then the pages your customers search for, then links. In that order, because each one depends on the last.') + about('Business owner', 'I have had to win my own customers', 'SEO is how I have grown my own businesses, including <a href="https://reviewsproai.com" target="_blank" rel="noopener" style="font-weight:600">Reviews Pro AI</a>. I judge the work by enquiries and sales, not ranking reports.')
    table_rows = ''.join(f'<tr><th scope="row" style="text-align:left;font-weight:600;padding:12px 12px 12px 0;border-bottom:1px solid var(--color-divider);vertical-align:top">{a}</th><td style="padding:12px 12px 12px 0;border-bottom:1px solid var(--color-divider);vertical-align:top">{b}</td><td style="padding:12px 12px 12px 0;border-bottom:1px solid var(--color-divider);vertical-align:top">{c}</td></tr>' for a, b, c in [
          ('Best for', 'Trades, shops and services with customers nearby', 'Online shops, software, and firms that sell nationally'),
          ('Where you appear', 'Google Maps and the map pack', 'The main Google results and AI answers'),
          ('Main work', 'Google Business Profile, reviews, listings, town pages', 'Technical fixes, content, links'),
          ('Typical timescale', 'Around 3 months', '6 to 12 months'),
          ('Own Search prices', f'<a href="{HOME_DC}" data-to="pricing">Local SEO price list</a>', '<a href="#pricing">SEO services price list</a>')])

    LOG = 'display:flex;justify-content:space-between;gap:12px'
    WARN, BAD, DIM, LINE = '#ffb86b', '#ff8a8a', '#b5aeab', '#3d3937'
    log = ''.join(f'        <div style="{LOG}"><span>{p}</span><span style="color:{c};text-align:right">{t}</span></div>\n' for p, t, c in [
        ('/services', 'loads in 4.2s · slow', WARN),
        ('/blog/guide-to-x', 'competing with /guide', WARN),
        ('/locations/leeds', 'noindex · hidden from Google', BAD),
        ('/pricing', 'missing structured data', WARN),
        ('AI answers', 'not cited', BAD)])
    totals = ''.join(f'        <div><div style="font-size:12px;line-height:16px;color:{DIM}">{l}</div><div style="font-family:var(--font-heading);font-weight:800;font-size:28px;line-height:34px;color:{c}">{n}</div></div>\n'
                     for l, n, c in [('Technical', '47', '#ffffff'), ('Content gaps', '23', '#ffffff'), ('Quick wins', '12', '#ff7a63')])

    return f'''<div style="background:var(--band-beige)">
  <section style="max-width:1200px;margin:0 auto;padding:clamp(48px,6vw,96px) clamp(20px,5vw,72px) 84px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:48px clamp(32px,5vw,72px);align-items:center">
    <div>
      <span style="{EYEBROW};font-feature-settings:'tnum' 1;margin:0 0 22px">SEO services for UK small businesses</span>
      <h1 style="font-family:var(--font-heading);font-weight:800;font-size:clamp(38px,4.6vw,64px);line-height:1.06;letter-spacing:-0.02em;margin:0">
        <span style="display:block">SEO services,</span>
        <span style="display:block">done by an engineer.</span>
      </h1>
      <p style="font-size:17px;line-height:28px;max-width:54ch;margin:28px 0 0">SEO for small businesses that sell online or beyond one town. We fix what stops Google reading your site, write the pages your customers search for and earn the links that move you up, starting with a free 3 to 5 minute video audit of your website.</p>
      <div style="max-width:560px;margin:28px 0 0">
        <label for="seo-hero-site" style="display:block;font-size:13px;line-height:18px;letter-spacing:0.04em;text-transform:uppercase;color:color-mix(in srgb,var(--color-text) 75%,transparent);margin:0 0 8px">Your website address</label>
        <div style="display:flex;gap:12px;flex-wrap:wrap">
          <input id="seo-hero-site" class="input" type="text" inputmode="url" autocomplete="url" placeholder="yourbusiness.co.uk" value="{{{{ site }}}}" onChange="{{{{ setSite }}}}" onKeyDown="{{{{ siteKey }}}}" style="flex:1 1 220px;min-width:0;min-height:44px;background:var(--band-white)" />
          <button type="button" class="btn btn-primary" style="min-height:44px" onClick="{{{{ goForm }}}}">Get my free SEO audit</button>
        </div>
        <p style="font-size:13px;line-height:20px;margin:10px 0 0;color:color-mix(in srgb,var(--color-text) 75%,transparent)">Free. No card, no call booked. Customers nearby? <a href="{HOME_DC}" data-to="">Local SEO</a> for Google Maps is a separate service with its own prices.</p>
      </div>
      <div style="display:flex;align-items:center;gap:14px;margin-top:32px">
        <img src="chris-grigg.jpg" alt="Chris Grigg" width="56" height="56" style="flex:none;width:56px;height:56px;border-radius:999px;object-fit:cover;border:2px solid var(--band-white);box-shadow:0 2px 8px rgba(0,0,0,0.15)">
        <span style="display:flex;flex-direction:column;gap:2px;font-size:15px;line-height:22px"><span style="font-weight:600">Run by Chris Grigg. I record every audit video myself</span><span style="color:{MUTED}">Software engineer · Entrepreneur · Founder of Reviews Pro AI · <a href="#about">About me</a></span></span>
      </div>
    </div>
    <figure aria-label="Example of what an audit finds" style="margin:0;background:#201e1d;color:#e7e2df;border:2px solid #201e1d;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:22px;min-width:0">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 18px;border-bottom:1px solid {LINE};color:{DIM}">
        <div aria-hidden="true" style="display:flex;gap:6px"><span style="width:10px;height:10px;border-radius:50%;background:#57504c"></span><span style="width:10px;height:10px;border-radius:50%;background:#57504c"></span><span style="width:10px;height:10px;border-radius:50%;background:#57504c"></span></div>
        <span>ownsearch › sample audit</span>
      </div>
      <div style="padding:20px 22px;display:flex;flex-direction:column;gap:10px">
        <div style="color:{DIM}">$ audit yourbusiness.co.uk</div>
{log}        <div style="height:1px;background:{LINE};margin:6px 0"></div>
        <div style="{LOG};color:#ffffff"><span>Fix list ready</span><span style="color:#ff7a63;text-align:right">in the order to do them ✓</span></div>
      </div>
      <div style="padding:18px 22px;border-top:1px solid {LINE};display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;font-family:var(--font-body)">
{totals}      </div>
    </figure>
  </section>
</div>

<div style="background:var(--band-white)">
  <section style="max-width:1200px;margin:0 auto;padding:70px clamp(20px,5vw,72px)">
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:42px 28px">
      <div><p style="{STAT_N}">Free</p><p style="{STAT_L}">Video audit of your website</p></div>
      <div><p style="{STAT_N}">72 hrs</p><p style="{STAT_L}">In your inbox, recorded by a human, not a tool</p></div>
      <div><p style="{STAT_N}">Days</p><p style="{STAT_L}">Not months, for technical fixes to go live</p></div>
      <div><p style="{STAT_N}">0</p><p style="{STAT_L}">Contracts or account managers</p></div>
    </div>
  </section>
</div>

<div style="background:var(--band-beige)">
  <section style="max-width:1200px;margin:0 auto;padding:84px clamp(20px,5vw,72px) 70px">
    <span style="{EYEBROW};margin:0 0 32px">Three things move the needle</span>
{rows}  </section>
</div>

<div style="background:var(--band-white)">
  <section id="pricing" aria-labelledby="seo-pricing-h" style="scroll-margin-top:80px;{SEC}">
    <span style="{EYEBROW};margin:0 0 18px">SEO services pricing</span>
    <h2 id="seo-pricing-h" style="{H2}">Simple prices. No proposals.</h2>
    <p style="font-size:17px;line-height:28px;margin:18px 0 0;max-width:60ch;color:{BODY}">Everything starts with the free video. It ends with a recommendation, and you decide from there. No obligation, no contract, and no VAT to add. Large sites, shops with thousands of products and site migrations are quoted separately.</p>
    <p style="font-size:14.5px;line-height:24px;margin:12px 0 0;max-width:72ch;color:{MUTED}">Prices for SEO services, updated {PRICES_UPDATED}. Local SEO for Google Maps is a different service, priced on the <a href="{HOME_DC}" data-to="pricing">local SEO price list</a>.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-top:40px;align-items:stretch">
{cards}    </div>
    <p style="font-size:14.5px;line-height:24px;margin:28px 0 0;max-width:80ch;color:{BODY}">How that compares: {ext("https://whito.co.uk/research/uk-seo-pricing-data/", "Whito")} puts the typical UK small business at £500 to £2,000 a month and an SEO audit at £500 to £3,000. {ext("https://visionary-marketing.co.uk/blog/seo-cost-small-business", "Visionary Marketing")} gives £750 to £2,500 a month as the range where small business SEO produces results. Own Search sits at the lower end because there is no account manager, sales team or office to pay for.</p>
  </section>
</div>

<div style="background:var(--band-beige)">
  <section style="{SEC}">
    <span style="{EYEBROW};margin:0 0 18px">Which do you need?</span>
    <h2 style="{H2}">Local SEO or SEO</h2>
    <div style="overflow-x:auto;margin:32px 0 0"><table style="width:100%;border-collapse:collapse;font-size:16px;line-height:24px;min-width:520px"><thead><tr>
      <th scope="col" style="text-align:left;padding:10px 12px 10px 0;border-bottom:2px solid var(--color-divider)"></th>
      <th scope="col" style="text-align:left;font-size:12px;letter-spacing:0.08em;text-transform:uppercase;padding:10px 12px 10px 0;border-bottom:2px solid var(--color-divider)">Local SEO</th>
      <th scope="col" style="text-align:left;font-size:12px;letter-spacing:0.08em;text-transform:uppercase;padding:10px 12px 10px 0;border-bottom:2px solid var(--color-divider)">SEO</th></tr></thead><tbody>
      {table_rows}
    </tbody></table></div>
    <p style="font-size:15.5px;line-height:28px;margin:24px 0 0;max-width:64ch;color:{BODY}">If your customers are nearby, start with <a href="{HOME_DC}" data-to="">local SEO</a>. Many businesses need some of both, and the free audit will tell you which matters more.</p>
  </section>
</div>

<div style="background:var(--band-white)">
  <section id="about" aria-labelledby="seo-about-h" style="scroll-margin-top:80px;{SEC};display:flex;flex-wrap:wrap;align-items:center;gap:40px clamp(32px,5vw,96px)">
    <div style="flex:0 1 380px;min-width:240px">
      <img src="chris-grigg.jpg" alt="Chris Grigg, founder of Own Search" width="800" height="800" style="display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border:2px solid var(--color-divider)">
    </div>
    <div style="flex:1 1 440px;min-width:0;display:flex;flex-direction:column;gap:22px">
      <span style="{EYEBROW}">Who you're dealing with</span>
      <h2 id="seo-about-h" style="font-family:var(--font-heading);font-weight:800;font-size:clamp(30px,3.6vw,44px);line-height:1.1;letter-spacing:-0.015em;margin:0">Hi, I'm Chris. Most SEO problems are engineering problems, and I'm an engineer.</h2>
      <p style="font-size:17px;line-height:28px;margin:0;max-width:56ch">Most agencies find the problems and send a list to your developer, where it waits. I make the fixes myself, in your site, so they go live in days. You deal with me from the first video to the monthly report.</p>
      <div style="border-bottom:1px solid var(--color-divider)">
{abouts}      </div>
      <p style="font-size:15.5px;line-height:26px;margin:0">No account manager, no call centre, no contract. Based in the UK.</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="#seo-audit" style="color:var(--color-bg)">Get my free SEO audit</a></div>
    </div>
  </section>
</div>

<div style="background:var(--band-beige)">
  <section id="seo-audit" style="scroll-margin-top:80px;max-width:1200px;margin:0 auto;padding:70px clamp(20px,5vw,72px) 84px">
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:40px clamp(24px,5vw,72px);align-items:start">
      <div>
        <span style="{EYEBROW};margin:0 0 22px">Request your free SEO audit</span>
        <sc-if value="{{{{ sent }}}}" hint-placeholder-val="{{{{ false }}}}">
        <div role="status">
          <h2 style="font-family:var(--font-heading);font-weight:800;font-size:32px;line-height:40px;letter-spacing:-0.015em;margin:0 0 18px">Got it. Your video is on its way.</h2>
          <p style="font-size:17px;line-height:28px;margin:0;max-width:52ch">Thanks. I'll record your audit and email it to you within 72 hours.</p>
          <p style="font-size:15px;line-height:24px;margin:18px 0 0">Anything to add? Email <a href="mailto:hello@ownsearch.co.uk" style="font-weight:600;white-space:nowrap">hello@ownsearch.co.uk</a>.</p>
        </div>
        </sc-if>
        <sc-if value="{{{{ notSent }}}}" hint-placeholder-val="{{{{ true }}}}">
        <div>
        <h2 style="font-family:var(--font-heading);font-weight:800;font-size:32px;line-height:40px;letter-spacing:-0.015em;margin:0 0 28px">Three fields. No card.</h2>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px">
          <label class="field"><span>Your name</span><input class="input" type="text" name="name" autocomplete="name" placeholder="Sam Carter" value="{{{{ fName }}}}" onChange="{{{{ setName }}}}" style="background:var(--band-white)" /></label>
          <label class="field"><span>Where to send the video</span><input class="input" type="email" name="email" autocomplete="email" placeholder="sam@yourbusiness.co.uk" value="{{{{ fEmail }}}}" onChange="{{{{ setEmail }}}}" style="background:var(--band-white)" /></label>
          <label class="field" style="grid-column:1/-1"><span>Your website address</span><input class="input" type="text" name="website" inputmode="url" autocomplete="url" placeholder="yourbusiness.co.uk" value="{{{{ site }}}}" onChange="{{{{ setSite }}}}" style="background:var(--band-white)" /></label>
        </div>
        <div style="margin-top:28px">
          <span id="seo-focus-label" style="display:block;font-size:11px;letter-spacing:0.08em;text-transform:uppercase;color:color-mix(in srgb,var(--color-text) 60%,transparent);margin-bottom:10px">What should we dig into hardest?</span>
          <div class="seg" role="radiogroup" aria-labelledby="seo-focus-label" style="background:var(--band-white)">
            <label class="seg-opt"><input type="radio" name="seo-focus" checked="{{{{ focus0 }}}}" onChange="{{{{ pick0 }}}}" style="position:absolute;opacity:0" />Technical problems</label>
            <label class="seg-opt"><input type="radio" name="seo-focus" checked="{{{{ focus1 }}}}" onChange="{{{{ pick1 }}}}" style="position:absolute;opacity:0" />Content and keywords</label>
            <label class="seg-opt"><input type="radio" name="seo-focus" checked="{{{{ focus2 }}}}" onChange="{{{{ pick2 }}}}" style="position:absolute;opacity:0" />My competitors</label>
          </div>
        </div>
        <div style="margin-top:28px;display:flex;align-items:center;gap:16px;flex-wrap:wrap">
          <button type="button" class="btn btn-primary" style="min-height:44px" disabled="{{{{ sending }}}}" onClick="{{{{ send }}}}">Send me my free SEO audit →</button>
          <sc-if value="{{{{ sending }}}}" hint-placeholder-val="{{{{ false }}}}"><span role="status" style="font-size:14px;font-weight:600">Sending…</span></sc-if>
          <span style="font-size:13px;color:{MUTED}">No card, no call booked, no drip sequence.</span>
        </div>
        <sc-if value="{{{{ hasError }}}}" hint-placeholder-val="{{{{ false }}}}">
        <div role="alert" style="font-size:15px;line-height:24px;margin:18px 0 0;padding:12px 16px;border:2px solid var(--color-accent-700);color:var(--color-accent-800);background:var(--color-accent-100)">
          <sc-if value="{{{{ errName }}}}" hint-placeholder-val="{{{{ false }}}}"><span>Please add your name.</span></sc-if>
          <sc-if value="{{{{ errEmail }}}}" hint-placeholder-val="{{{{ false }}}}"><span>Please add an email address so I know where to send the video.</span></sc-if>
          <sc-if value="{{{{ errSite }}}}" hint-placeholder-val="{{{{ false }}}}"><span>Please add your website address.</span></sc-if>
          <sc-if value="{{{{ errSend }}}}" hint-placeholder-val="{{{{ false }}}}"><span>Sorry, that did not send. Please try again, or email hello@ownsearch.co.uk.</span></sc-if>
        </div>
        </sc-if>
        </div>
        </sc-if>
      </div>
      <div style="border:2px solid var(--color-divider);padding:28px;background:var(--band-white)">
        <p style="font-family:var(--font-heading);font-weight:800;font-size:15px;letter-spacing:0.08em;text-transform:uppercase;margin:0 0 6px">What lands in your inbox</p>
        <div style="{INBOX}"><span style="font-size:15px">A 3 to 5 minute screen-recorded teardown of your site</span>{FREE}</div>
        <div style="{INBOX}"><span style="font-size:15px">The technical problems, in order of impact</span>{FREE}</div>
        <div style="{INBOX}"><span style="font-size:15px">Three searches you could be winning</span>{FREE}</div>
        <div style="display:flex;align-items:baseline;justify-content:space-between;padding-top:18px">
          <span style="font-family:var(--font-heading);font-weight:800;font-size:20px">Turnaround</span>
          <span style="font-family:var(--font-heading);font-weight:800;font-size:28px;color:var(--color-accent)">72 hrs</span>
        </div>
        <p style="font-size:13px;line-height:22px;color:{MUTED};margin:18px 0 0">Yours to keep, whether or not you ever reply.</p>
      </div>
    </div>
  </section>
</div>

<div style="background:var(--band-white)">
  <section id="faq" aria-labelledby="seo-faq-h" style="scroll-margin-top:80px;{SEC}">
    <span style="{EYEBROW};margin:0 0 18px">Questions</span>
    <h2 id="seo-faq-h" style="{H2};margin:0 0 36px">SEO questions, answered</h2>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:0 clamp(24px,5vw,72px)">
{faqs}    </div>
  </section>
</div>

<section style="background:var(--color-accent);color:var(--color-bg)">
  <div style="max-width:1200px;margin:0 auto;padding:84px clamp(20px,5vw,72px)">
    <p style="font-family:var(--font-heading);font-weight:800;font-size:clamp(34px,4.2vw,56px);line-height:1.06;letter-spacing:-0.015em;margin:0">
      <span style="display:block">Find out what is holding</span>
      <span style="display:block">your site back.</span>
    </p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:42px">
      <a class="btn" href="#seo-audit" style="color:var(--color-bg);border:1px solid var(--color-bg);padding:10px 16px">Get my free SEO audit</a>
    </div>
  </div>
</section>
'''


SEO_SCRIPT = r"""class Component extends DCLogic {
  state = { site: "", fName: "", fEmail: "", focus: 0, sending: false, sent: false, err: "" };

  toForm() {
    const el = document.getElementById("seo-audit");
    if (el) window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 70, behavior: "smooth" });
  }

  send() {
    if (this.state.sending) return;
    const name = this.state.fName.trim(), email = this.state.fEmail.trim(), site = this.state.site.trim();
    const focus = ["Technical problems", "Content and keywords", "My competitors"][this.state.focus];
    let err = "";
    if (!name) err = "name";
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) err = "email";
    else if (!site) err = "site";
    if (err) { this.setState({ err }); return; }
    this.setState({ sending: true, err: "" });
    fetch("https://formspree.io/f/xkjrkqpo", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ name, email, website: site, focus, service: "SEO services", _subject: "Free SEO audit request: " + site })
    }).then((r) => {
      if (!r.ok) throw new Error("send failed");
      this.setState({ sending: false, sent: true });
    }).catch(() => {
      this.setState({ sending: false, err: "send" });
    });
  }

  renderVals() {
    const err = this.state.err;
    return {
      site: this.state.site, fName: this.state.fName, fEmail: this.state.fEmail,
      setSite: (e) => this.setState({ site: e.target.value }),
      setName: (e) => this.setState({ fName: e.target.value }),
      setEmail: (e) => this.setState({ fEmail: e.target.value }),
      siteKey: (e) => { if (e.key === "Enter") this.toForm(); },
      goForm: () => this.toForm(),
      focus0: this.state.focus === 0, focus1: this.state.focus === 1, focus2: this.state.focus === 2,
      pick0: () => this.setState({ focus: 0 }), pick1: () => this.setState({ focus: 1 }), pick2: () => this.setState({ focus: 2 }),
      send: () => this.send(),
      sending: this.state.sending, sent: this.state.sent, notSent: !this.state.sent,
      hasError: !!err, errName: err === "name", errEmail: err === "email", errSite: err === "site", errSend: err === "send"
    };
  }
}"""

PAGES['seo-services'] = dict(
    title='SEO Services for Small Businesses UK | Own Search',
    desc='SEO services for UK small businesses, done by a software engineer: technical fixes, content and links. Free video audit, then from £750. No contract.',
    eyebrow='SEO services · UK', h1='SEO services, done by an engineer',
    lead='SEO for small businesses that sell online or beyond one town.',
    kind='Service', service='SEO services for small businesses', updated=PRICES_UPDATED,
    offers=[('Free SEO audit', '0', 'A 3 to 5 minute video teardown of your website.'),
            ('SEO audit and fix plan', '750', 'One-off technical, content and competitor audit with the most urgent fixes made.'),
            ('SEO growth', '995', 'Monthly SEO: technical fixes, two new or improved pages a month and link outreach. No contract.')],
    landing=seo_landing, script=SEO_SCRIPT, faqs=SEO_FAQS, body=lambda: '')



def nav(landing=False):
    link = 'font-family:var(--font-heading);font-weight:800;font-size:13px;letter-spacing:0.04em;text-transform:uppercase;color:var(--color-text)'
    return ('<nav class="nav" style="padding:14px clamp(20px,5vw,72px);position:sticky;top:0;background:var(--band-white);border-bottom:1px solid color-mix(in srgb,var(--color-text) 12%,transparent);z-index:5">\n'
            f'  <a class="nav-brand" href="{HOME_DC}" data-to="" aria-label="Own Search home" style="margin-right:auto;display:flex;align-items:center;flex:none">{LOGO_NAV}</a>\n'
            '  <div style="display:flex;align-items:center;justify-content:flex-end;flex-wrap:wrap;gap:8px 18px">\n'
            + (f'    {home_link("", "Local SEO", link)}\n    <a href="#pricing" style="{link}">Pricing</a>\n'
               f'    <a class="btn btn-primary" href="#seo-audit" style="color:var(--color-bg);font-size:14px">Get my free SEO audit</a>\n' if landing else
               f'    {home_link("", "Home", link)}\n    {home_link("pricing", "Pricing", link)}\n'
               f'    {home_link("book", "Get my free video audit", "color:var(--color-bg);font-size:14px", "btn btn-primary")}\n') +
            '  </div>\n</nav>\n')


LOGO_NAV = '<img src="logo-horizontal.png" alt="Own Search" width="229" height="28" style="display:block;flex:none;height:clamp(22px,6vw,28px);width:auto;max-width:none">'
LOGO_FOOT = '<img src="logo-horizontal.png" alt="Own Search" width="246" height="30" style="display:block;height:30px;width:auto">'
ICONS = '<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n<meta name="theme-color" content="#D63A2F">\n'
ICON_BLOCK = re.compile(r'(?:<link rel="(?:icon|apple-touch-icon|manifest)"[^>]*>\n)+<meta name="theme-color"[^>]*>\n')

LEGAL_LINKS = ('<a href="privacy-policy.dc.html">Privacy</a> · <a href="terms.dc.html">Terms</a> · '
               '<a href="#privacy-choices" data-privacy-choices>Privacy choices</a>')

def guide_links(current=None, sep=' · '):
    return sep.join(f'<a href="{slug}.dc.html">{label}</a>' for slug, label in GUIDES if slug != current)


def services_line(current=None):
    """'Services:' footer text: local SEO (the home page) and the other service pages."""
    links = [home_link('', 'Local SEO')] + [f'<a href="{slug}.dc.html">{label}</a>' for slug, label in SERVICES if slug != current]
    return '<strong style="color:var(--color-text)">Services:</strong> ' + ' · '.join(links)


def tool_links(current=None, sep=' · '):
    return sep.join(f'<a href="{slug}.dc.html">{label}</a>' for slug, label in TOOLS if slug != current)


def tools_line(current=None):
    """'Free tools:' footer text, or nothing when the current page is the only tool."""
    links = tool_links(current)
    return f'<strong style="color:var(--color-text)">Free tools:</strong> {links}' if links else ''


def footer(current=None, band=True):
    tools = tools_line(current)
    tools = f'    <p style="margin:0 0 8px">{tools}</p>\n' if tools else ''
    red = ('<section style="background:var(--color-accent);color:var(--color-bg)">\n'
            '  <div style="max-width:1200px;margin:0 auto;padding:72px clamp(20px,5vw,72px)">\n'
            '    <p style="font-family:var(--font-heading);font-weight:800;font-size:clamp(30px,3.8vw,48px);line-height:1.08;letter-spacing:-0.015em;margin:0">One trade, one town. Yours is still open.</p>\n'
            '    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:32px">\n'
            f'      {home_link("book", "Get my free video audit", "color:var(--color-bg);border:1px solid var(--color-bg);padding:10px 16px", "btn")}\n'
            f'      {home_link("self-check", "Run the free 5-point check", "color:var(--color-bg);border:1px solid var(--color-bg);padding:10px 16px", "btn")}\n'
            '    </div>\n  </div>\n</section>\n\n') if band else ''
    return (red +
            '<div style="max-width:1200px;margin:0 auto;padding:0 clamp(20px,5vw,72px)">\n'
            f'  <footer style="padding:48px 0;font-size:13px;line-height:28px;color:{MUTED}">\n'
            f'    <p style="margin:0 0 18px">{LOGO_FOOT}</p>\n'
            f'    <p style="margin:0 0 8px">{services_line(current)}</p>\n'
            f'    <p style="margin:0 0 8px"><strong style="color:var(--color-text)">Guides:</strong> {guide_links(current)}</p>\n{tools}'
            f'    <p style="margin:0">Own Search · ownsearch.co.uk · Local SEO for small business across the UK · {MAILTO}>hello@ownsearch.co.uk</a> · {home_link("", "Home")} · {LEGAL_LINKS}</p>\n'
            '  </footer>\n</div>\n')


def page_dc(slug, pg, helmet):
    legal = pg.get('legal')
    BUTTONS = '' if legal or not pg.get('buttons', True) else f'''    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px">
      {home_link("book", "Get my free video audit", "color:var(--color-bg)", "btn btn-primary")}
      {home_link("pricing", "See prices", "color:var(--color-text)", "btn btn-secondary")}
    </div>
'''
    TAIL = '' if legal else faq_block(pg["faqs"], pg.get("faq_title", "Common questions")) + f'      <p style="font-size:14px;line-height:22px;margin:36px 0 0;color:{MUTED}">Written by Chris Grigg, founder of Own Search. Last updated {pg.get("updated", "30 November 2026")}.</p>\n'
    crumbs = f'{home_link("", "Home", "color:inherit")} / {esc(pg["h1"].split(":")[0])}'
    script = pg.get('script') or 'class Component extends DCLogic {\n  renderVals() { return {}; }\n}'
    vendor = ''.join(f'<script src="./vendor/{f}"></script>\n' for f in pg.get('vendor', []))
    if pg.get('landing'):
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

{nav(landing=True)}
{pg["landing"]()}
{footer(slug, band=False)}
</div>

</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{}}'>
{script}
</script>
</body>
</html>
'''
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
{VIEWPORT}<title>{esc(pg["title"])}</title>
{vendor}<script src="./support.js"></script>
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
{BUTTONS}  </header>
</div>

<div style="background:var(--band-white)">
  <article style="max-width:820px;margin:0 auto;padding:20px clamp(20px,5vw,72px) 72px">
{pg["body"]()}{TAIL}  </article>
</div>

{footer(slug)}
</div>

</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{}}'>
{script}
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
             ]
    if pg['faqs']:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pg['faqs']]})
    if pg['kind'] == 'Legal':
        graph.append({"@type": "WebPage", "name": pg['h1'], "url": url, "description": pg['desc'], "inLanguage": "en-GB", "publisher": {"@id": URL + "#business"}})
    elif pg['kind'] == 'Tool':
        graph.append({"@type": "WebApplication", "name": pg['tool'], "url": url, "description": pg['desc'], "inLanguage": "en-GB",
                      "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
                      "author": {"@id": URL + "#chris"}, "publisher": {"@id": URL + "#business"}})
    elif pg['kind'] == 'Service':
        graph.append({"@type": "Service", "name": pg['service'], "serviceType": pg['service'], "url": url, "description": pg['desc'],
                      "provider": {"@id": URL + "#business"}, "areaServed": {"@type": "Country", "name": "United Kingdom"}})
        if pg.get('offers'):
            graph[-1]["offers"] = [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "GBP", "description": d} for n, p, d in pg['offers']]
    else:
        graph.append({"@type": "Article", "headline": pg['h1'], "description": pg['desc'], "url": url, "inLanguage": "en-GB",
                      "datePublished": pg.get("date", "2026-11-30"), "dateModified": pg.get("modified", pg.get("date", "2026-11-30")), "author": {"@id": URL + "#chris"}, "publisher": {"@id": URL + "#business"}})
    return {"@context": "https://schema.org", "@graph": graph}


# Pages render after load, so the browser cannot jump to a #section by itself: wait for it, then scroll.
HASH_SCROLL = ("<script>window.addEventListener('load',function(){var id=decodeURIComponent(location.hash.slice(1));if(!id)return;"
               "var n=0;(function go(){var e=document.getElementById(id);if(e)e.scrollIntoView();else if(n++<60)setTimeout(go,50)})()});</script>\n")


def head(title, desc, url, ld):
    j = json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t, d = html.escape(title), html.escape(desc)
    return (f'<meta name="description" content="{d}">\n<link rel="canonical" href="{url}">\n{ICONS}'
            '<meta name="robots" content="index, follow, max-image-preview:large">\n'
            '<meta property="og:type" content="website">\n<meta property="og:site_name" content="Own Search">\n<meta property="og:locale" content="en_GB">\n'
            f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{URL}honey-and-pearls-shopfront.jpg">\n<meta name="twitter:card" content="summary">\n'
            f'<script type="application/ld+json">{j}</script>\n{CONSENT}{HASH_SCROLL}{RES}')


def to_site(dc):
    """Rewrite design links (.dc.html) to site links."""
    dc = re.sub(r'href="' + re.escape(HOME_DC) + r'" data-to="([^"]*)"', lambda m: 'href="./' + ('#' + m.group(1) if m.group(1) else '') + '"', dc)
    return re.sub(r'href="([a-z0-9-]+)\.dc\.html(#[a-z0-9-]+)?"', r'href="\1\2"', dc)


def one(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)


def patch_home(home):
    """Logo in the design home nav and footer (idempotent)."""
    home = re.sub(r'(<span class="nav-brand"[^>]*>)Own Search(?:<span[^>]*>ownsearch\.co\.uk</span>)?(</span>)',
                  lambda m: re.sub(r'style="[^"]*"', 'style="margin-right:auto;display:flex;align-items:center;flex:none"', m.group(1), count=1) + LOGO_NAV + m.group(2), home)
    if LOGO_FOOT not in home:
        home = re.sub(r'([ \t]*)<span( style="[^"]*")?>(?=Own Search · ownsearch\.co\.uk ·)',
                      lambda m: f'{m.group(1)}<span style="flex:1 0 100%;margin:0 0 6px">{LOGO_FOOT}</span>\n' + m.group(0), home, count=1)
    return home


def build_home(home):
    """Home-page changes that belong in the design: guide links and opening at a #section."""
    home = re.sub(r'(?:    <span style="flex:1 0 100%"><strong style="color:var\(--color-text\)">Services:</strong>.*?</span>\n)?    <span style="flex:1 0 100%"><strong style="color:var\(--color-text\)">Guides:</strong>.*?</span>\n(    <span style="flex:1 0 100%"><strong style="color:var\(--color-text\)">Free tools:</strong>.*?</span>\n)?',
                  f'    <span style="flex:1 0 100%">{services_line()}</span>\n    <span style="flex:1 0 100%"><strong style="color:var(--color-text)">Guides:</strong> {guide_links()}</span>\n    <span style="flex:1 0 100%">{tools_line()}</span>\n', home, flags=re.S)
    home = home.replace('margin:0 0 18px">Pricing</span>\n    <h2 id="pricing-h"', 'margin:0 0 18px">Local SEO pricing</span>\n    <h2 id="pricing-h"')
    home = home.replace('the price you see is the price you pay. Sell online or across the UK? See our <a href="seo-services.dc.html">SEO services for small businesses</a>.</p>',
                        'the price you see is the price you pay.</p>\n    <p style="font-size:14.5px;line-height:24px;margin:12px 0 0;max-width:72ch;color:color-mix(in srgb,var(--color-text) 70%,transparent)">Prices for local SEO, for businesses with customers nearby, updated ' + PRICES_UPDATED + '. Sell online or across the UK? <a href="seo-services.dc.html">SEO services</a> are a separate service with their own prices.</p>')
    if 'Sell online or across the UK?' not in home:
        home = one(home, 'no VAT to add: the price you see is the price you pay.</p>', 'no VAT to add: the price you see is the price you pay. Sell online or across the UK? See our <a href="seo-services.dc.html">SEO services for small businesses</a>.</p>')
    if 'Guides:' not in home:
        home = one(home, '  <footer style="padding:56px 0;font-size:13px;line-height:28px;color:color-mix(in srgb,var(--color-text) 70%,transparent);display:flex;gap:28px;flex-wrap:wrap;justify-content:space-between">\n',
                   '  <footer style="padding:56px 0;font-size:13px;line-height:28px;color:color-mix(in srgb,var(--color-text) 70%,transparent);display:flex;gap:8px 28px;flex-wrap:wrap;justify-content:space-between">\n'
                   f'    <span style="flex:1 0 100%"><strong style="color:var(--color-text)">Guides:</strong> {guide_links()}</span>\n')
    if 'data-privacy-choices' not in home:
        home = one(home, 'included with every package · Privacy · Terms</span>', 'included with every package · ' + LEGAL_LINKS + '</span>')
    home = patch_home(home)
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
    old_head = re.sub(r"<script>\n\(function\(\)\{\n  var KEY='os-consent'.*?</script>\n", '', old_head, flags=re.S)
    old_head = one(old_head, RES, CONSENT + RES)
    old_head = ICON_BLOCK.sub('', old_head)
    old_head, _k = re.subn(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + ICONS, old_head, count=1)
    assert _k == 1, 'canonical link not found in home head'
    if '"logo":' not in old_head:
        old_head = old_head.replace('"url":"https://ownsearch.co.uk/","description":"Local SEO services for UK',
                                    '"url":"https://ownsearch.co.uk/","logo":"https://ownsearch.co.uk/icon-512.png","description":"Local SEO services for UK', 1)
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
