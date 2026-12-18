"""Trust pages: /about/ (about + editorial policy, indexed) and /legal/ (privacy + terms, noindex). EN + RU.
Only facts we know; update when anything here changes (contacts, data handling, AI use)."""
import json, re
from layout import chrome_top, chrome_bottom, prefix, redirect_js, SITE, e
from blog import render_body, BLOG_UI

UPDATED = '2026-12-18'

T = {
 'en': dict(
  about=dict(
   slug='about', crumb='About', tag='About GURO PSP',
   title='About GURO PSP and our editorial policy',
   seo_title='About GURO PSP: Team, Independence, Editorial Policy | GURO PSP',
   desc='Who is behind GURO PSP, what we do and do not do, how we write and check our articles, how we use AI and how to report a mistake.',
   lead='GURO PSP is a payments consulting team for iGaming operators. This page explains who we are, how we work and how the articles on this site are written and checked.',
   body=[
    ('h2', 'who', 'Who we are'),
    ('p', 'GURO PSP audits and improves the deposit flow of online casinos and sportsbooks: the cashier, payment providers (PSPs), the gateway, smart routing and cascading, monitoring and alerts, and contracts with providers. We work from the operator’s side.'),
    ('p', 'GURO PSP is part of GURO, a group of products for people in iGaming founded by **Artem Guro**: a private industry community, the GURO ID reputation platform and iGaming School. See the [GURO ecosystem](/ecosystem/) page.'),
    ('h2', 'independence', 'Independence'),
    ('ul', [
      'We do not sell PSPs or payment orchestrators and do not take commissions from them. The choice of provider always stays with the client.',
      'We do not help to bypass card scheme rules, issuer gambling blocks, MCC rules, KYC/AML checks, licensing or local regulation.',
      'There are no paid placements or affiliate links in our articles.',
    ]),
    ('h2', 'editorial', 'Editorial policy'),
    ('p', 'Articles are written by the GURO PSP team with the help of AI writing tools, under fixed rules. AI is a tool for drafting, not a source of facts.'),
    ('ul', [
      '**Facts that change over time** (regulation, card scheme policies, fees, which payment methods a market uses) are checked against public primary sources on the day of publication and written with appropriate caution. If something cannot be verified, it is left out.',
      '**No invented numbers, cases, clients, quotes or people.** Examples are marked as examples.',
      '**What, not how-to.** Articles explain what matters, why, and what it costs to get it wrong. They are general information, not legal, financial or compliance advice for a specific business.',
      '**Dates.** Every article shows when it was published and last updated. When we change an article in substance, the update date changes.',
      '**Pace.** We publish at most two new articles a week and prefer improving existing pages to publishing many thin ones.',
    ]),
    ('h2', 'corrections', 'Corrections'),
    ('p', 'If you see a mistake or an outdated fact, write to us in Telegram: [t.me/GuroArtem](https://t.me/GuroArtem). We check the report, fix the article if needed and change its update date.'),
    ('h2', 'contact', 'Contact'),
    ('p', 'For work enquiries use our Telegram bot [@GuroPSPbot](https://t.me/GuroPSPbot): a short form, then a manager joins the chat. The intro call is free; prices for paid work are on the [home page](/#price).'),
   ],
  ),
  legal=dict(
   slug='legal', crumb='Privacy and terms', tag='Legal',
   title='Privacy and terms',
   seo_title='Privacy and Terms | GURO PSP',
   desc='What data GURO PSP collects on this site and in its Telegram bot, why, who sees it and how to ask for deletion, plus the terms of using this site.',
   lead='This page explains what data we collect, why and how to ask us to delete it, and the terms of using this website.',
   body=[
    ('h2', 'site', 'This website'),
    ('ul', [
      'The site does not set advertising or tracking cookies and has no cookie banner.',
      'Visits are counted with Cloudflare Web Analytics, which works without cookies and shows us aggregated numbers (pages, countries, referrers), not individual profiles.',
      'Like any website behind Cloudflare, requests pass through Cloudflare for delivery and security.',
      'Your language choice (English or Russian) is remembered in your own browser (local storage) so the site opens in the same language next time.',
    ]),
    ('h2', 'bot', 'Our Telegram bot'),
    ('ul', [
      'When you write to [@GuroPSPbot](https://t.me/GuroPSPbot) we receive what Telegram shares with bots (your Telegram ID, name and username), your answers to the short form and your messages.',
      'We use them only to reply to you, prepare and provide our services, and see which channels bring enquiries.',
      'They are stored on our hosting server and in our team’s lead table, and are seen only by the GURO PSP team.',
      'A short summary of an enquiry may be prepared with an AI service to help the team respond faster.',
      'If you join the partner program, we also store your partner code, the enquiries made through your links and the wallet address you provide for payouts.',
      'We do not sell your data. Broadcast messages from the bot always include an unsubscribe button.',
    ]),
    ('h2', 'delete', 'Your requests'),
    ('p', 'To get a copy of your data or ask us to delete it, write to [t.me/GuroArtem](https://t.me/GuroArtem). We keep enquiry data while we are in contact with you or until you ask us to delete it.'),
    ('h2', 'terms', 'Terms of use'),
    ('ul', [
      'The information on this site is general and is not legal, financial or compliance advice for your business.',
      'Prices on the site are indicative. The scope, price and terms of each engagement are agreed individually. Only the intro call is free.',
      'We do not guarantee specific results such as a given approval rate: results depend on your traffic, providers and setup.',
      'Texts and design of this site belong to GURO PSP. You may quote short parts with a link to the source.',
      'Links to other websites are provided for convenience; we are not responsible for their content.',
    ]),
   ],
  ),
 ),
 'ru': dict(
  about=dict(
   slug='about', crumb='О нас', tag='О GURO PSP',
   title='О GURO PSP и наша редакционная политика',
   seo_title='О GURO PSP: команда, независимость, редполитика | GURO PSP',
   desc='Кто стоит за GURO PSP, что мы делаем и чего не делаем, как пишем и проверяем статьи, как используем ИИ и как сообщить нам об ошибке.',
   lead='GURO PSP — команда консалтинга по платежам для iGaming-операторов. Здесь о том, кто мы, как работаем и как пишутся и проверяются статьи на сайте.',
   body=[
    ('h2', 'who', 'Кто мы'),
    ('p', 'GURO PSP проверяет и улучшает путь депозита у онлайн-казино и букмекеров: кассу, платёжных провайдеров (PSP), шлюз, смарт-роутинг и каскадинг, мониторинг и алерты, договоры с провайдерами. Мы работаем на стороне оператора.'),
    ('p', 'GURO PSP — часть GURO, группы продуктов для людей из iGaming, которую основал **Артём Гуро**: закрытое отраслевое комьюнити, платформа репутации GURO ID и iGaming School. Подробнее на странице [экосистемы GURO](/ru/ecosystem/).'),
    ('h2', 'independence', 'Независимость'),
    ('ul', [
      'Мы не продаём PSP и платёжные оркестраторы и не получаем от них комиссий. Выбор провайдера всегда остаётся за клиентом.',
      'Мы не помогаем обходить правила платёжных систем, блокировки банков-эмитентов, правила MCC, проверки KYC/AML, лицензирование и местное регулирование.',
      'В статьях нет платных размещений и партнёрских ссылок.',
    ]),
    ('h2', 'editorial', 'Редакционная политика'),
    ('p', 'Статьи пишет команда GURO PSP с помощью ИИ-инструментов, по постоянным правилам. ИИ для нас — инструмент для черновика, а не источник фактов.'),
    ('ul', [
      '**Факты, которые меняются** (регулирование, правила платёжных систем, комиссии, популярные в стране методы оплаты), сверяем с открытыми первоисточниками в день публикации и формулируем осторожно. Что не удалось проверить, в текст не попадает.',
      '**Никаких выдуманных цифр, кейсов, клиентов, цитат и людей.** Примеры помечены как примеры.',
      '**Что и почему, а не инструкция.** Статьи объясняют, что важно, почему и чего стоит ошибка. Это общая информация, а не юридическая, финансовая или комплаенс-консультация для конкретного бизнеса.',
      '**Даты.** У каждой статьи видны даты публикации и обновления. Если статья меняется по существу, меняется и дата обновления.',
      '**Темп.** Не больше двух новых статей в неделю. Мы лучше доработаем существующую страницу, чем выпустим много слабых.',
    ]),
    ('h2', 'corrections', 'Исправления'),
    ('p', 'Если вы нашли ошибку или устаревший факт, напишите нам в Telegram: [t.me/GuroArtem](https://t.me/GuroArtem). Мы проверим, при необходимости исправим статью и обновим её дату.'),
    ('h2', 'contact', 'Связь'),
    ('p', 'По работе пишите в нашего Telegram-бота [@GuroPSPbot](https://t.me/GuroPSPbot): короткая анкета, дальше к чату подключается менеджер. Интро-звонок бесплатный, цены на платную работу — на [главной](/ru/#price).'),
   ],
  ),
  legal=dict(
   slug='legal', crumb='Конфиденциальность и условия', tag='Правовая информация',
   title='Конфиденциальность и условия',
   seo_title='Конфиденциальность и условия | GURO PSP',
   desc='Какие данные GURO PSP собирает на сайте и в Telegram-боте, зачем, кто их видит и как попросить удаления, а также условия пользования сайтом.',
   lead='Здесь о том, какие данные мы собираем, зачем и как попросить их удалить, и об условиях пользования сайтом.',
   body=[
    ('h2', 'site', 'Сайт'),
    ('ul', [
      'Сайт не ставит рекламные и отслеживающие cookie, поэтому баннера о cookie нет.',
      'Посещения считает Cloudflare Web Analytics. Он работает без cookie и показывает нам общие цифры (страницы, страны, источники переходов), а не профили людей.',
      'Как у любого сайта за Cloudflare, запросы проходят через Cloudflare для доставки и защиты.',
      'Выбор языка (английский или русский) запоминается в вашем же браузере (local storage), чтобы в следующий раз сайт открылся на том же языке.',
    ]),
    ('h2', 'bot', 'Наш Telegram-бот'),
    ('ul', [
      'Когда вы пишете в [@GuroPSPbot](https://t.me/GuroPSPbot), мы получаем то, что Telegram передаёт ботам (ваш Telegram ID, имя и username), ответы на короткую анкету и ваши сообщения.',
      'Мы используем их только чтобы ответить вам, подготовить и оказать услуги и понять, какие каналы приводят заявки.',
      'Данные хранятся на нашем хостинге и в таблице заявок команды, их видит только команда GURO PSP.',
      'Краткое резюме заявки может готовиться с помощью ИИ-сервиса, чтобы команда отвечала быстрее.',
      'Если вы участвуете в партнёрской программе, мы также храним ваш партнёрский код, заявки по вашим ссылкам и адрес кошелька для выплат.',
      'Мы не продаём ваши данные. В каждой рассылке бота есть кнопка «Отписаться».',
    ]),
    ('h2', 'delete', 'Ваши запросы'),
    ('p', 'Чтобы получить копию своих данных или попросить их удалить, напишите в [t.me/GuroArtem](https://t.me/GuroArtem). Данные заявки мы храним, пока общаемся с вами, или до вашей просьбы удалить их.'),
    ('h2', 'terms', 'Условия пользования'),
    ('ul', [
      'Информация на сайте общая и не является юридической, финансовой или комплаенс-консультацией для вашего бизнеса.',
      'Цены на сайте ориентировочные. Объём, цена и условия каждой работы согласуются отдельно. Бесплатный только интро-звонок.',
      'Мы не гарантируем конкретный результат, например определённую проходимость: он зависит от вашего трафика, провайдеров и настройки.',
      'Тексты и дизайн сайта принадлежат GURO PSP. Можно цитировать короткие фрагменты со ссылкой на источник.',
      'Ссылки на другие сайты даны для удобства, за их содержание мы не отвечаем.',
    ]),
   ],
  ),
 ),
}

