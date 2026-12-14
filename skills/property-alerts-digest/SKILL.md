---
name: property-alerts-digest
description: >
  One Notion tracker for the flats you're looking at in Catalonia. Paste one or
  more idealista, habitaclia or fotocasa listings (links or text) and each gets
  a row with its cost report and fit score from the catalonia-house-cost skill;
  duplicates and flats already tracked are skipped. With Gmail connected it also
  reads the portals' alert emails. Use when the user says "afegeix aquests pisos
  al seguiment", "afegeix-lo al seguiment", "añade estos pisos al seguimiento",
  "add these flats to my tracker", "processa les alertes", "alertes
  d'idealista/habitaclia/fotocasa", "procesa las alertas", "process today's
  alerts", or asks to run the property alerts for a day or week. Also sets the
  tracker up: "crea el meu seguiment de pisos", "crea el meu seguiment
  d'alertes", "set up my property tracker". Previews alerts read-only: "quantes
  alertes tinc?", "preview my property alerts". Needs the Notion connector and
  the catalonia-house-cost skill; Gmail is optional.
---

# Property tracker and alerts digest (idealista + habitaclia + fotocasa)

Orchestration only. All analysis comes from the **catalonia-house-cost** skill, used exactly
as that skill specifies; this skill never changes its numbers, scoring or report.

Reply in the user's language; if unclear, **default to Catalan**. Address the user as **tu** in
Catalan and **tú** in Spanish (never «vosaltres», «vosotros» or «usted»). Work through every
listing before replying; don't stop to ask between listings.

## Before anything: config, tracker, prerequisites

1. **Read `tracker.md`** in this skill's folder. It gives `tracker_name`, an optional
   `data_source`, the **column map** (`columns`: internal key → Notion column name) and the
   option labels (`fetch_options`, `status_options`). In this file, `[key]` means "the
   Notion column that `columns.key` names" and `fetch:paste_needed` means "the label in
   `fetch_options.paste_needed`". **Never read or write a column by any other name.**
2. **Check the catalonia-house-cost skill is available.** If it isn't, stop and say (in the
   user's language) that this skill needs it: install `catalonia-house-cost.zip` first
   (Plugins → Skills → Añadir → Subir plugin → Subir, the whole zip).
