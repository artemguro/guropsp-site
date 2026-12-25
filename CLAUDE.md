# GuroPSP.com — how to work with this repo

GURO PSP is an iGaming payments consulting business (cashier/PSP audits, smart routing and cascading,
dashboards and alerting, PSP sourcing). Owner: Artem. The site is bilingual: EN at `/`, RU at `/ru/`.

## Publishing = push to `main`
The hosting pulls this repo automatically every 10 minutes (`deploy/pull.php`, cron on the server):
when `site/VERSION` changes, files from `site/` are copied to the web root. It never deletes files.
New sitemap URLs are pinged to Bing/Yandex via IndexNow by the server script. So: edit `src/`,
run `python3 build.py`, commit both `src/` and `site/`, push to `main`. That's the whole deploy.

## Adding a blog article
1. Add a dict to `src/blog_articles.py` (same structure as the existing ones), with `ru` and `en` versions,
   and append it to `ARTICLES` at the bottom of that file.
   - `slug`: English, lowercase, hyphens. `service`: `payments-audit` or `routing-cascading`.
   - `date` / `updated`: today (ISO). `read`: honest reading time.
   - Block types: `('h2', id, text)`, `('h3', text)`, `('p', text)`, `('ul'|'ol', [items])`, `('table', cols, rows[, 'plain'])`, `('note', text)`, `('cta', service_slug)`.
     Only `**bold**` inline markup. Put one `cta` block roughly in the middle.
   - 2 short FAQ items. `seo_title` ends with ` | GURO PSP`, ≤ ~70 chars before it. `desc` 140–160 chars.
2. `python3 build.py` — must print `built`; EN pages must contain no Cyrillic except the "Русская версия" switch label.
3. Optionally render-check with Playwright (`python3 -m http.server` in `site/`).
   - `build.py` auto-generates the article's social preview `src/og/<slug>-<lang>.jpg` (tools/og.py, needs Playwright).
     If it prints a WARNING instead, run `python3 tools/og.py` and rebuild. Commit `src/og/` too.
   - The home page "From the blog" block and `site/llms.txt` pick up new articles automatically.
4. Commit and push.

## Content rules (important — articles are published without manual review)
- **Owner's decision (1 Nov 2026): articles must NOT be complete how-to guides.** Explain WHAT matters and WHY,
  show the symptoms, the cost of getting it wrong and how many moving parts there are — but leave out the
  step-by-step implementation (exact rule matrices, configuration steps, full checklists with fixes, templates).
  The reader should understand the problem and see that solving it well takes expertise → our service.
  Still no fluff for its own sake: every paragraph must be true and useful as context. ~500–700 words per language.
- Practical, operator-side expertise. No invented statistics, case numbers, client names or quotes.
- Anything that changes over time (regulation, a bank's or scheme's policy, fees, limits, which methods
  a market uses) must be verified with a web search in the same session, and phrased with appropriate
  hedging. If you can't verify it, leave it out.
- Never advise circumventing card scheme rules, issuer gambling blocks, MCC rules, KYC/AML or licensing.
  Responsible framing for declines like insufficient funds (clear message, player's choice).
- We don't sell PSPs/orchestrators; the choice stays with the client. Keep tone factual, not salesy.
- RU and EN versions must say the same thing; RU is natural Russian, not a word-for-word translation.
- Quality over volume: 1–2 articles per week max.
- The GEO analysis article is the owner's text — don't change it without asking. PSP selection and smart routing were shortened on 1 Nov 2026 with his approval.

## GURO ecosystem (owner's request, 1 Nov 2026)
- GURO PSP is one of the owner's GURO products: GURO ID (guroid.com — reputation: deals/hires confirmed by both sides,
  jobs board), Private Gambling Community (private Telegram community, 5,000+ members, 7 verticals, sponsors Silver/Gold/Platinum,
  join via t.me/GamblingCommunitybot, media kit on request from t.me/GuroArtem), iGaming School (igaming-school.com, RU courses, verifiable certificate).
- Page: `src/ecosystem.py` → `/ecosystem/` and `/ru/ecosystem/`; linked from nav, footer and the home teaser (`#ecosystem`).
  The products must stay visible on the site — don't remove these links.