PAGES = ('about', 'legal')


def links(h):
    # [text](url) -> link; render_body escapes text but leaves brackets and URLs intact
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m[2]}"' + ('' if m[2].startswith('/') else ' rel="noopener"') + f'>{m[1]}</a>', h)


def url(page, lang):
    return SITE + prefix(lang) + page + '/'


def render(page, lang, D, ver):
    C = T[lang][page]; U = BLOG_UI[lang]; home = prefix(lang)
    u = url(page, lang)
    org = SITE + '/#org'
    g = [{'@type': 'AboutPage' if page == 'about' else 'WebPage', '@id': u + '#webpage', 'url': u, 'name': C['title'],
          'description': C['desc'], 'inLanguage': lang, 'dateModified': UPDATED, 'isPartOf': {'@id': SITE + '/#website'},
          'about': {'@id': org}, 'breadcrumb': {'@id': u + '#breadcrumb'}},
         {'@type': 'BreadcrumbList', '@id': u + '#breadcrumb', 'itemListElement': [
             {'@type': 'ListItem', 'position': 1, 'name': 'GURO PSP', 'item': SITE + home},
             {'@type': 'ListItem', 'position': 2, 'name': C['crumb'], 'item': u}]}]
    if page == 'about':
        g.insert(0, {'@type': 'Organization', '@id': org, 'name': 'GURO PSP', 'url': SITE + '/',
                     'publishingPrinciples': url('about', 'en') + '#editorial',
                     'founder': {'@type': 'Person', 'name': 'Artem Guro', 'sameAs': ['https://t.me/GuroArtem']}})
    ld = json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')
    redirect = redirect_js('/ru/' + page + '/') if lang == 'en' else ''
    robots = 'index, follow, max-image-preview:large, max-snippet:-1' if page == 'about' else 'noindex, follow'
    fd = U.get('updated', 'Updated')
    body = f'''<main>
<article class="art">
<header class="art-hero">
  <div class="wrap art-wrap">
    <nav class="crumbs" aria-label="Breadcrumb" data-intro><a href="{home}">GURO PSP</a><span aria-hidden="true">/</span><span aria-current="page">{e(C['crumb'])}</span></nav>
    <p class="art-meta" data-intro><span class="art-tag">{e(C['tag'])}</span></p>
    <h1 class="display art-title" data-intro>{e(C['title'])}</h1>
    <p class="lead art-lead" data-intro>{e(C['lead'])}</p>
  </div>
</header>
<div class="wrap art-grid">
  <aside class="art-toc" aria-label="{e(U['toc'])}"><p>{e(U['toc'])}</p><ol>{''.join(f'<li><a href="#{b[1]}">{e(b[2])}</a></li>' for b in C['body'] if b[0] == 'h2')}</ol></aside>
  <div class="prose">
{links(render_body(C['body'], lang, U))}
    <p class="art-upd">{e(fd)}: <time datetime="{UPDATED}">{UPDATED}</time> · GURO PSP</p>
  </div>
</div>
</article>
</main>
'''
    return chrome_top(lang, D, ver, C['seo_title'], C['desc'], C['title'], u, url(page, 'en'), url(page, 'ru'), ld, redirect,
                      'site_' + page, robots=robots) + body + chrome_bottom(lang, D, ver)