3. **Check the Notion connector is on.** If it isn't, stop and say to enable it (Settings →
   Connectors). **Gmail is needed only to read alerts** (the Procedure and the alert
   preview), so check it only then. If it's missing, say so in one line and offer the paste
   route instead ("Sense Gmail, enganxa aquí els enllaços dels pisos i els afegeixo al
   seguiment"); paste mode and setup work without it. **Gmail is read-only for this skill:**
   only search and read alert emails; never send, draft, label, archive, trash or mark mail.
4. **Find the tracker.** If `data_source` is set, use it. Otherwise search Notion for a
   database titled exactly `tracker_name`:
   - one match → use it;
   - several → list them (title + location) and ask which one; stop until answered;
   - none → don't process anything. Say no tracker was found and offer to create one
     ("Vols que el creï? Digues «crea el meu seguiment de pisos»."). **Never create a
     tracker unless the user asks for it.**
   If the tracker can't be reached, stop and say so.
5. **Check the columns.** Every column in the map must exist in the tracker. If any is
   missing or renamed, stop and list them: the user either renames them back in Notion or
   updates `tracker.md` and re-uploads the skill.

The **alert preview** needs only step 1 and the Gmail connector; skip the other checks for it.
**Paste mode** needs steps 1, 2, 4 and 5, not Gmail.

## Setup mode: create the tracker

Run only when the user asks ("crea el meu seguiment de pisos", or the older "crea el meu
seguiment d'alertes", "set up my property tracker", "crea mi seguimiento"). Ask once where to put it: a Notion page they name, or
private (the default). If a database titled `tracker_name` already exists, say so and
don't create a second one.

Create the database titled `tracker_name` with exactly these columns, named per the map:

| Key | Notion type |
|---|---|
| name | title |
| listing_id | text |
| listing | url |
| town | select (no options yet) |
| price, previous_price, usable_m2, fit_score, cash_to_close, monthly_cost | number (€ format for the price/cost columns) |
| fit_detail, notes | text |
| fetch | select: the three `fetch_options` labels |
| alert_date, processed | date |
| status | select: `status_options.new` plus every `status_options.extra` label |

Then reply with the link and the next steps, in the user's language:
1. Paste the flats you're already looking at (links or listing text, up to 10 at a time)
   and say "afegeix aquests pisos al seguiment".
2. Optional, with Gmail connected: create saved-search email alerts on idealista /
   fotocasa / habitaclia, sent to that Gmail account, and say "processa les alertes"
   whenever you want them read.
3. Use [status] and [notes] freely; leave the other columns to the skill.
4. Don't rename the columns (or update `tracker.md` if you do).

If Gmail is connected, then run the **alert preview** below; otherwise stop here.

## Alert preview (read-only)

Run when the user asks how many alerts they have ("quantes alertes tinc?", "preview my
alerts"), and at the end of setup. **Never write to Notion, never fetch a listing, never
open a link.** Everything comes from the email text and the link URLs.

- **Window:** the last 7 days, or the period the user names.
- **Emails and listing links:** exactly as in steps 1 and 2 of the Procedure (same Gmail
  query, same skip rules, same link table and per-portal rules). Stop after extracting the
  IDs; don't look anything up in the tracker.
- **Unique flats:** distinct listing IDs.
- **Same flat on another portal** (or under another ID): two IDs with the same town, same
  price and m² within ±5, as shown in the emails; if both emails name a neighbourhood, it
  must match too. Email m² is usually built m²; compare like with like. Call these likely
  matches, not certain ones.

Reply in one short block: alert emails read per portal and the window; listing links →
unique flats → of which N look like the same flat as another (pairs as
`portal id = portal id`, one per line, at most 10). End with one line offering to process
them ("Digues «processa les alertes» per analitzar-los").

## Tracker ownership

The skill writes only these columns: [name], [listing_id], [listing], [town], [price],
[previous_price], [usable_m2], [fit_score], [fit_detail], [cash_to_close], [monthly_cost],
[fetch], [alert_date], [processed].

**[status]** and **[notes]** belong to the people using the tracker. Set
[status] = `status_options.new` when a row is created; **never write [status] or [notes]
after that.**

## Procedure

### 1. Window
If the user names a period ("avui", "ahir", "aquesta setmana", "hoy", "this week"), use
that period. Otherwise query the tracker (rows mode) for rows where [alert_date] **is not
empty**, sorted by [processed] descending, limit 1, and search Gmail from that row's
[processed] date (inclusive). Rows added in paste mode have no [alert_date], so they never
move the window. If no row has an [alert_date], search the last 7 days.

Gmail query: `{from:idealista from:alertas@email.habitaclia.com from:enviosfotocasa@fotocasa.es}`
within the window. Use that exact habitaclia sender: other habitaclia mail (contact-request
receipts from `solicitudes@…`) is not an alert. The fotocasa sender also sends non-alert mail
("Has contactado con…" contact receipts, password reset, welcome): skip any fotocasa email
whose subject starts with `Has contactado`, `Recupera` or `Te damos la bienvenida`, and any
that contains no listing links. A contact receipt names a flat the user already contacted: it
is not an alert, so don't process it. Alerts that list several properties count once per listing.

### 2. Extract and normalise
From each email take every link to a listing and normalise it (no `utm_*` or other
parameters):

| Portal | Link in the email | Listing ID | Normalised URL |
|---|---|---|---|
| idealista | `idealista.com/inmueble/<id>/` | `<id>` | `https://www.idealista.com/inmueble/<id>/` |
| habitaclia | `habitaclia.com/i<id>/…/alertas/email/…htm` | `<id>` (digits after `i`) | `https://www.habitaclia.com/i<id>` |
| fotocasa | `fotocasa.es/es/comprar/vivienda/<town>/<features>/<id>/d` | `fc<id>` | the link with query string and `#fragment` removed |

Follow tracking redirects only if the ID isn't visible in the link. idealista and habitaclia
IDs can't collide (9 vs 13–14 digits), so [listing_id] stays the bare number for them.
Fotocasa IDs are also 9 digits and could collide with idealista's, so a fotocasa listing ID
is always prefixed `fc` (e.g. `fc191025643`); the prefix is part of the stored ID in every
tracker lookup. Keep the full path in the fotocasa URL (the `<id>/d` part is what matters,
but the shorter forms are not known to resolve).

**Fotocasa: take only the alert's own results**, not suggestion or ad blocks (anything
under a "similar"/"te puede interesar"-style heading), and ignore non-listing links (app
stores, profile, mortgage simulator, `…/automatic-leads`). Fotocasa's email m² is probably
**built** m²; treat it as built unless the email says útil.

**Fotocasa can be fetched** (checked 2026-10-20: price, útil/construida m², rooms and photo
count came back), so it follows the idealista path in step 4, not the habitaclia one. If a
fetch is ever blocked, fall back to paste-needed exactly as for idealista.

**Habitaclia: take only the alert's own results.** Skip everything from the "Te recomendamos"
heading onward (suggestions outside the alert's filters), and always skip `habitaclia.com/p<id>`
links (new-build developments, not listings). Each listing appears under several links
(`…_img.htm`, `…_titulo.htm`); they are the same ID.

Dedupe by ID within the batch, keeping the most recent email's price. Also note the price,
town and m² the email shows: they are the fallback data in step 4. Habitaclia's email m² is
**built** m², never usable; also note its type and neighbourhood ("Dúplex en Girona - Santa
Eugenia … 131m2").

**Habitaclia can't be fetched by this skill.** Its links redirect through
`habitaclia.com/a/<uuid>`, which habitaclia's robots.txt disallows, so every fetch ends in
"Site disallows automated access". Respect that: don't fetch habitaclia from the email, and
don't look for the listing elsewhere (search, list pages, other sites). Habitaclia listings
always go to **paste-needed** (step 4.1) and are completed when the user pastes the link
(paste mode).

### 3. Look up each ID
Query the tracker in rows mode with filter [listing_id] (text) `string_is` `<id>`.

| Tracker result | Action |
|---|---|
| no row | **New**: process it (step 4), create a row |
| row, same [price] as now | **Already seen**: skip, no fetch, no file |
| row, different price | **Price change**: process it, update that row |
| row with [fetch] = `fetch:paste_needed`, same price | idealista/fotocasa: retry the fetch; if it works, complete the row. habitaclia: **Already seen** |
| row with [fetch] = `fetch:duplicate`, same price | **Already seen** |
| row with [fetch] = `fetch:duplicate`, different price | Price change: redo the duplicate check (4.2) |

**Re-run on request:** when the user names listing IDs or URLs to redo ("reprocessa
112757423"), skip the email search and the dedupe: process those listings and update their
rows as for a price change, even if the price is unchanged. A named ID is never treated as a
duplicate. A habitaclia re-run needs the user's pasted `/comprar/…/d` link ([listing] holds
it once a row is completed); without it, ask for the link.

"Now" means the price on the fetched page; before fetching, use the email price to decide.

### 4. Process a listing
1. Web-fetch the normalised URL (idealista and fotocasa; habitaclia goes straight to the fallback).
   **If the fetch fails, returns a captcha/block page, or says the site disallows
   automated access: do not guess and do not search for another source.** Don't run the
   cost skill. Record the row with the email's data only ([name], [listing_id], [listing],
   [town], [price], [usable_m2] only if the email states usable m², [alert_date],
   [processed], [fetch] = `fetch:paste_needed`) and move on. Build the name (step 6 format)
   from what the email gives.
   **Likely duplicates from email data:** if another paste-needed row (in the tracker or this
   batch) has the same town, same price, same neighbourhood and built m² within ±5, set
   [fit_detail] = `Likely duplicate of <that id>` (in the user's language), so the user only
   needs to paste one.
2. **Duplicate check.** The same flat is often listed under several IDs, by several agencies
   or on several portals. From the fetched page take town, price and usable m² (built × 0.8
   if not stated, as the cost skill does). It is a duplicate if a tracker row, or a listing
   already processed in this batch, has the **same town, same price and usable m² within
   ±5**. Query the tracker with [town] and [price] filters, then compare m².
   Duplicate → don't run the cost skill, write no report; create (or, on a price change,
   update) the row as in step 6 with [fetch] = `fetch:duplicate`, [fit_detail] =
   `Duplicate of <original id>`, no [fit_score], [cash_to_close] or [monthly_cost], and no
   page content. Move on.
3. Otherwise run **catalonia-house-cost** on the fetched listing, **one listing at a time**:
   its default run, never its batch mode (no summary table, don't ask which to report on);
   full report including Block 6 (fit score), built from its `report-template.html`, in the user's language. If
   that skill's profile is still the example one, its report says so instead of scoring;
   leave [fit_score] empty and set [fit_detail] to "no criteria set up" (in the user's
   language). Mention once in the reply that "configura els meus criteris" turns scoring on.
4. **No-photos check.** If the fetched page has no property photos (no gallery, photo
   count 0, or only a placeholder/map image), flag the listing: append `; no photos` (in
   the user's language) to [fit_detail] (after the range or OUT reason) and mark it in the
   reply (step 7). This is a flag only: still run the cost skill as normal and don't change
   its score. On a later price change or re-run, re-check and drop the flag if photos have
   appeared.

### 5. Upload the report to Notion
Call Notion's create-attachment with `filename: "<id>-<YYYY-MM-DD>.html"` and `content` = the
**complete HTML report** (limit 200 KiB; reports are ~20 KiB). Keep its `file-upload://…`
source for step 6. It expires after an hour, so do this right before writing the row.

Notion renders it as a live report inside the row's page (its JavaScript runs, so the
tables fill in), on the phone too. Never use Google Drive for
reports: its viewer shows HTML as source text.

### 6. Write the tracker row
Use only the mapped column names. Values:

| Key | Value |
|---|---|
| name | `<Type> · <area>, <Town> · <n> hab` — see below |
| listing_id | `<id>` (text) |
| listing | normalised URL |
| town | municipality name (a new select option is fine) |
| price | number |
| previous_price | on a price change only: the row's old price |
| usable_m2 | the usable m² the cost skill used (its `(est.)` fallback counts) |
| fit_score | low end of the score range; `0` if OUT; empty if no criteria set up |
| fit_detail | the range (e.g. `62–81`), or `OUT: <reason>`; plus the no-photos flag (step 4.4) |
| cash_to_close | headline cash to close, ★ default scenario |
| monthly_cost | headline monthly cost of ownership, ★ default scenario |
| fetch | `fetch:ok` |
| alert_date | date of the email; **empty** for a row added in paste mode |
| processed | today |
| status | `status_options.new` (on create only) |

**Name** tells flats apart, so it holds only what no other column has (price and m² have
their own). `<Type>`: the portal's property type as the portal writes it (Piso, Casa, Ático,
Dúplex, Chalet…). `<area>`: neighbourhood, else street, else drop it and its comma. `<n>
hab`: bedrooms; drop the part if unknown. E.g. `Pis · Santa Eugènia, Girona · 3 hab`. If two
rows would still share a name, append ` · <usable m²> m²` to the new one.

On a price change, update only the skill-owned columns on the existing row.

**Page content** (the row's page body):
- New row: create it with this content:
  ```
  <embed src="file-upload://…"></embed>
  [<"Listing on" in the user's language> <idealista|habitaclia|fotocasa>](<listing URL>)
  ```
- Price change or re-run: **insert at the start** of the existing page (don't replace the
  page; people may have written there):
  ```
  ## <YYYY-MM-DD> · <old price>€ → <new price>€
  <embed src="file-upload://…"></embed>
  ```
- Paste-needed or duplicate: no content.

### 7. Reply
One short table sorted by fit score (highest first), then the other groups:

- **New** and **Price change** (show old → new price): town, price, m², fit, cash to close,
  monthly cost, link to the listing itself (the row's [listing] URL), not to the Notion row.
  Prefix the town with `📷✗ ` for listings flagged with no photos (step 4.4), and add one
  line under the table explaining it ("📷✗ = l'anunci encara no té fotos").
- **Paste needed**: one line each: portal, price, m², type/neighbourhood, and the listing
  link to tap (for habitaclia, `https://www.habitaclia.com/i<id>`). Put likely duplicates
  on one line ("mateix pis: <id>, <id>"). Say once, in the user's language: "obre
  l'enllaç, copia l'adreça del navegador i enganxa-la aquí (pots enganxar-ne diverses
  alhora)".
- **Duplicate**: one line each, `<id> = <original id>` with links to both listings.
- **Already seen**: count only.

End with one line: how many emails were read per portal (idealista, habitaclia, fotocasa) and
the date window used. Don't repeat the reports' contents in chat.

**Completing a paste-needed row:** when the user later pastes the links or listing text,
run **paste mode** (below); it matches them to their paste-needed rows and completes them.

## Paste mode: add listings to the tracker

Run when the user pastes one or more listings (links, listing text, or both) and asks to add
them ("afegeix aquests pisos al seguiment", "afegeix-lo", "add these to my tracker"), or
pastes links in reply to a paste-needed list. Gmail is not used. Run the checks in "Before
anything" first.

1. **Split the message into items:** one per listing link, one per block of pasted listing
   text. Up to **10 items** per message; if there are more, do the first 10 and list the rest
   at the end, asking the user to paste them again.
2. **Identify each item.**
   - Link: normalise it as in step 2 of the Procedure (idealista and fotocasa by the table;
     a pasted habitaclia link is user-provided, so keep it as pasted, without query string).
     [listing_id] = the portal ID (`fc<id>` for fotocasa); for habitaclia, the `i<digits>`
     ID if the link or the fetched page shows it, else empty.
   - Text: used as-is, never fetched. [listing_id] = the listing reference if the text shows
     it, else empty; [listing] empty unless the text contains a link.
3. **Dedupe within the message:** same ID, or same normalised link → keep one.
4. **Find an existing row,** in this order:
   - by [listing_id] (step 3 of the Procedure, same table of actions);
   - else by [listing]: compare the item's normalised link with each row's [listing]
     normalised the same way. This finds rows the user added by hand (link only) and
     paste-needed rows. A hand-added row is completed, not duplicated;
   - else among paste-needed rows, by the ID if the user gives one, otherwise by portal +
     price + built m² + neighbourhood. If more than one row could match, ask. On a match set
     [listing] to the pasted URL and [fetch] = `fetch:ok` once processed.
   A row found with the same price and [fetch] = `fetch:ok` is **Already seen**, unless the
   user asked to redo it (re-run on request).
5. **Process** each remaining item with steps 4 to 6 of the Procedure, one listing at a
   time, always the cost skill's full report (never its batch mode). Fetch links (including
   user-pasted habitaclia ones); a failed fetch → paste-needed row with what the link shows,
   and ask for the text. The duplicate check (4.2) covers the tracker and this message.
   Row values as in step 6, except [alert_date] stays empty; a matched hand-added or
   paste-needed row is updated, not recreated, and its [status] and [notes] are kept.
6. **Reply** as in step 7, without the emails/window line: end with how many items were
   added, updated, duplicates and already seen.