- **OstrovUA is a separate, non-iGaming project. Never mention or link it anywhere on this site.**
- Where it fits naturally (not in every article), a blog article may mention a related GURO product in one sentence.

## Content plan (next topics, in order — skip ones already in `ARTICLES`)
Already covered: approval rate, decline codes, cashier self-check, GEO analysis, PSP selection, smart routing (BIN, sticky, cascades).
Plan items 1–12 below are all published (item 12, chargebacks and scheme monitoring, on 25 Dec 2026). Item 13 is next.
(Cashier self-check and smart routing were expanded to 500+ words on 4 Dec 2026 at Artem's request.)
1. Payment orchestrator vs in-house gateway: what really differs (payments-audit)
2. Payment metrics: approval rate vs player conversion vs cost per successful deposit — why teams measure the wrong thing (payments-audit)
3. Smart alerting for payments: why dashboards alone don't catch drops (payments-audit)
4. Rolling reserves and settlement delays: what they cost an operator (payments-audit)
5. Casino payments in Canada: cards, Interac, risks — needs fresh web research (payments-audit)
6. Casino payments in Australia and New Zealand — needs fresh web research (payments-audit)
7. Netherlands, UK, France: payments in difficult markets — needs fresh web research (payments-audit)
8. EMI and bank accounts for iGaming businesses — needs fresh web research (payments-audit)
9. PSP redundancy in iGaming: hidden single points of failure in the payment stack (shared acquirer behind "different" PSPs,
   orchestrator or gateway outage, one method per GEO) — what breaks and why, no failover recipe (payments-audit).
   Added 10 Dec 2026 from Search Console queries "psp redundancy igaming", "payment orchestration for igaming".
10. Player withdrawals as part of payments: why slow, failed or unclear payouts cost repeat deposits and trust — pending times,
   closed-loop/return-to-source expectations, payout method coverage per GEO, communication — what matters and why, no process recipe
   (payments-audit). Needs fresh web research for any regulator rules on withdrawal times. Added 11 Dec 2026.
11. PSP contracts: where operators lose money — fines at the provider's discretion, open-ended reserves, payout freezes,
   undocumented deductions, unilateral changes — what to look for and why it matters, no clause templates (payments-audit;
   matches the PSP contracts service). Added 15 Dec 2026.
12. Chargebacks and card-scheme monitoring programs: why dispute ratios matter for an iGaming merchant account and what a breach costs —
   needs fresh web research on current Visa/Mastercard program names and thresholds; no evasion advice (payments-audit). Added 15 Dec 2026.
13. 3DS and SCA friction at the casino cashier: where players drop during authentication and why it differs by issuer and provider —
   needs fresh web research on current PSD2/SCA rules; no exemption-abuse advice (payments-audit). Added 15 Dec 2026.
14. PSP integration in iGaming: what a new PSP connection really involves and why launches slip — hosted page vs API,
   callbacks/webhooks and status mismatches, payouts, per-method testing, reconciliation, monitoring from day one — what matters
   and why, no integration checklist (payments-audit). Added 17 Dec 2026 from Search Console queries "igaming psp integration",
   "psp integration casino" (no matching page; must not duplicate PSP selection or orchestrator articles).
Publishing pace stays at 2 articles a week (Tue, Fri) — reviewed 15 Dec 2026; raising it conflicts with the quality rules.

## Deploy log
- Project passport: the claude.ai Project doc `claude/_ПАСПОРТ_проекта.md` (owner's single overview of the project). If the Project is available, update its date and the affected sections after each deploy or important decision.
- Every notable deploy: back up first (push a `backup/<date>-<what>` branch at the current commit; tag pushes are blocked), then add a row to `DEPLOY_LOG.md`.
- Links to other GURO sites: brand-name anchor, plain followed link, one per page where relevant; no footer link farms; never link HighRisk.

## Do not touch
- `/tg/` on the server (Telegram bot webhook) and anything outside `site/`.
- `site/yandex_8a841c9510d8c0d4.html` and `site/5f3c9e2a7b1d4c8e9a6f0b2d3c4e5f61.txt` (search engine verification / IndexNow key).

## Technical SEO (Nov 2026)
- Per-article OG images in `src/og/`, home "From the blog" block (3 newest), `llms.txt`, View Transitions (CSS), sr-only copies for split-text animations.
- 3D hero falls back to the SVG version on software WebGL (no GPU); 30 fps / no MSAA on weak or touch devices.
- Self-hosted fonts (`src/fonts/`, `SELF_FONTS = True` since 18 Dec 2026; server pull.php accepts woff2).

## Search engines (set up 3–4 Dec 2026)
- Google Search Console `sc-domain:guropsp.com`, Bing Webmaster (`https://guropsp.com/`; logged in only in Artem's own Chrome (Claude in Chrome extension) since 18 Dec 2026, not in the built-in browser; if it is not reachable, skip Bing in reports, IndexNow covers indexing), Yandex Webmaster (`https:guropsp.com:443`, verified by `site/yandex_8a841c9510d8c0d4.html`) — all on Artem's account, used through the built-in browser. Never type passwords.
- Sitemap submitted to Google and Bing. Yandex sitemap section was read-only on 3.12 (Yandex outage) — add it when it works.
- IndexNow: the server deploy script pings new (and, after its server copy is updated, changed-`lastmod`) sitemap URLs; Cloudflare Crawler Hints is ON. Cloudflare AI Crawl Control: nothing blocked; Bot Fight Mode / AI Labyrinth OFF — keep it so.
- robots.txt (generated in build.py) names search and AI bots explicitly; `llms.txt` lists EN and RU articles. www → bare domain is a 301 in `.htaccess`.
- `deploy/pull.php` in this repo is only a COPY of the server script (`/home/igamzpbl/guropsp-deploy/pull.php`, outside the web root) — changing it here does nothing until it is uploaded via cPanel (needs Artem's login). Server copy updated 18 Dec 2026 (old one kept as pull.php.bak-20261218).
- Scheduled tasks: new/updated pages are submitted to Google/Bing/Yandex on Wed and Sat; weekly search summary on Monday.
  Daily lead check (new leads, untaken > 24h) reported to Artem every day; SPF and DMARC (p=none) exist in DNS, checked 18 Dec 2026.
- Rules: no mass templated/AI pages; thin or unreviewed pages get `noindex`; real facts only.

## Quality and budget rules (owner's brief, 4 Dec 2026 — lesson from a sister site demoted by Google for mass AI pages)
- Never mass-produce templated or AI pages. New sections only in batches of 10–30 pages; the next batch only after Google indexed ≥70% of the previous one.
- Every page must add something others don't have (real GURO PSP payments experience, tools, anonymised breakdowns). Retelling other articles is not value.
- Text not proofread by a person must not be indexed: set `'indexable': False` on the article in `src/blog_articles.py`
  → page gets `noindex, follow` and is left out of blog lists, home block, sitemap, RSS and llms.txt. Remove the key once approved.
  Artem's decision (4 Dec 2026): publish automatically, don't ask him — scheduled articles go live indexed right away (1–2 a week is not mass content).
  The top priority is keeping Google's and other search engines' trust: before publishing, run the quality gate below; if a text fails it, don't publish it.
  `'indexable': False` is for anything generated in bulk.
- Quality gate for every new or changed page: a distinct topic not already covered on the site (no near-duplicates or keyword variants);
  ≥ 500 words of useful text per language; facts that change over time verified by web search in the same session (else left out);
  no invented numbers, cases, clients, quotes or people; no how-to recipes (see content rules); no keyword stuffing; max 2 new articles a week.
- Thin pages (< ~300 words of useful text, stubs, filter pages) → noindex. Real facts only; author = real person or the organisation. No black-hat.
- Claude API (shared balance with other projects, $100/month cap): default model Claude Haiku 5.5; Sonnet/Opus only for a few important texts with a hard daily cap in code;
  every scheduled API caller needs a daily call limit in code; no generating "in reserve"; cost estimate + Artem's "yes" before any mass generation;
  a separate API key named `guropsp`.
- Cross-promotion with the sister media site is allowed only as an external industry outlet — never "our media project".
