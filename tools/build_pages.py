#!/usr/bin/env python3
"""Builds the KYREFA site pages into ../public from the book data below
and the shared sections in ./partials.  Run:  python3 tools/build_pages.py
"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
PUBLIC = ROOT.parent / 'public'
PART = lambda name: (ROOT / 'partials' / f'{name}.html').read_text()
SITE = 'https://kyrefa.com'
AUTHOR = 'Rebecca Roukoz'
EMAIL = 'hello@kyrefa.com'
AMZ = 'https://www.amazon.com/dp/'
AMZ_ALL = 'https://www.amazon.com/s?k=rebecca+roukoz&i=stripbooks'
GROUP_IMG = '<img class="group" src="/assets/img/friends-group.webp" width="1100" height="371" loading="lazy" alt="Kylo the Bear, Kyra the Turtle, Reby the Bunny and Fab the Penguin waving together">'


def ar(text):
    return f'<span lang="ar" dir="rtl">{text}</span>'


# --------------------------------------------------------------------------- books
BOOKS = [
    dict(
        slug='my-big-abc-coloring-adventure',
        asin='B0HXL9PG4D',
        name='My Big ABC Coloring Adventure',
        full_name='My Big ABC Coloring Adventure: Color, Learn & Play with Four Adorable Friends',
        ar_name=None,
        badge='English', badge_cls='en', ages='3–5', age_min=3, age_max=5, pages=116, year=2026,
        langs=['en'], tone='coral',
        cover='/assets/img/cover-{w}.webp', cover_jpg='/assets/img/cover-1200.jpg', cover_h={480: 622, 800: 1037, 1200: 1556},
        back='/assets/img/back-cover-800.webp', back_h=1037,
        og='/assets/img/og-image.jpg',
        title='My Big ABC Coloring Adventure – Alphabet Coloring Book for Kids Ages 3–5 | KYREFA',
        desc='Color, learn and play from A to Z with Kylo, Kyra, Reby and Fab! 100+ big, easy coloring pages and activities for kids ages 3–5: alphabet, animals, vehicles, sea life and more.',
        card='100+ big, easy coloring pages and activities from A to Z: letters, animals, vehicles, sea life and more.',
        eyebrow='KYREFA Books · Book 1',
        h1='My Big <span class="abc"><span>A</span><span>B</span><span>C</span></span> Coloring Adventure<small>The alphabet coloring book for kids ages&nbsp;3–5</small>',
        lead='Color, learn and play from <strong>A to Z</strong> with four adorable friends — Kylo, Kyra, Reby and Fab. Over 100 big, easy-to-color pages and fun activities made for little hands and big imaginations.',
        sticker='NEW!<small>1st edition</small>',
        facts=[('coral', 'Ages 3–5'), ('sun', '100+ pages &amp; activities'), ('indigo', 'Large 8.5 × 11 in'), ('teal', 'Paperback')],
        strip=[('26', 'A–Z letter pages'), ('4', 'lovable friends'), ('60+', 'animals, rides &amp; more'), ('8', 'learning activities'), ('2', 'award certificates')],
        inside_html='book1',
        gallery_html='book1',
        details=[('Title', 'My Big ABC Coloring Adventure: Color, Learn &amp; Play with Four Adorable Friends'),
                 ('Created by', AUTHOR),
                 ('Age range', '3–5 years (toddler, preschool, pre-K, kindergarten)'),
                 ('Pages', '116 pages · 100+ coloring pages &amp; activities'),
                 ('Language', 'English'),
                 ('Format', 'Paperback'),
                 ('Size', '8.5 × 11 in (21.6 × 27.9 cm) — big pages for little hands'),
                 ('Publisher', 'KYREFA Books · First Edition, 2026')],
        faq=[
            ('What age is My Big ABC Coloring Adventure for?', 'It’s designed for children <strong>ages 3 to 5</strong> — toddlers, preschoolers, pre-K and kindergarten kids. The thick outlines and big, simple shapes are easy for small hands, and the activities grow with your child.'),
            ('What’s inside the book?', 'More than 100 coloring pages and activities: 26 A–Z letter pages, 18 adventure pages with Kylo, Kyra, Reby and Fab, 20 animals, 12 vehicles, 10 fruits and vegetables, 8 under-the-sea pages, 4 nature and magical pages, 5 theme opener pages, 8 learning activities (counting, matching, mazes, tracing, patterns and connect-the-dots) and 2 achievement certificates.'),
            ('Is there a version in Arabic?', 'Yes! The <a href="/books/my-big-abc-coloring-adventure-english-arabic/">English + Arabic edition</a> has the same pages with every word in both languages.'),
            ('What should my child color with?', 'Crayons and colored pencils work best for little ones. If you use markers, slip a sheet of cardboard or paper behind the page to protect the next one.'),
            ('Is it a good gift?', 'Absolutely. There’s a “This Book Belongs To” page for your child’s name and two certificates to celebrate when they finish — perfect for birthdays, holidays and stocking stuffers.'),
            ('Can I copy pages for my classroom?', f'The book is for personal use. Teachers and schools who’d like to use pages with a class can email <a href="mailto:{EMAIL}">{EMAIL}</a> — we’d love to help.'),
        ],
    ),
    dict(
        slug='my-big-abc-coloring-adventure-english-arabic',
        asin='B0HYDFTXL2',
        name='My Big ABC Coloring Adventure — English + Arabic',
        full_name='My Big ABC Coloring Adventure — English + Arabic Edition',
        ar_name='مغامرتي الكبرى مع الحروف والتلوين',
        badge='English + Arabic', badge_cls='bi', ages='3–5', age_min=3, age_max=5, pages=118, year=None,
        langs=['en', 'ar'], tone='teal',
        cover='/assets/img/books/my-big-abc-coloring-adventure-english-arabic/cover-{w}.webp',
        cover_jpg='/assets/img/books/my-big-abc-coloring-adventure-english-arabic/cover-1200.jpg', cover_h={480: 622, 800: 1037, 1200: 1556},
        back='/assets/img/books/my-big-abc-coloring-adventure-english-arabic/back-cover-800.webp', back_h=1037,
        og='/assets/img/books/my-big-abc-coloring-adventure-english-arabic/og-image.jpg',
        title='My Big ABC Coloring Adventure in English + Arabic – Bilingual Coloring Book Ages 3–5 | KYREFA',
        desc='A bilingual English–Arabic coloring book for kids ages 3–5: 100+ pages from A to Z where every word is in English and Arabic, plus both alphabets. Starring Kylo, Kyra, Reby and Fab.',
        card='The same 100+ pages with every word in English and Arabic, plus both alphabets — perfect for bilingual homes.',
        eyebrow='KYREFA Books · Book 2 · Bilingual edition',
        h1=f'My Big ABC Coloring Adventure <span class="h1-tag">English + Arabic</span><small class="ar-sub">{ar("مغامرتي الكبرى مع الحروف والتلوين")}</small>',
        lead='The same big, joyful coloring adventure — now in two languages. Every page names what your child colors in <strong>English and Arabic</strong>, so little ones learn their ABCs and first Arabic words side by side with Kylo, Kyra, Reby and Fab.',
        sticker=None,
        facts=[('coral', 'Ages 3–5'), ('sun', 'English + Arabic'), ('indigo', '100+ pages &amp; activities'), ('teal', 'Paperback · 8.5 × 11 in')],
        strip=[('2', 'languages on every page'), ('26', 'A–Z pages with Arabic words'), ('2', 'alphabet charts'), ('100+', 'coloring pages &amp; activities'), ('4', 'lovable friends')],
        feature='bilingual',
        inside=[
            ('abc', 'A–Z in Two Languages', '26 pages', f'Every letter page names the picture in English and Arabic — Apple · {ar("تفاحة")}, Bear · {ar("دب")}, Cat · {ar("قطة")} — with an Arabic letter to trace.'),
            ('book', 'Two Alphabet Charts', '2 pages', 'The whole English alphabet and the whole Arabic alphabet, each with the four friends to color.'),
            ('heart', 'Friends’ Adventures', '18 pages', 'Meet Kylo, Kyra, Reby &amp; Fab, then join their adventures — every title in English and Arabic.'),
            ('paw', 'Amazing Animals', '20 pages', f'Cow · {ar("بقرة")}, duck, koala, owl, panda, fox, puppy, butterfly and more.'),
            ('car', 'Things That Go', '12 pages', f'Truck · {ar("شاحنة")}, train, rocket, bus, airplane, boat, tractor and more.'),
            ('apple', 'Fruits &amp; Veggies', '10 pages', f'Strawberry · {ar("فراولة")}, banana, grapes, pineapple, carrot, broccoli and friends.'),
            ('fish', 'Under the Sea, Nature &amp; Magic', '12 pages', f'Sea turtle · {ar("سلحفاة بحرية")}, dolphin, starfish, a rainbow and a unicorn · {ar("وحيد القرن")}.'),
            ('puzzle', 'Fun Activities', '8 pages', 'Counting, odd-one-out, matching, connect-the-dots, a maze, tracing and patterns.'),
            ('trophy', 'Award Certificates', '2 pages', 'Two certificates to celebrate your little artist when the book is done.'),
        ],
        inside_note='Plus a big bilingual opener page for each theme, a welcome page and a “This Book Belongs To” page.',
        gallery=[(1, 'Welcome! · This Book Belongs To'), (3, 'Meet Kylo'), (19, 'English Alphabet'), (20, 'Arabic Alphabet'),
                 (21, 'A is for Apple · تفاحة'), (24, 'D is for Dinosaur'), (33, 'M is for Monkey'), (46, 'Z is for Zebra'),
                 (47, 'Amazing Animals'), (61, 'Panda'), (69, 'Truck · شاحنة'), (83, 'Strawberry · فراولة'),
                 (94, 'Sea Turtle · سلحفاة بحرية'), (105, 'Unicorn · وحيد القرن'), (106, 'Friends’ Picnic'), (108, 'Let’s Count!')],
        details=[('Title', f'My Big ABC Coloring Adventure — English + Arabic Edition<br>{ar("مغامرتي الكبرى مع الحروف والتلوين")}'),
                 ('Author', AUTHOR),
                 ('Age range', '3–5 years (toddler, preschool, pre-K, kindergarten)'),
                 ('Languages', 'English and Arabic'),
                 ('Pages', '118 pages · 100+ coloring pages &amp; activities'),
                 ('Format', 'Paperback'),
                 ('Size', '8.5 × 11 in (21.6 × 27.9 cm)'),
                 ('Publisher', 'KYREFA Books · First Edition')],
        faq=[
            ('Who is the English + Arabic edition for?', 'Children ages 3 to 5 growing up with English and Arabic — or families who’d like their little one to discover both. It’s also a lovely gift for grandparents to share.'),
            ('How is it different from My Big ABC Coloring Adventure?', 'It has the same characters and coloring pages, but every word and title appears in both English and Arabic. It also adds an English alphabet chart, an Arabic alphabet chart and an Arabic letter to trace on every A–Z page. <a href="/books/my-big-abc-coloring-adventure/">See the English-only edition</a>.'),
            ('Does my child need to read Arabic?', 'No. It’s a coloring book first: say the words together while your child colors, and the Arabic sinks in through play. For a full Arabic letters course, see <a href="/books/from-alif-to-yay/">From Alif to Yay!</a> for ages 5–8.'),
            ('What’s inside the book?', '26 A–Z letter pages with English and Arabic words, 2 alphabet charts, 18 adventure pages with the four friends, 20 animals, 12 vehicles, 10 fruits and vegetables, 12 sea, nature and magical pages, 5 theme openers, 8 activities and 2 certificates.'),
            ('What should my child color with?', 'Crayons and colored pencils work best. If you use markers, slip a sheet of cardboard behind the page.'),
        ],
    ),
    dict(
        slug='from-alif-to-yay',
        asin='B0HYC9HSKX',
        name='From Alif to Yay!',
        full_name='From Alif to Yay! A Fun Journey with the Arabic Letters',
        ar_name='من الألف إلى الياء',
        badge='Learn Arabic', badge_cls='ar', ages='5–8', age_min=5, age_max=8, pages=100, year=2027,
        langs=['en', 'ar'], tone='indigo',
        cover='/assets/img/books/from-alif-to-yay/cover-{w}.webp',
        cover_jpg='/assets/img/books/from-alif-to-yay/cover-1200.jpg', cover_h={480: 631, 800: 1052, 1200: 1578},
        back='/assets/img/books/from-alif-to-yay/back-cover-800.webp', back_h=1052,
        og='/assets/img/books/from-alif-to-yay/og-image.jpg',
        title='From Alif to Yay! – Learn the 28 Arabic Letters, Workbook for Kids Ages 5–8 | KYREFA',
        desc='Trace it, color it, sound it out! Kylo, Kyra, Reby and Fab teach kids ages 5–8 all 28 Arabic letters, with easy sound-it-out help on every word — no Arabic needed.',
        card='Learn all 28 Arabic letters: trace, color and sound out every word. No Arabic needed!',
        eyebrow='KYREFA Books · Book 3 · Arabic letters',
        h1=f'From Alif to <span class="yay">Yay!</span><small class="ar-sub">{ar("من الألف إلى الياء")}</small>',
        lead='<strong>Trace it! Color it! Sound it out!</strong> Kylo, Kyra, Reby and Fab teach all 28 Arabic letters, one friendly page at a time. Every word comes with easy sound-it-out help — so no Arabic is needed, for kids or grown-ups.',
        sticker=None,
        facts=[('coral', 'Ages 5–8'), ('sun', 'All 28 Arabic letters'), ('indigo', 'No Arabic needed'), ('teal', 'Paperback · 100 pages')],
        strip=[('28', 'Arabic letters'), ('56', 'letter pages'), ('7', 'letters per friend'), ('0', 'Arabic needed'), ('1', 'certificate to earn')],
        feature='alif',
        inside=[
            ('abc', 'All 28 Letters', '56 pages', 'Two pages for every letter: color the big letter, watch it change inside a word, say it with each vowel — then trace it and find it.'),
            ('chat', 'Sound It Out', 'every word', 'Each Arabic word is split into little sound boxes with English letters. Read them right to left and say the word!'),
            ('heart', 'Four Friends, 7 Letters Each', '4 friends', f'Kylo teaches {ar("أ")} to {ar("خ")}, Kyra {ar("د")} to {ar("ص")}, Reby {ar("ض")} to {ar("ق")} and Fab {ar("ك")} to {ar("ي")}.'),
            ('book', 'Everyday Words', 'real life', 'Good morning, bedtime, animals, colors, shapes, numbers, food, the kitchen and school — words kids use every day.'),
            ('brush', 'Coloring Adventures', 'big scenes', 'Kylo’s jungle and camping trip, Kyra’s garden, Reby’s painting and baking, Fab’s airplane and train.'),
            ('puzzle', 'Games &amp; Review', 'fun practice', 'Which Word?, letter matching and “Do You Remember?” pages help every letter stick.'),
            ('bulb', 'For Grown-Ups', 'easy help', 'A note for parents and a sound key for all 28 sounds — perfect if you don’t speak Arabic.'),
            ('trophy', 'Arabic Letter Certificate', 'the finish', 'Hooray! A certificate and a goodbye page to celebrate learning every letter, from Alif to Yay!'),
        ],
        inside_note='Teaches Standard Arabic — the Arabic used in books and schools.',
        gallery=[(4, 'A Note for Parents'), (5, 'Sound Key'), (6, 'Meet the Friends'), (7, 'Kylo’s Adventure'),
                 (8, 'Alif · Meet the Letter'), (9, 'Alif · Trace It'), (22, 'Good Morning, Kylo!'), (23, 'Kylo’s Morning'),
                 (26, 'Kylo Goes Camping'), (30, 'Kyra’s Adventure'), (48, 'Kyra Meets the Animals'), (53, 'Reby’s Adventure'),
                 (70, 'Reby’s Colors'), (76, 'Fab’s Adventure'), (94, 'Fab’s Numbers'), (99, 'Arabic Letter Certificate'), (100, 'Goodbye, Friend!')],
        details=[('Title', f'From Alif to Yay! · {ar("من الألف إلى الياء")}<br>A fun journey with the Arabic letters · {ar("رحلة ممتعة مع الحروف العربية")}'),
                 ('Created &amp; written by', AUTHOR),
                 ('Age range', '5–8 years (five-year-olds enjoy it most with a grown-up)'),
                 ('Teaches', 'All 28 Arabic letters · Standard Arabic'),
                 ('Instructions', 'English, with sound-it-out help for every Arabic word'),
                 ('Pages', '100 pages'),
                 ('Format', 'Paperback · 8.5 × 11 in (21.6 × 27.9 cm)'),
                 ('Publisher', 'KYREFA Books · First Edition, 2027')],
        faq=[
            ('What age is From Alif to Yay! for?', 'It’s made for ages 5–8. Five-year-olds will enjoy it most with a grown-up beside them; older kids can work through many pages on their own.'),
            ('Do I need to know Arabic?', 'No! Read the English letters out loud and learn together with your child. Every Arabic word comes with sound-it-out help, and there’s a note for parents and a sound key at the front of the book.'),
            ('How do the sound boxes work?', 'Each box is one sound. Start on the right and move left, then say the sounds together — for example qa · ma · r = qamar, “moon”.'),
            ('Which Arabic does the book teach?', 'Standard Arabic, the Arabic used in books and schools. Spoken Arabic changes from place to place, so if your family says a word a little differently, that’s completely normal.'),
            ('What’s inside the book?', 'All 28 letters with two pages each (56 letter pages), sound-it-out words, everyday vocabulary like colors, numbers, animals and school, big coloring adventures with the four friends, review games and an Arabic letter certificate.'),
            ('Is there a coloring book for younger children?', 'Yes — for ages 3–5, try <a href="/books/my-big-abc-coloring-adventure-english-arabic/">My Big ABC Coloring Adventure in English + Arabic</a>.'),
        ],
    ),
]
BY_SLUG = {b['slug']: b for b in BOOKS}
for b in BOOKS:
    b['url'] = f"/books/{b['slug']}/"
    b['buy'] = AMZ + b['asin']


# --------------------------------------------------------------------------- shared bits
def head(title, desc, canonical, og_img, og_alt, og_type, ld, preload=None):
    pre = ''
    if preload:
        pre = (f'<link rel="preload" as="image" href="{preload.format(w=800)}" imagesrcset="{preload.format(w=480)} 480w, '
               f'{preload.format(w=800)} 800w, {preload.format(w=1200)} 1200w" imagesizes="(max-width: 900px) 340px, 460px" fetchpriority="high">\n')
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{canonical}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#1C1F3B">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="KYREFA">
<meta property="og:title" content="{html.escape(title.split(' | ')[0])}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:image" content="{SITE}{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(og_alt)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title.split(' | ')[0])}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{SITE}{og_img}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="/assets/css/style.css">
<script>document.documentElement.classList.remove('no-js')</script>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


def header(cta_href, cta_label, cta_icon='cart', external=False):
    ext = ' rel="noopener" target="_blank"' if external else ''
    return f'''{PART('sprite')}
<header class="site-header" id="top">
  <nav class="wrap nav" aria-label="Main">
    <a class="brand" href="/" aria-label="KYREFA home">
      <img src="/assets/img/brand/logo.webp" width="640" height="143" alt="KYREFA – A Whole World of Imagination">
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <ul class="nav-links" id="nav-links">
      <li><a href="/#books">Our Books</a></li>
      <li><a href="/#friends">Meet the Friends</a></li>
      <li><a href="/#color-online">Color Online</a></li>
      <li><a href="/#free-pages">Free Pages</a></li>
      <li><a href="/#faq">FAQ</a></li>
      <li><a class="btn btn--coral btn--sm" href="{cta_href}"{ext}><svg aria-hidden="true"><use href="#i-{cta_icon}"/></svg>{cta_label}</a></li>
    </ul>
  </nav>
</header>

<main id="main">
'''


def footer():
    books = '\n'.join(f'          <li><a href="{b["url"]}">{b["name"]}</a></li>' for b in BOOKS)
    return f'''</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid footer-grid--4">
      <div>
        <img class="logo" src="/assets/img/brand/logo-dark.webp" width="640" height="148" loading="lazy" alt="KYREFA – A Whole World of Imagination">
        <p>Coloring and learning books in English and Arabic that spark imagination, one page at a time.</p>
      </div>
      <div>
        <h3>Our books</h3>
        <ul>
{books}
          <li><a href="{AMZ_ALL}" rel="noopener" target="_blank">All our books on Amazon ↗</a></li>
        </ul>
      </div>
      <div>
        <h3>Explore</h3>
        <ul>
          <li><a href="/#friends">Meet the Friends</a></li>
          <li><a href="/#color-online">Color Online</a></li>
          <li><a href="/#free-pages">Free Printables</a></li>
          <li><a href="/#faq">FAQ</a></li>
        </ul>
      </div>
      <div>
        <h3>Say hello</h3>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="/privacy">Privacy policy</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>© 2026 KYREFA Books. All rights reserved.</span>
      <span>Kylo, Kyra, Reby and Fab are original characters of KYREFA Books.</span>
      <span>Website by <a href="https://sediamarketing.com/" target="_blank" rel="noopener">Sedia Marketing</a></span>
    </div>
  </div>
</footer>

<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


def cover_img(b, sizes, w=800, lazy=True, cls='', alt=None):
    srcset = ', '.join(f"{b['cover'].format(w=x)} {x}w" for x in (480, 800, 1200))
    load = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    alt = alt or f"Cover of {b['name']}"
    return (f'<img{cls} src="{b["cover"].format(w=w)}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{b["cover_h"][w]}" {load} alt="{html.escape(alt)}">')


def buy_btn(b, label='Buy on Amazon', cls='btn btn--coral'):
    return f'<a class="{cls}" href="{b["buy"]}" rel="noopener" target="_blank"><svg aria-hidden="true"><use href="#i-cart"/></svg>{label}</a>'


def book_card(b, heading='h3'):
    arn = f'<p class="book-card__ar">{ar(b["ar_name"])}</p>' if b['ar_name'] else ''
    return f'''      <article class="book-card book-card--{b['tone']} reveal">
        <a class="book-card__cover" href="{b['url']}" aria-label="{html.escape(b['name'])} – see inside">{cover_img(b, '(max-width: 700px) 70vw, 300px', 480)}</a>
        <div class="book-card__body">
          <ul class="book-card__badges"><li class="lang lang--{b['badge_cls']}">{b['badge']}</li><li>Ages {b['ages']}</li><li>{b['pages']} pages</li></ul>
          <{heading} class="book-card__title"><a href="{b['url']}">{b['name']}</a></{heading}>
          {arn}
          <p>{b['card']}</p>
          <div class="book-card__cta">
            <a class="btn btn--ghost btn--sm" href="{b['url']}"><svg aria-hidden="true"><use href="#i-book"/></svg>See inside</a>
            {buy_btn(b, 'Buy on Amazon', 'btn btn--coral btn--sm')}
          </div>
        </div>
      </article>'''


def faq_block(items, title='Frequently asked questions', sid='faq'):
    det = '\n'.join(f'      <details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items)
    return f'''
<section class="section" id="{sid}" aria-labelledby="{sid}-title">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">Questions</p>
      <h2 id="{sid}-title">{title}</h2>
    </div>
    <div class="faq-list">
{det}
    </div>
  </div>
</section>
'''


def strip_text(s):
    import re
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def faq_ld(items):
    return {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': strip_text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip_text(a)}} for q, a in items]}


ORG = {'@type': 'Organization', '@id': f'{SITE}/#org', 'name': 'KYREFA Books', 'alternateName': 'KYREFA',
       'slogan': 'A Whole World of Imagination', 'url': f'{SITE}/', 'logo': f'{SITE}/assets/img/brand/logo.png', 'email': EMAIL}
PERSON = {'@type': 'Person', '@id': f'{SITE}/#rebecca-roukoz', 'name': AUTHOR}


def book_ld(b):
    d = {'@type': 'Book', '@id': f"{SITE}{b['url']}#book", 'name': strip_text(b['full_name']), 'url': f"{SITE}{b['url']}",
         'image': f"{SITE}{b['cover_jpg']}", 'description': b['desc'], 'author': {'@id': PERSON['@id']},
         'publisher': {'@id': ORG['@id']}, 'bookFormat': 'https://schema.org/Paperback', 'bookEdition': 'First Edition',
         'numberOfPages': b['pages'], 'inLanguage': b['langs'] if len(b['langs']) > 1 else b['langs'][0],
         'typicalAgeRange': f"{b['age_min']}-{b['age_max']}",
         'audience': {'@type': 'PeopleAudience', 'suggestedMinAge': b['age_min'], 'suggestedMaxAge': b['age_max']},
         'sameAs': [b['buy']], 'identifier': {'@type': 'PropertyValue', 'propertyID': 'ASIN', 'value': b['asin']},
         'character': [{'@type': 'Person', 'name': n} for n in ('Kylo the Bear', 'Kyra the Turtle', 'Reby the Bunny', 'Fab the Penguin')]}
    if b['ar_name']:
        d['alternateName'] = b['ar_name']
    if b['year']:
        d['copyrightYear'] = b['year']
    return d


# --------------------------------------------------------------------------- book page sections
def floats(b):
    a, z = {'coral': ('A', 'Z'), 'teal': ('A', 'ب'), 'indigo': ('أ', 'ي')}[b['tone']]
    fa = lambda ch: ' float-letter--ar" lang="ar' if '\u0600' <= ch <= '\u06ff' else ''
    return (f'<span class="float-letter{fa(a)}" style="color:var(--sun);left:-70px;top:4%" aria-hidden="true">{a}</span>\n'
            f'        <span class="float-letter{fa(z)}" style="color:var(--teal);right:-60px;bottom:30%;animation-delay:-2s" aria-hidden="true">{z}</span>')


def hero(b):
    facts = '\n'.join(f'        <li><span class="dot" style="background:var(--{c})"></span>{t}</li>' for c, t in b['facts'])
    return f'''
<section class="hero hero--{b['tone']}" aria-labelledby="hero-title">
  <span class="blob blob--1"></span><span class="blob blob--2"></span><span class="blob blob--3"></span>
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/#books">Books</a></li><li aria-current="page">{b['name']}</li></ol></nav>
  </div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><img src="/assets/img/brand/clover-160.webp" width="18" height="18" alt="">{b['eyebrow']}</p>
      <h1 id="hero-title">{b['h1']}</h1>
      <p class="hero-lead">{b['lead']}</p>
      <div class="hero-cta">
        {buy_btn(b)}
        <a class="btn btn--ghost" href="#peek"><svg aria-hidden="true"><use href="#i-book"/></svg>Look inside</a>
      </div>
      <ul class="hero-facts" aria-label="Book highlights">
{facts}
      </ul>
    </div>
    <div class="hero-art">
      <div class="book">
        {floats(b)}
        {f'<div class="sticker sticker--new" aria-hidden="true"><span>{b["sticker"]}</span></div>' if b['sticker'] else ''}
        <div class="book-3d">
          {cover_img(b, '(max-width: 900px) 340px, 460px', 800, lazy=False, alt=f"Cover of {b['name']} with Kylo, Kyra, Reby and Fab")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="strip" aria-label="At a glance">
  <ul class="wrap">
''' + '\n'.join(f'    <li><strong>{n}</strong>{t}</li>' for n, t in b['strip']) + '''
  </ul>
</section>
'''


def feature(b):
    if b.get('feature') == 'bilingual':
        words = [('Apple', 'تفاحة'), ('Bear', 'دب'), ('Cat', 'قطة'), ('Cow', 'بقرة'), ('Truck', 'شاحنة'),
                 ('Strawberry', 'فراولة'), ('Sea Turtle', 'سلحفاة بحرية'), ('Unicorn', 'وحيد القرن')]
        chips = '\n'.join(f'        <li><span class="w-en">{e}</span><span class="w-ar" lang="ar" dir="rtl">{a}</span></li>' for e, a in words)
        return f'''
<section class="section feature" aria-labelledby="feature-title">
  <div class="wrap feature-grid">
    <div class="reveal">
      <p class="eyebrow">Every word, two languages</p>
      <h2 id="feature-title">Color in English. <span lang="ar" dir="rtl">لوّن بالعربية!</span></h2>
      <p class="feature-lead">Each picture is labeled in both languages, so every page becomes a little vocabulary lesson. Say the English word, say the Arabic word, and color away!</p>
      <ul class="word-chips">
{chips}
      </ul>
    </div>
    <div class="feature-pages reveal" aria-hidden="true">
      <div class="pg pg--a"><img src="/assets/img/books/{b['slug']}/thumbs/p021.webp" width="420" height="544" loading="lazy" alt=""></div>
      <div class="pg pg--b"><img src="/assets/img/books/{b['slug']}/thumbs/p020.webp" width="420" height="544" loading="lazy" alt=""></div>
    </div>
  </div>
</section>
'''
    if b.get('feature') == 'alif':
        return f'''
<section class="section feature" aria-labelledby="feature-title">
  <div class="wrap feature-grid">
    <div class="reveal">
      <p class="eyebrow">How every letter works</p>
      <h2 id="feature-title">Sound it out, one little box at a time</h2>
      <p class="feature-lead">Every Arabic word is split into sound boxes with English letters underneath. Start on the right, move left, then say the sounds together.</p>
      <div class="sound-demo" aria-label="Example: qamar means moon">
        <ol class="sound-boxes" dir="rtl">
          <li><span lang="ar">قَ</span><small>qa</small></li>
          <li><span lang="ar">مَ</span><small>ma</small></li>
          <li><span lang="ar">ر</span><small>r</small></li>
        </ol>
        <p><span class="arrow" aria-hidden="true">←</span> read right to left · <strong>qamar = moon</strong></p>
      </div>
      <ol class="steps">
        <li><strong>Meet it.</strong> Color the big letter and see how it changes inside a word.</li>
        <li><strong>Say it.</strong> Practice the letter with every short and long vowel.</li>
        <li><strong>Trace it &amp; find it.</strong> Start at the big dot, trace a word from right to left, then hunt for the letter.</li>
      </ol>
    </div>
    <div class="feature-pages reveal" aria-hidden="true">
      <div class="pg pg--a"><img src="/assets/img/books/{b['slug']}/thumbs/p008.webp" width="420" height="544" loading="lazy" alt=""></div>
      <div class="pg pg--b"><img src="/assets/img/books/{b['slug']}/thumbs/p009.webp" width="420" height="544" loading="lazy" alt=""></div>
    </div>
  </div>
</section>
'''
    return ''


def inside(b):
    if 'inside_html' in b:
        return '\n' + PART('book1-inside')
    cards = '\n'.join(
        f'      <div class="cat reveal"><span class="cat-icon"><svg aria-hidden="true"><use href="#i-{ic}"/></svg></span><div><h3>{t} <span class="count">{c}</span></h3><p>{d}</p></div></div>'
        for ic, t, c, d in b['inside'])
    return f'''
<section class="section inside" id="inside" aria-labelledby="inside-title">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">What's inside</p>
      <h2 id="inside-title">What your child will find inside</h2>
    </div>
    <div class="inside-grid">
{cards}
    </div>
    <p class="inside-note reveal">{b['inside_note']}</p>
  </div>
</section>
'''


LIGHTBOX = '''  <dialog class="lightbox" id="lightbox" aria-label="Page preview">
    <div class="lb-inner">
      <img id="lb-img" src="data:," alt="">
      <p class="lb-cap" id="lb-cap"></p>
      <button class="lb-btn lb-prev" id="lb-prev" aria-label="Previous page"><svg aria-hidden="true"><use href="#i-left"/></svg></button>
      <button class="lb-btn lb-next" id="lb-next" aria-label="Next page"><svg aria-hidden="true"><use href="#i-right"/></svg></button>
      <button class="lb-close" id="lb-close" aria-label="Close preview"><svg aria-hidden="true"><use href="#i-x"/></svg></button>
    </div>
  </dialog>'''


def gallery(b):
    if 'gallery_html' in b:
        return '\n' + PART('book1-peek')
    items = []
    for n, cap in b['gallery']:
        base = f"/assets/img/books/{b['slug']}"
        capd = cap.replace(' · ', ' · <span lang="ar" dir="rtl">', 1) + '</span>' if any('\u0600' <= ch <= '\u06ff' for ch in cap) else cap
        items.append(f'      <li><button class="page-btn" data-full="{base}/pages/p{n:03d}.webp" data-cap="{html.escape(cap)}"><span class="frame">'
                     f'<img src="{base}/thumbs/p{n:03d}.webp" width="420" height="544" loading="lazy" alt="{html.escape(cap)} – page from {html.escape(b["name"])}"></span>'
                     f'<span class="cap">{capd}</span></button></li>')
    return f'''
<section class="section peek" id="peek" aria-labelledby="peek-title">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">Peek inside</p>
      <h2 id="peek-title">Flip through the pages</h2>
      <p>Real pages from the book. Tap any page to see it up close.</p>
    </div>
    <ul class="gallery" id="gallery">
{chr(10).join(items)}
    </ul>
  </div>
{LIGHTBOX}
</section>
'''


def details(b):
    rows = '\n'.join(f'        <tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in b['details'])
    return f'''
<section class="section" id="details" aria-labelledby="details-title">
  <div class="wrap details-grid">
    <div class="details-covers reveal">
      <figure>{cover_img(b, '(max-width: 860px) 45vw, 220px', 480, alt=f"Front cover of {b['name']}")}<figcaption>Front</figcaption></figure>
      <figure><img src="{b['back']}" width="800" height="{b['back_h']}" loading="lazy" alt="Back cover of {html.escape(b['name'])}"><figcaption>Back</figcaption></figure>
    </div>
    <div class="reveal">
      <p class="eyebrow">Book details</p>
      <h2 id="details-title">Everything you need to know</h2>
      <table class="spec">
{rows}
      </table>
      <div class="hero-cta" style="margin-top:1.75rem">
        {buy_btn(b)}
      </div>
    </div>
  </div>
</section>
'''


def more_books(b):
    others = [o for o in BOOKS if o is not b]
    cards = '\n'.join(book_card(o) for o in others)
    return f'''
<section class="section more-books" aria-labelledby="more-title">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">More KYREFA books</p>
      <h2 id="more-title">More adventures with the four friends</h2>
    </div>
    <div class="books-grid books-grid--2">
{cards}
    </div>
  </div>
</section>
'''


def final_cta(b):
    return f'''
<section class="section final" aria-labelledby="final-title">
  <div class="wrap reveal">
    {GROUP_IMG}
    <h2 id="final-title">Your child’s adventure starts here</h2>
    <p>Grab the crayons — Kylo, Kyra, Reby and Fab are ready to color, learn and play.</p>
    <div class="hero-cta">
      {buy_btn(b)}
      <a class="btn btn--ghost" href="/#free-pages"><svg aria-hidden="true"><use href="#i-download"/></svg>Free pages</a>
    </div>
  </div>
</section>
'''


def book_page(b):
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE}/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Books', 'item': f'{SITE}/#books'},
        {'@type': 'ListItem', 'position': 3, 'name': b['name'], 'item': f"{SITE}{b['url']}"}]}
    ld = {'@context': 'https://schema.org', '@graph': [ORG, PERSON, book_ld(b), crumbs, faq_ld(b['faq'])]}
    out = head(b['title'], b['desc'], b['url'], b['og'], f"{b['name']} cover with Kylo, Kyra, Reby and Fab", 'book', ld, preload=b['cover'])
    out += header(b['buy'], 'Buy on Amazon', external=True)
    out += hero(b) + feature(b) + inside(b) + gallery(b) + details(b) + faq_block(b['faq']) + more_books(b) + final_cta(b)
    out += footer()
    path = PUBLIC / 'books' / b['slug'] / 'index.html'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(out)
    return path


# --------------------------------------------------------------------------- home
HOME_FAQ = [
    ('Which KYREFA book is right for my child?', '<strong>Ages 3–5, English:</strong> <a href="/books/my-big-abc-coloring-adventure/">My Big ABC Coloring Adventure</a>. <strong>Ages 3–5, English and Arabic:</strong> <a href="/books/my-big-abc-coloring-adventure-english-arabic/">the English + Arabic edition</a>. <strong>Ages 5–8, learning the Arabic letters:</strong> <a href="/books/from-alif-to-yay/">From Alif to Yay!</a>'),
    ('What’s the difference between the English and the English + Arabic edition?', 'They share the same characters and coloring pages. The English + Arabic edition labels every word and title in both languages, and adds an English alphabet chart, an Arabic alphabet chart and an Arabic letter to trace on every A–Z page.'),
    ('Do I need to speak Arabic to use From Alif to Yay!?', 'No. Every Arabic word comes with easy sound-it-out help in English letters, and the book starts with a note for parents and a sound key for all 28 letters.'),
    ('Can I try some pages for free?', 'Yes! <a href="#free-pages">Download 5 free printable pages</a>, or <a href="#color-online">color pages online</a> right here on the site.'),
    ('Where can I buy KYREFA books?', 'All our books are available as paperbacks on Amazon. Each book page has a direct “Buy on Amazon” link.'),
    ('Who creates KYREFA books?', f'Every KYREFA book is created and written by {AUTHOR} and published by KYREFA Books, a small family-run studio.'),
    ('Can I copy pages for my classroom?', f'Our books are for personal use. Teachers and schools who’d like to use pages with a class can email <a href="mailto:{EMAIL}">{EMAIL}</a> — we’d love to help.'),
]


def home():
    b1, b2, b3 = BOOKS
    item_list = {'@type': 'ItemList', 'name': 'KYREFA books', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': f"{SITE}{b['url']}", 'name': b['name']} for i, b in enumerate(BOOKS)]}
    website = {'@type': 'WebSite', '@id': f'{SITE}/#website', 'url': f'{SITE}/', 'name': 'KYREFA', 'publisher': {'@id': ORG['@id']}, 'inLanguage': 'en-US'}
    ld = {'@context': 'https://schema.org', '@graph': [ORG, website, PERSON, item_list] + [book_ld(b) for b in BOOKS] + [faq_ld(HOME_FAQ)]}
    out = head('KYREFA – Coloring &amp; Learning Books for Kids in English and Arabic',
               'Coloring and learning books starring Kylo, Kyra, Reby and Fab: an ABC coloring book for ages 3–5 in English or English + Arabic, and From Alif to Yay! for learning the 28 Arabic letters, ages 5–8.',
               '/', '/assets/img/og-home.jpg', 'Three KYREFA books with Kylo, Kyra, Reby and Fab', 'website', ld)
    out += header('/#books', 'Our Books', 'book')
    fan = f'''
        <a class="fan fan--l" href="{b2['url']}" aria-label="{html.escape(b2['name'])}">{cover_img(b2, '(max-width: 900px) 44vw, 270px', 480, lazy=False)}</a>
        <a class="fan fan--r" href="{b3['url']}" aria-label="{html.escape(b3['name'])}">{cover_img(b3, '(max-width: 900px) 44vw, 270px', 480, lazy=False)}</a>
        <a class="fan fan--c" href="{b1['url']}" aria-label="{html.escape(b1['name'])}">{cover_img(b1, '(max-width: 900px) 50vw, 310px', 480, lazy=False)}</a>'''
    out += f'''
<section class="hero hero--home" aria-labelledby="hero-title">
  <span class="blob blob--1"></span><span class="blob blob--2"></span><span class="blob blob--3"></span>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><img src="/assets/img/brand/clover-160.webp" width="18" height="18" alt="">A whole world of imagination</p>
      <h1 id="hero-title">Coloring &amp; learning books for kids <span class="hl">in English and Arabic</span></h1>
      <p class="hero-lead">Meet <strong>Kylo, Kyra, Reby and Fab</strong> — four adorable friends who make learning feel like play. Big, joyful ABC coloring books for ages 3–5, and a first Arabic letters book for ages 5–8.</p>
      <div class="hero-cta">
        <a class="btn btn--coral" href="#books"><svg aria-hidden="true"><use href="#i-book"/></svg>Explore our books</a>
        <a class="btn btn--ghost" href="#color-online"><svg aria-hidden="true"><use href="#i-brush"/></svg>Color a page free</a>
      </div>
      <ul class="hero-facts" aria-label="Highlights">
        <li><span class="dot" style="background:var(--coral)"></span>3 books</li>
        <li><span class="dot" style="background:var(--sun)"></span>Ages 3–8</li>
        <li><span class="dot" style="background:var(--indigo)"></span>English &amp; Arabic</li>
        <li><span class="dot" style="background:var(--teal)"></span>Paperbacks on Amazon</li>
      </ul>
    </div>
    <div class="hero-art">
      <div class="fan-wrap">
        <span class="float-letter" style="color:var(--sun);left:-30px;top:-4%" aria-hidden="true">A</span>
        <span class="float-letter float-letter--ar" style="color:var(--teal);right:-20px;bottom:6%;animation-delay:-2s" aria-hidden="true" lang="ar">ب</span>{fan}
      </div>
    </div>
  </div>
</section>

<section class="section shelf" id="books" aria-labelledby="books-title">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">Our books</p>
      <h2 id="books-title">Find the perfect book for your child</h2>
      <p>Every KYREFA book stars the same four friends, so kids can grow up with them — from first crayons to first Arabic letters.</p>
    </div>
    <div class="books-grid">
{chr(10).join(book_card(b) for b in BOOKS)}
    </div>
    <div class="chooser reveal">
      <h3>Which one is right for us?</h3>
      <ul>
        <li><span class="age">3–5</span><span><strong>Learning the ABCs in English?</strong> Start with <a href="{b1['url']}">My Big ABC Coloring Adventure</a>.</span></li>
        <li><span class="age age--teal">3–5</span><span><strong>Growing up with English and Arabic?</strong> Choose the <a href="{b2['url']}">English + Arabic edition</a>.</span></li>
        <li><span class="age age--indigo">5–8</span><span><strong>Ready to read and write Arabic letters?</strong> Go <a href="{b3['url']}">From Alif to Yay!</a> — no Arabic needed.</span></li>
      </ul>
    </div>
    <p class="all-books reveal"><a class="btn btn--light" href="{AMZ_ALL}" rel="noopener" target="_blank"><svg aria-hidden="true"><use href="#i-cart"/></svg>See all our books on Amazon</a></p>
  </div>
</section>

{PART('friends')}
{PART('studio')}
{PART('benefits')}
{PART('free')}
<section class="section story" id="about" aria-labelledby="about-title">
  <div class="wrap story-inner reveal">
    <img class="clover" src="/assets/img/brand/clover-160.webp" width="160" height="160" loading="lazy" alt="">
    <p class="eyebrow">About KYREFA</p>
    <h2 id="about-title">A whole world of imagination</h2>
    <p>KYREFA is a small, family-run book studio. We make coloring and learning books that make little ones smile — gentle characters, joyful pages and simple learning woven into play, in English and in Arabic.</p>
    <p>Every book is created and written by <strong>{AUTHOR}</strong>, with Kylo, Kyra, Reby and Fab leading the way. Three books so far — and many more adventures to come.</p>
  </div>
</section>
{faq_block(HOME_FAQ)}
<section class="section final" aria-labelledby="final-title">
  <div class="wrap reveal">
    {GROUP_IMG}
    <h2 id="final-title">Your child’s adventure starts here</h2>
    <p>Grab the crayons — Kylo, Kyra, Reby and Fab are ready to color, learn and play.</p>
    <div class="hero-cta">
      <a class="btn btn--coral" href="#books"><svg aria-hidden="true"><use href="#i-book"/></svg>Explore our books</a>
      <a class="btn btn--ghost" href="/assets/downloads/kyrefa-free-coloring-pages.pdf" download><svg aria-hidden="true"><use href="#i-download"/></svg>Free pages</a>
    </div>
  </div>
</section>
'''
    out += footer()
    (PUBLIC / 'index.html').write_text(out)


def sitemap(lastmod):
    urls = ['/'] + [b['url'] for b in BOOKS] + ['/privacy']
    imgs = {b['url']: b['cover_jpg'] for b in BOOKS}
    rows = []
    for u in urls:
        img = f"\n    <image:image><image:loc>{SITE}{imgs[u]}</image:loc></image:image>" if u in imgs else ''
        rows.append(f'  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{lastmod}</lastmod>{img}\n  </url>')
    (PUBLIC / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(rows) + '\n</urlset>\n')


if __name__ == '__main__':
    import datetime
    home()
    for b in BOOKS:
        print('built', book_page(b).relative_to(PUBLIC.parent))
    sitemap(datetime.date.today().isoformat())
    print('built public/index.html and public/sitemap.xml')
