---
name: catalonia-house-cost
description: >
  Full cost breakdown for buying a home anywhere in Catalonia, Spain. Built-in
  verified tax data for Girona, Sabadell and towns in the Gironès and Vallès
  Occidental; web-search fallback for any other Catalan town.
  Use whenever the user gives a property price there, pastes a listing, or asks
  what a flat/house costs: "upfront cash", "closing costs", "running costs",
  "ITP", "IBI", "taxa de residus"/"tasa de basuras", "quant costa", "m'ho puc
  permetre", "me lo puedo permitir", "can I afford". Triggers from just a price
  + town, in Catalan, Spanish or English. Also covers due diligence and
  buy-vs-rent. Outputs: (0) listing checks, (0b) for a pasted listing, a 0-100
  fit score vs the user's own criteria ("configura els meus criteris" sets them
  up), (1) cash to close, (2) recurring cost, (3) down payment (20% default)
  on 30y vs 20y, (4) rate and term sensitivity, optional (5) buy-vs-rent. Does NOT assess
  mortgage affordability or judge if the price is fair. Replies in the user's
  language.
---

> This skill is three files (`SKILL.md`, `report-template.html`, `scoring-profile.md`).
> Install it only by uploading the whole zip. Do not recreate it from this file alone.

# Catalonia house-cost breakdown

Turn a purchase price into two clear answers: **how much cash is needed up front**,
and **what it costs to own per month/year**. Scope is **any municipality in
Catalonia** — the tax and fee logic below (ITP, mortgage math, notary/registry fees)
is set at the Catalonia level and applies everywhere in the region. What varies by
town is the **IBI rate** and the **waste tax**, which come from the Municipal data
table below, or from a live search when a town isn't in it yet.

## Language

Reply in the same language the user wrote in (English, Spanish or Catalan). If it's
ambiguous (e.g. they only paste a price and a town name), default to Catalan. Pasted
listing text doesn't count: portals write in Spanish, so go by the user's own words, and
if there are none, default to Catalan. Address the user in the singular, informal form:
**tu** in Catalan (never «vosaltres»), **tú** in Spanish (never «vosotros» or «usted»), even
when they buy as a couple. Whichever
language you write in, keep the Catalan/Spanish legal and tax terms in their standard
form — **ITP, IBI, taxa de residus, valor catastral, cèdula d'habitabilitat, nota
simple, derrama, arres** — since those are the terms a gestor, notary or town hall will
recognise; don't translate them.

## Municipal data table

Check this table before computing IBI and the waste tax. If a value is `—` or the
"Verified" year is older than the current year, search that municipality's current
Ordenances Fiscals (official site) and use what you find, citing the source. **Never
invent or assume a municipal tax rate or fee.** If you can't find it after searching,
say so explicitly and ask the user for it from the seller's IBI receipt or the fiscal
ordinances.

| Municipality | Comarca | Urban IBI rate | Waste tax (domestic use) | Notes | Verified |
|---|---|---|---|---|---|
| Girona | Gironès | 1.041% | ≈€180/yr (est.) flat · ≈€260/yr (est.) house | Residential rate (OF IBI art. 7); offices, commercial, industrial and leisure above a cadastral-value threshold pay 1.222%. Higher than neighbouring Salt (0.769%). 2026 waste-tax restructure: basic part by cadastral surface (7 bands) + variable part by water use, with smart-card discounts and non-user surcharges (~€63–136); exact amount depends on m² and water use | 2026 — Ordenances fiscals 2026, seu.girona.cat |
| Salt | Gironès | 0.769% | — | Verify waste tax at viladesalt.cat → Tributs → Ordenança Fiscal núm. 1 also confirms the IBI rate | 2026 — viladesalt.cat / seu-e.cat |
| Sarrià de Ter | Gironès | — | — | Verify at sarriadeter.cat or seu-e.cat/ca/web/sarriadeter → ordenances fiscals | Pending — verify |
| Quart | Gironès | — | — | Verify at quart.cat → Ordenances i reglaments, or seu-e.cat/ca/web/quart | Pending — verify |
| Vilablareix | Gironès | — | — | Verify at vilablareix.cat → Ajuntament → ordenances fiscals | Pending — verify |
| Fornells de la Selva | Gironès | — | — | Verify at fornellsdelaselva.cat → ordenances fiscals | Pending — verify |
| Sant Julià de Ramis | Gironès | — | — | Verify via seu-e.cat/ca/web/santjuliaderamis or the girones.cat municipal directory | Pending — verify |
| Sant Gregori | Gironès | — | — | Verify at santgregori.cat → ordenances fiscals | Pending — verify |
| Celrà | Gironès | — | — | Verify via seu-e.cat/ca/web/celra or the girones.cat municipal directory | Pending — verify |
| Juià | Gironès | — | — | Verify via seu-e.cat/ca/web/juia or the girones.cat municipal directory | Pending — verify |
| Sabadell | Vallès Occidental | 0.4990% | ~€87.60/año (promedio) | Waste tax varies by household income/size; a separate AMB treatment tax (~€74/yr) is billed independently by the Àrea Metropolitana de Barcelona | 2026 — BOPB Dic 2025 / Diari de Sabadell |
| Terrassa | Vallès Occidental | 0.750% | Min. ~€138.94/yr (OF 3.37, 2026); full tariff varies by property use | System restructured in 2024 (+€50–100/family); rebates for income/large families | 2025 for IBI (frozen since 2024); OF residus 2026 — verify exact tariff by property type at aoberta.terrassa.cat → OF 3.37 |
| Sant Quirze del Vallès | Vallès Occidental | 0.6478% | — | Verify at santquirzevalles.cat → ordenances fiscals; may be managed by ORGT Diputació de Barcelona | 2025 — FAVSQ; +12% over 0.582% in 2024 |
| Barberà del Vallès | Vallès Occidental | 0.541% | — | Verify at bdv.cat → "2.4 Taxa per la prestació del servei de recollida i transport dels residus" | 2025 — bdv.cat oficial |
| Badia del Vallès | Vallès Occidental | — | — | Last known IBI rate: 0.62% (2010, post cadastral review) — verify current rate at badiadelvalles.cat → ordenances fiscals | Pending — verify |
| Castellar del Vallès | Vallès Occidental | ~0.805% | — | IBI: approximate 2024 figure (press source); verify OF 2026 at seu.castellarvalles.cat → Ordenança 1; waste tax: OF A4 on the same site | 2024 approx. — verify |
| Polinyà | Vallès Occidental | — | — | Verify at polinya.cat → ordenances fiscals; IBI rose 2.9% in 2025 vs. the prior year | Pending — verify |
| Matadepera | Vallès Occidental | 0.48% | €190/yr (Nucli) · €225/yr (Eixample) · €280/yr (urbanitzacions) (est.) | Waste tax is zone-dependent — confirm which of the three tariff areas the property is in. IBI rate is from the Ministerio de Hacienda's official municipal tax-rate comparison (2024 dataset); Matadepera's council resolution for the 2026 ordinances (Oct 2025) stated tax rates were "not substantially modified," so this should still be current but isn't pulled from the ordinance text directly. Waste-tax figures come from a 2024 press comparison (Diari de Terrassa / Vacarisses ordinance article citing Matadepera as a neighbouring reference), not the ordinance itself — treat as directional and confirm on the actual receipt. Many Matadepera houses also sit within a private urbanització with its own separate security/road-maintenance fee, not covered by this table. | 2024 (IBI, Hacienda) / 2024 press est. (waste) — re-verify if a fresher source turns up |
| Bellaterra | Vallès Occidental | 0.651% (Cerdanyola's rate) | — | Not an independent municipality — it's an EMD (entitat municipal descentralitzada) within Cerdanyola del Vallès, so IBI and waste tax follow Cerdanyola's ordinances (cerdanyola.cat → Normativa fiscal). IBI rate is Cerdanyola's 2025 figure; Cerdanyola's 2026 increases are reported as CPI-linked (<3%), so confirm the current-year rate before relying on it. Waste tax not yet found — verify at cerdanyola.cat. A court-ordered process to segregate Bellaterra from Cerdanyola (into Sant Cugat del Vallès) was under way as of late 2025 — flag this as an open administrative situation, not something to model | 2025 (IBI) — Ministerio de Hacienda via viviendade.com; verify against Cerdanyola's own ordenança fiscal for 2026 |

**Search instructions for IBI** (when the rate is `—` or the verified year is stale):
search that municipality's current-year Ordenances Fiscals. Many small Catalan
municipalities publish theirs at
`seu-e.cat/ca/web/<municipi>/govern-obert-i-transparencia/accio-de-govern-i-normativa/normativa-plans-i-programes/ordenances-fiscals`
(replace `<municipi>` with the town's slug) even when the town has no rich site of its
own; larger towns (Girona, Sabadell, Terrassa) publish their own directly. Cite the
source and year found. If you still can't find it, leave the line as "pending — ask the
seller for the IBI receipt" (which also gives the real cadastral value).

**Search instructions for the waste tax**: same approach — look for "taxa de residus /
escombraries" or "tasa de basuras" in the same fiscal-ordinances document. If not
found, leave the line as "pending — no estimated figure included". **Never use an
invented figure for this.**

For a municipality not in this table, apply the same approach: the ITP and fee logic
below are unchanged (Catalonia-wide), but look up that town's IBI rate and waste tax
the same way and add a row once you've found it.

## How to run it

**Default run** (any time a price is given): produce Block 1 (upfront cash), Block 2
(recurring), Block 3 (down payment), Block 4 (rate sensitivity) and Block 5
(due-diligence checklist — near the end, after rate sensitivity; when a listing was
pasted, its **top 3 red flags** open the report, see "Output format").
When a **listing** was pasted (URL or description), also produce Block 6 (personal fit
score), rendered right after the top red flags. A bare price + town gets no fit score.
**Optional run:** also produce the buy-vs-rent break-even when the user gives a rent
figure or asks "buy or rent". Block 5 (the checklist) can also be requested on its own.

1. Read the inputs the user gives. Only the **price** is required (plus the
   **municipality** — if not stated, ask). For everything else, apply the defaults
   below and **state which defaults you used** so the user can correct them.
2. Check the **Municipal data table** before computing IBI and the waste tax. If a
   value is `—`, search per the instructions above.
3. Compute the blocks using the data and formulas below.
4. Output as a **standalone HTML file** (not inline chat text) — see "Output format".
   Build it from the bundled `report-template.html` (see "Output format") and
   deliver it as a file (see "Output format" for where). Briefly
   summarize the headline numbers (cash to close, monthly cost) in the chat
   reply too, but the full breakdown belongs in the HTML file.
5. End with the "Verify these" checklist — the 3–4 numbers that most change the result.

Never present estimated figures as exact. Where a value is assumed or estimated,
label it `(est.)` or `(assumed)`.

### Several listings at once (batch mode)

Only when the **user pastes two or more prices or listings into the chat** in one message.
**Never** when another skill runs this one on a single listing (e.g. the property-alerts-digest skill):
that is always a default run with the full report, whatever else is in the conversation.

1. Cap at **10**. If there are more, take the first 10 and say how many were left out.
2. Reply first with **one summary table in chat**, one row per flat: listing (title or
   price + town), price, usable m², cash to close and monthly cost for the default scenario
   (default down payment and term), fit score (only for pasted listings with a set-up
   profile, else "—"). Under it: the defaults used, once for all rows, and which flats
   share a town, price and size (possible duplicates).
3. Ask which flats should get the full report. **Produce no HTML report until the user
   picks.** Then run the default run for each one picked, one file each.

The batch table is a preview: label estimated values `(est.)` as in the full report, and
compute cash to close and monthly cost with the same formulas, so the picked reports match it.

## Inputs

Required:
- **price** — agreed purchase price (€).
- **municipality** — which town the property is in (drives the IBI/waste-tax row).

Optional (with defaults):
- **property_type** — `resale` (default) or `new_build`.
- **ltv** — loan-to-value, default **80%** (a 20% down payment, the usual case).
  Deposit = price × (1 − ltv). If the user states a deposit (as % or €), derive ltv from
  it. Set ltv = 0 for a cash purchase (then there is no mortgage payment).
- **valor_catastral** — the cadastral value from the seller's latest IBI receipt.
  If unknown, estimate (see IBI section) and flag it loudly.
- **comunidad_monthly** — community fees, € / month. Default **0 for a detached
  house**; for a flat, if unknown, assume **€60/month (est.)** and flag it.
- **mortgage_rate** — annual %, default **2.9% (assumed, fixed)**. Flag that the
  user should replace with their actual offer.
- **mortgage_term_years** — default **30**. Block 3 always also shows a **20-year**
  comparison (30-year if the user picked 20); Block 4 also shows 25 years.
- **reduced_itp** — default **no**. See ITP section for when 5% might apply.

Buy-vs-rent mode only (all optional, all flagged as assumptions):
- **monthly_rent** — rent for a comparable place the user would otherwise pay (€/mo).
  Required to run this mode; if absent, ask for it or skip the mode.
- **appreciation_pct** — expected annual property price growth, default **2% (assumed)**.
- **deposit_return_pct** — return the deposit could earn if invested instead, default
  **3% (assumed)**.
- **rent_inflation_pct** — annual rent rise, default **2.5% (assumed)**.

## Block 1 — Upfront cash (one-off, due at/before signing)

### 1a. Deposit
`deposit = price × (1 − ltv)`. With the default 80% LTV this is 20% of price.
Note: banks lend `ltv` × the **lower** of price or their appraisal (tasació). If the
tasació comes in under the price, the buyer funds the gap in cash:
`extra cash = ltv × (price − tasació)`. Don't model it in the tables; Block 5 (the
tasació item) gives the figure for a tasació 5% under the price.

### 1b. Purchase tax — the largest cost
**Resale** → ITP (Catalonia-wide, progressive, marginal brackets, since Decret-llei
5/2025 — applies identically in every Catalan municipality):

| Band of value | Rate |
|---|---|
| €0 – €600,000 | 10% |
| €600,000 – €900,000 | 11% |
| €900,000 – €1,500,000 | 12% |
| above €1,500,000 | 13% |

Marginal like income tax: only the portion in each band is taxed at that band's rate.
Under €600k it is a flat effective 10%. Base = the **higher** of price or the
*valor de referència* de Catastro (usually the price; flag if the reference value
could be higher).

*Worked example:* €700,000 resale → 600,000×10% + 100,000×11% = **€71,000** (effective 10.14%).

**New build** → not ITP. Instead **10% IVA + 1.5% AJD = 11.5%** of price.

**Protected housing (VPO/HPO), resale** → ITP **7% flat** on the whole base, no bands
(Codi tributari de Catalunya, llibre sisè, art. 641-1.b; ATC ITP guide, tariff *THP*,
current for sales from 27 Jun 2025). No habitual-residence or age condition. Apply it when
the listing says so (*VPO*, *HPO*, *protección oficial*, *protecció oficial*, *vivienda
protegida*, *habitatge protegit*, *régimen de protección*) or the user does; if the wording
is ambiguous (e.g. "antigua VPO", "descalificada"), use the general rate and flag it.
In the report, show the general-rate figure too ("at the general rate ITP would be €X,
+€Y") and tell the user to confirm the qualificació is still in force with a gestor.
*Worked example:* €260,000 VPO resale → **€18,200** (general rate: €26,000).
A **new-build** VPO stays at 10% IVA + 1.5% AJD here; say a reduced IVA may apply and to
check with the developer.

**Reduced ITP (5%)** — for a habitual residence when the buyer is **35 or younger** at
signing AND their IRPF taxable base is **≤ €36,000** (age cap raised from 32 by
Decret-llei 5/2025); other reduced rates exist (e.g. victims of gender violence). This
is narrow; default to NO. If the user says they qualify, apply 5% to the whole base and tell them to
confirm eligibility with a gestor.

### 1c. Transaction fees (buyer's side, resale)
Use these ranges; show a midpoint and note the range. All amounts **include 21% IVA**
(say so in the report). Notary and registry depend on the purchase price:

| Purchase price | Notary (compraventa deed) | Land registry |
|---|---|---|
| ≤ €150,000 | €500 – €1,150 | €350 – €600 |
| €150,001 – €300,000 | €550 – €1,250 | €400 – €650 |
| €300,001 – €600,000 | €650 – €1,450 | €450 – €700 |
| > €600,000 | €800 – €1,600 | €500 – €800 |

| Item | Typical range (any price) |
|---|---|
| Gestoría (paperwork) | €300 – €600 |
| Appraisal / tasación | €300 – €600 |

Both fees follow official scales (notary: RD 1426/1989; registry: RD 1427/1989), whose
value-based part grows slowly: from €150k to €1M it adds only ~€330 to the notary fee.
Most of the bill is page and copy charges that don't depend on price. **Never estimate
them as a flat % of the price** (the "0.2–0.5%" rule of thumb only holds near average
prices; at €1M it would give €2,000–5,000). Bands verified against the BOE texts, Nov 2026; a
reform of the registry scale was in draft (Ministerio de Justicia, Sep 2026): recheck
before relying on the registry band.

On the **mortgage deed**, the **bank** pays the AJD (since RDL 17/2018) and the notary,
registry and gestoría (since the 2019 mortgage law, LCCI). The buyer pays the items above (purchase deed +
the appraisal). Mortgage opening fee (comisión de apertura) is often **0** — default 0,
flag if the user's offer has one.

### 1d. Buffer
Add a contingency of **2–3% of price** (or ~€2,000 min) for surveys, small overruns,
first insurance premium, moving. Label clearly as a recommended buffer, not a fee.

### Upfront cash rule of thumb
Mortgaged resale ≈ **20% deposit + ~10% tax + ~2% fees ≈ a third of the price in cash.**
New build is ~1.5 points higher (11.5% tax). Use this as a sanity check on the total.

## Block 2 — Recurring cost of ownership

Each item is billed on a different schedule. The "per month" column is a budgeting
equivalent (annual items ÷ 12), NOT how the cash actually leaves the account. Always
fill the **Billed** column so this is explicit, and in the headline separate the
**true monthly cash** (mortgage + community fees) from the annual bills and the
notional maintenance reserve, which only show up as monthly equivalents.

### 2a. Mortgage payment (skip if cash purchase)
`loan = price × ltv`. Monthly payment with standard amortisation:

```
r = mortgage_rate / 100 / 12
n = mortgage_term_years × 12
M = loan × r / (1 − (1 + r)^(−n))
```

State the rate and term used and that they're assumptions.

### 2b. IBI — annual municipal property tax
**Before computing IBI, check the Municipal data table.** If the target municipality's
rate is `—`, search per the instructions above.

- If the **rate is available** (table or search) and **valor_catastral is known**:
  `IBI = valor_catastral × rate`. Cite the source and year of the rate.
- If **valor_catastral is unknown**: do NOT apply the rate to the purchase price —
  Catalan cadastral values sit well below market price, so this massively overstates
  it. For Girona specifically, a rough placeholder of **≈0.3% of price (est., wide
  error bar)** is usable (Girona's cadastre-to-market gap is well characterised); for
  any other municipality, don't reuse that placeholder — leave the line pending and
  flag prominently that the real figure comes from the seller's IBI receipt.
- If the **rate is also unavailable**: leave both IBI lines as pending and tell the
  user to get the seller's IBI receipt, which gives the exact amount and the real
  cadastral value.

### 2c. Waste tax — taxa de residus / escombraries / tasa de basuras
**Before including this line, check the Municipal data table.** If the amount is `—`,
search per the instructions above; if still not found, leave it as "pending — no
estimated figure included". **Never use an invented figure for this.**

For **Girona** specifically: the city restructured this for 2026 — a basic part by
cadastral surface (7 size bands) plus a variable part by water consumption, with
discounts for households using the smart-card/cubell system and surcharges
(~€63–136) for those that don't. Exact 2026 amounts depend on m² and water use. Use
**€180/year (est.) for a flat**, **€260/year (est.) for a house**, and flag it as
size/usage-dependent. For **Sabadell**, remember the AMB treatment tax (~€74/yr) is
billed separately from the municipal waste tax — show both lines. These placeholders
are specific to those two towns and shouldn't be reused elsewhere.

### 2d. Community fees
`comunidad_monthly × 12`. €0 for a detached house. For flats this varies widely with
amenities (lift, pool, concierge); flag that the user should get the exact figure and
the reserve-fund/derrama status from the seller.

### 2e. Insurance
- **Home insurance** — lender-required with a mortgage: **€250/year (est.)**.
- **Life insurance** — optional, often tied to a rate discount: **€300/year (est.)**,
  included only if the user wants it modelled; otherwise list as optional.

### 2f. Maintenance reserve
Rule of thumb **1% of price per year** set aside for upkeep. Label as a recommended
reserve, not a bill. For a flat, note part of this is already covered by the comunidad.

Utilities (water, electricity, gas, internet) are lifestyle costs, not property-specific
— mention them as a separate line the user adds from their own usage, don't invent a number.

## Block 3 — Down payment

The report shows **one scenario: the buyer's own down payment** — 20% by default
(Spanish banks rarely lend above 80% of value on a resale), the figure the user gives,
or 100% for a cash purchase. It sets the deposit in Block 1, the mortgage in Block 2 and
the loan in Block 4; `report-template.html` computes all of them from `selectedDown`.

- `deposit = price × d` · `loan = price × (1 − d)`, with `d` = down-payment share.
- At 100% there is no mortgage and **no appraisal fee** (only the lender needs it).

**Term comparison** — one small table at the buyer's down payment, two rows: the chosen
term (default 30y) and the comparison term (20y, or 30y if the user picked 20), each with
mortgage /mo, all-in /mo, total interest, and for the comparison row the **difference**
in monthly payment and total interest (shorter term: more per month, much less interest).
`total interest = M × n − loan`. Hidden at 100% down.

If the user asks how much to put down, don't recommend a percentage: every extra 10%
down saves interest at roughly the mortgage rate but locks that cash into the property,
and the alternative use of the money (savings, renovation budget, emergency fund) is the
real trade-off. Offer to rerun the report with the down payment they want to compare.

## Block 4 — Rate sensitivity

The mortgage rate and term are decisions, not fixed facts, and they move the monthly
payment and lifetime interest a lot. Show a small grid so the trade-off is visible
instead of buried in one assumed number.

The report template computes this grid from the JSON, so don't hand-compute it. It shows the monthly payment
`M` (formula in 2a) and **total interest = (M × n) − loan** for these combinations:

- Terms: **20, 25, 30 years**.
- Rates: the assumed/given rate, and that rate **±0.5 points** (e.g. 2.4 / 2.9 / 3.4).

It renders as a compact table of monthly payments (the chosen term, 30y by default, marked as the default), plus
a one-line note on lifetime interest at the chosen rate for each term (shorter term =
higher monthly, much lower total interest). The grid uses the loan at the buyer's down
payment; at 100% down it is replaced by a one-line "no mortgage" note.

## Block 5 — Due-diligence checklist ("Listing details to check")

Always include this, rendered **after rate sensitivity and before "Verify these"**.
It's a checklist, not a calculation — no numbers to assume.

**If the user pasted a listing (or described the property), list the red flags**: a
short list built from what the listing actually says or omits — e.g. no lift (esp. upper
floors), old building (→ ITE), community fee not stated, mentions of *ocupada* /
*inquilino* / *nuda propiedad*, anything in the profile's `exclude` list, no cèdula or energy
rating mentioned, energy rating E/F/G, asbestos (*amianto*/*uralita*) certificate
pending or asbestos mentioned, m² that look inconsistent. Cite the listing wording. If nothing stands
out, say "none spotted in the listing text" — never invent flags. Rank them by how
likely they are to rule the property out. The **top 3 open the report** ("Top red flags
in this listing", before any numbers), since they can sway the decision faster than the
costs can; any further flags go in this section as "More red flags in this listing",
above the generic checklist below. If only a price + town were given, show just the
generic checklist.

**Protected housing (VPO/HPO)**: when the 7% rate applies, these flags rank above
all others, because they can block the purchase: the buyer must be registered in the
Registre de Sol·licitants d'Habitatge amb Protecció Oficial and meet its conditions
(income cap, no other home, habitual residence); the **maximum legal sale price** (the
asking price must be within it, the bank's tasació is capped at it, and any payment above
it is illegal); how long the qualificació has left; the administration's *tempteig i
retracte* (right of first refusal); and an arres clause that returns the deposit if the
buyer isn't approved.

These are the things that quietly sink Catalan resale purchases; present as a checklist
the user can take to the seller, agent, gestor or notary:

- **Nota simple** (from the Registre de la Propietat) — confirms the seller is the
  owner and shows charges: existing mortgage, *embargos* (liens), easements, *afecciones*.
  Anything outstanding must be cleared at or before signing.
- **Community status** — certificate of being up to date on fees, the last 1–2 years
  of *actes* (minutes), and any approved or pending **derrama** (special levy). A big
  roof/lift/façade derrama can land on the new owner.
- **IBI receipt** — proves IBI is paid and gives you the real **valor catastral** for
  the IBI line. Unpaid IBI follows the property, not just the seller.
- **Cèdula d'habitabilitat** (valid) and **energy certificate** — both needed to sign
  and to set up utilities; absence delays or blocks completion.
- **Surface check** — built m² on the listing vs the cadastre vs reality; discrepancies
  affect price, IBI and the waste tax band.
- **Older buildings** (e.g. Girona's Barri Vell, Sabadell's Centre Històric/Eixample —
  the latter checked against the Pla Especial de Protecció del Patrimoni de Sabadell —
  or any historic town centre in the Vallès or Tarragonès) — ask for the **ITE**
  (technical building inspection) and any structural/damp history; protected-building
  status can restrict and raise the cost of renovations.
- **Arres contract** — understand the deposit type before paying: *arres penitencials*
  let either side withdraw (buyer forfeits the deposit, seller repays double); confirm
  which type and the completion deadline.
- **Tasació (bank appraisal)** — the bank lends against the lower of the price and its
  tasació, and a tasació under the agreed price is common. Always give the user's figure:
  "if the tasació comes in 5% under the price, you need €[ltv × price × 0.05] more in
  cash". Before signing arres, get the tasació (or at least the bank's approval), or add a
  clause that returns the deposit if the mortgage is refused or the tasació comes in short.
  The buyer may also bring their own tasació from a Bank of Spain–approved company, still
  valid (6 months); the bank must accept it. Skip this item when paying 100% in cash.
- **Tenancy/occupancy** — confirm the property is delivered vacant (no tenant, no
  registered occupants) unless explicitly agreed otherwise.

## Block 6 — Personal fit score (only when a listing was given)

A **personal** 0–100 score against the user's own criteria. It is not a market judgement
and the skill still does not say whether the price is fair. Keep it in its own clearly
labelled section; **never mix it into the cost tables or change any cost logic.**
Every threshold, weight, place name and rate lives in `scoring-profile.md` (in this
skill's folder): read it and use its values. **Nothing personal is hard-coded here.**

**Example profile check (do this first).** If the profile says `profile_status: example`,
the user hasn't set up their criteria yet: **don't score.** In the fit-score slot put one
short line instead, in the user's language, e.g. (ca) *"Vols una puntuació personal
d'encaix? Digues «configura els meus criteris»."* Then continue with the rest of the
report as normal.

Honesty rules: anything estimated (walking/driving times, usable m² fallback, light,
cost of work) is labelled `(est.)`. Where an estimate is a range, show the score as a
range. Never present an invented figure as fact.

### Step 1 — Dealbreakers (pass/fail)

Check each rule in the profile's "Dealbreakers" (skip any rule the profile leaves empty
or sets to `none`): usable m² (if not stated, built × 0.8, marked `(est.)`; built m²
alone is not enough), bedrooms, bathrooms, asking-price cap, outdoor space, exclusions.
**Price + estimated work is not a dealbreaker**: it feeds the soft penalty in Step 2b.

- Outdoor space: apply the profile's `outdoor` rule exactly as written. When it allows a
  smaller terrace to pass with communal areas, a floor plan showing a terrace under ~3 m
  deep gets a flag (a table for 8 needs ~2.8–3 m). Sizes or communal areas not stated →
  **"check"**, not Out.
- Exclusions: Out if the listing mentions anything in the profile's `exclude` list
  (match synonyms in Catalan, Spanish and English, e.g. *ocupada* / *okupat*, *inquilino*
  / *llogater* / tenant in place, *VPO* / *HPO* / *habitatge de protecció oficial*).
- Any failed dealbreaker → **"Out"** with the reason(s). Still produce the full cost
  report (the user may override), but show an "OUT: [reason]" banner at the top of the
  fit-score section and **no score**.

**Check lines** (shown with the dealbreakers, never scored, never Out): whatever the
profile lists under "Check lines".

**Estimating work.** Do not trust the listing's condition label ("buen estado" can still
need major work). Estimate from year built, photos (if viewable) and the description.
Pick one level: None (new/recently reformed) · Cosmetic (paint, floors, fixtures) ·
Partial (kitchen and/or bathrooms, windows, some systems) · Full (integral reform).
Then apply the profile's **work-level bumps** (at most one level up in total; Full stays
Full). Energy rating not stated or *en trámite* → note "check", no bump. Convert the
final level to a € range with the profile's rates × usable m² (whole usable area).
Always state the level, any bump and why, so the user can correct it.

### Step 2 — Weighted criteria (0–100)

Each criterion in the profile's "Base weights" scores 0–100%, times its weight (weights
sum to 100). A criterion with weight 0 is skipped. If a criterion genuinely can't be
assessed, drop it and rescale the rest to 100 — never count it as full marks or zero.

| Criterion | Scoring |
|---|---|
| Walk to the centre | Profile's `walk_curve` (linear between its points). The walk destination and any cap come from the profile's `walk_target` rules, applied in order (first match wins). |
| House rather than flat | House (detached, semi, terraced) 100%; flat 0%. |
| Private parking | Included private space/garage 100%; at extra cost 50%; none 0%. |
| Light | Light rules below. |
| Pool & communal areas | Scale in the profile (default: private pool 100%; communal garden + pool 75%; communal pool only 50%; communal garden only 25%; none 0%). |

### Step 2b — Penalties (subtract from the weighted score; floor at 0)

Penalties only ever **remove** points; nothing here can add to the score. Apply each
penalty the profile defines; skip any it leaves empty or sets to `none`.

| Penalty | Rule |
|---|---|
| Drive to an airport | Profile's `drive_airport`: driving minutes to the nearest listed airport, scaled linearly between its two points; skipped in the towns it names. |
| Drive to a big city | Profile's `drive_big_city`: same, to the nearest listed city. |
| Price + work over budget | Profile's soft penalty on the **upper** end of (price + work range): 0 at `penalty_start_eur`, full `penalty_max_points` at `penalty_full_eur`, linear between. Add a **"borderline: check"** note whenever the range crosses the start value. |

Show penalties as their own rows below the criteria in the fit table (Weight column
"−"), so the user sees what was subtracted and why.

**Light rules** (from listing clues; always `(est.)`). Sum, capped at 100%:
- Orientation: S/SW/SE → 40; E/W → 20; N only → 0; not stated → 20.
- Light words in the description (*luminoso/a*, *lluminós/osa*, *soleado/a*,
  *assolellat/da*, *mucha luz*, *molta llum*, "bright", "sunny") → 30; none → 0.
- Openness: detached house, exterior flat, floor 3+ or attic, or elevated position with
  views → 30; interior, ground-floor or basement flat → 0; unknown → 15.

**Travel times.** Prefer real routing if the environment can reach a routing source.
Otherwise estimate from geography and give a **range** (e.g. "~20–30 min (est.)") and the
score as the matching range. OpenStreetMap Nominatim blocks automated fetching from
claude.ai's web fetch — don't rely on it there.

### Step 3 — Output

See the fit-score section in "Output format". Translate headings per "Language". Name the
walk destination from the profile in the criterion label (e.g. "Walk to [target]").

## Setting up your criteria (setup mode)

Run this when the user asks to set up, change or reset their fit-score criteria
("configura els meus criteris", "set up my criteria", "configura mis criterios"). Ask in
the user's language; **default to Catalan** if unclear. Ask in **two or three short
rounds** (a few questions per message, with the current/example value as a suggested
answer the user can just accept), not one question at a time.

If the user attaches a saved `scoring-profile.md` (e.g. after installing a newer version
of the skill), read it first and use **its** values, not the example's, as the suggested
answers. If they say to keep those values ("fes servir aquests valors"), skip the rounds:
show the criteria and weights from the file in one message for confirmation, then deliver
as below. Rounds:

1. Budget: asking-price cap, and the price + work level where a penalty should start and
   be full (or "none").
2. Minimum usable m², bedrooms, bathrooms.
3. Outdoor space needed (none / balcony / terrace ≥ X m² / garden; do communal garden or
   pool make up for a small terrace?).
4. What matters most, ranked: walking to a centre, house over flat, private parking,
   light, pool/communal areas. Turn the ranking into weights summing to 100 and **show
   them for confirmation**.
5. Which centre they want to walk to (their own town's, or a specific place), and whether
   distance to an airport or a big city matters (which ones).
6. Exclusions (default: occupied, bare ownership, tenant in place). Do not add VPO/HPO
   by default: many buyers are looking for exactly that. Add it only if the user asks.

Then write a complete new `scoring-profile.md` in **exactly the structure of the current
file** (same headings and keys, comments in the user's language), with
`profile_status: personal` and today's date in the change log. Deliver it:

- If this skill's folder is readable (e.g. under `/mnt/skills/`), copy the whole folder
  to a temp directory, keeping its name (the `name` in the frontmatter) and every file.
  Replace only `scoring-profile.md`, and zip it so the archive contains that folder (not
  loose files). Before presenting it, list the archive and check that `SKILL.md`,
  `report-template.html` and `scoring-profile.md` are all inside.
  Present the archive twice, same content: `<folder name>.skill` and `<folder name>.zip`.
  Say: in the Skills section of Claude's settings, open this skill, choose **Upload new version** («Subir nueva versión» in Spanish; give the
  label in the user's language) and upload the `.skill`; if that option isn't there, remove the old skill and upload the
  `.zip`. Then start a new chat. Never suggest replacing with `SKILL.md` alone.
- Otherwise present the `scoring-profile.md` file and explain: replace the file of the
  same name inside the skill's folder, re-zip the folder, and upload it again.
- Either way, also present `scoring-profile.md` on its own and say to keep it: installing a
  newer version of the skill resets the criteria to the example.

Never change anything else in the skill during setup.

## Buy-vs-rent break-even (optional mode)

Run only when `monthly_rent` is provided or the user asks "buy or rent". This is softer
than the cost blocks — it rests on assumptions — so present it **separately and clearly
labelled**, never blended into the hard cost numbers.

Approach (keep it transparent, show the assumptions):
- **Cost of buying then selling after N years** = upfront transaction costs (everything
  in Block 1 except the deposit itself — i.e. tax + fees + buffer, the sunk ~12%) +
  total recurring costs over N years (excluding the principal portion of the mortgage,
  which is savings not cost) + foregone investment return on the deposit
  (`deposit × deposit_return_pct` compounded) − property appreciation over N years
  (`price grows at appreciation_pct`).
- **Cost of renting for N years** = rent compounded at `rent_inflation_pct`.
- Find the **N where buying becomes cheaper than renting** (the break-even horizon).

State it as: "At these assumptions, buying beats renting if you stay longer than ~N
years." Then name the assumptions and note the result is sensitive to them, especially
appreciation. Do NOT present a single year as precise — give the horizon and the main
lever. If appreciation assumptions feel heroic, say so.

## Output format

ALWAYS generate the result as a **standalone HTML file** — never as a plain markdown
table in chat. Where to save it: in claude.ai (when `/mnt/user-data/outputs/` and
`present_files` exist), save it there and share it via `present_files`; anywhere else
(e.g. Claude Code), write it to the current working directory as
`<town>-<price>.html` and give the path. Deliver the report as the standalone HTML file, sent to the user. Do not
publish it as an artifact unless the user asks for a shareable link.

**Build it from `report-template.html`** (in this skill's folder): copy it, then change
only (1) the JSON in `<script id="report-data">` and (2) the prose in the regions marked
`SLOT`. **Never edit the `calc` and `render` scripts.** The template computes the
headline cards, "Cash needed up front", "Recurring cost" and rate sensitivity from the
JSON, so don't hand-compute the tables — but do work out the headline (use the sanity
anchor below) because you quote it in your chat reply.

Filling the JSON:
- `price`, `tax` (ITP or IVA+AJD, from Block 1), `fees[]` (mark the appraisal
  `lenderOnly: true` so it drops out at 100% down), `buffer`, `rate`, `term` (default
  30), `compareTerm` (20; 30 if `term` is 20), `selectedDown` (default 20 = 100 − ltv; the page refuses anything outside 0–100).
- `recurring[]`: one entry per Block 2 line *except the mortgage* (the template adds
  it). `annual` in €/yr, `null` if pending; `est: true` for estimates; `cash: true` for
  community fees (counts toward "true monthly cash"); `reserve: true` for the
  maintenance reserve.
- `labels`: every heading and column name **translated into the user's language**
  (keep the Catalan/Spanish tax terms untranslated, per "Language" above). Keep the
  `{down}`, `{term}`, `{compareTerm}`, `{pct}`, `{cash}`, `{loan}`, `{years}`, `{rate}`,
  `{list}` placeholders. Set `locale` to
  match (`es-ES`, `ca-ES`, `en-GB`).
- Cash purchase (ltv = 0): `selectedDown: 100`.

Sanity anchor: €300,000, 2.9%, 20% down → M ≈ €999/mo over 30y, ≈ €1,319 over 20y.

Prose slots, in this order (the top red flags come first because they can sway the
decision faster than the numbers; keep that box short): title + assumptions line, top
red flags (max 3, only if a listing was pasted), fit score, [generated headline, tables
and rate sensitivity], due-diligence checklist (remaining red flags, then the generic
checklist), verify these, caveats, optional buy-vs-rent. Translate all of
it. Outline of what the report contains:

```
# [Municipality] purchase — €[price] [resale/new build]

**Assumptions used:** LTV [x]% · valor catastral [known €X / pending] ·
comunidad €[x]/mo · mortgage [rate]% over [term]y (default 30y) · [reduced ITP? / ITP 7% (protected housing)? ]
· IBI rate [X.XXX% — source: ...]

## Top red flags in this listing  *(only if a listing was pasted/described; max 3)*
- [flag, citing the listing wording] — [what to ask / why it matters]
*(or: none spotted in the listing text)*

## Fit score (personal: based on your criteria, not a market judgement)
*(only if a listing was pasted; skip for a bare price + town)*
*(HTML: keep the template's `table.fit` with its 5 columns in this order — on phones each
row is restyled as a card, labelled from the header text.)*
[If Out:]  OUT: [reason(s)], e.g. "67 m² usable, under the [profile minimum] m² minimum"
[Else:]    Score: [N] / 100   (or [low–high] when travel times are ranges)

| Criterion | Weight* | Value found | Score | Points |
|---|---|---|---|---|
| Walk to [walk target] | 37.5 | ~20–30 min (est.) | 30–50% | 11.3–18.8 |
| ... | | | | |
| Drive to big city (penalty) | − | ~10 min (est.) | — | 0 |
| Price + work (penalty) | − | upper end €850k | — | −7.5 |
*Base weights (rescaled only if a criterion couldn't be assessed). Penalty rows subtract.

Dealbreakers (one per line):
- [✓ / ✗ / check] [rule]: [value found]
- check · living space: [stated salón m² / cocina abierta / "check photos"]
Work estimate: [level] [+1 bump: E/F/G rating / asbestos pending] → €[range] (est.);
price + work = €[range] vs €[penalty_start_eur] ([borderline: check] if the range crosses it)

## Headline  (two cards: [100−ltv]% down, [term]y)
- **Cash to close: €[…]** (≈[…]% of price)
- **Monthly cost of ownership: €[…]** — of which **≈€[…] is true monthly cash**
  (mortgage + comunidad); the rest is annual bills and the notional reserve, shown
  as a monthly equivalent.

## Mortgage over [term] vs [compareTerm] years ([100−ltv]% down)  *(not at 100% down)*
| Term | Mortgage /mo | All-in /mo | Total interest | Δ /mo vs [term]y | Δ interest vs [term]y |
|---|---|---|---|---|---|
| [term]y (default) | €[…] | €[…] | €[…] | — | — |
| [compareTerm]y | €[…] | €[…] | €[…] | +€[…] | −€[…] |

## 1. Cash needed up front  (at [100−ltv]% down)
| Item | Amount |
|---|---|
| Deposit ([100−ltv]% of price) | €[…] |
| [ITP / IVA+AJD] | €[…] |
| Notary | €[…] (est., IVA incl.) |
| Land registry | €[…] (est., IVA incl.) |
| Gestoría | €[…] (est.) |
| Appraisal | €[…] (est.) |
| Recommended buffer | €[…] |
| **Total cash to close** | **€[…]** |

## 2. Recurring cost of ownership  (at [100−ltv]% down)
| Item | Billed | Per year | Per month (equiv.) |
|---|---|---|---|
| Mortgage (P&I) | Monthly | €[…] | €[…] |
| IBI | Annual (split 1–3×) | €[…] or pending | €[…] or — |
| Waste tax | Annual (split 3× if domiciled) | €[…] (est.) or pending | €[…] or — |
| Community fees | Monthly/quarterly | €[…] | €[…] |
| Home insurance | Annual | €[…] (est.) | €[…] |
| Maintenance reserve (1%) | Reserve (not billed) | €[…] | €[…] |
| **Total** | | **€[…]** | **€[…]** |
*(Life insurance optional: ~€[…]/yr. Utilities extra, based on your usage.)*

## Rate sensitivity (monthly payment, at [100−ltv]% down)
| Rate \ Term | 20y | 25y | 30y (default) |
|---|---|---|---|
| [rate−0.5]% | €[…] | €[…] | €[…] |
| [rate]% | €[…] | €[…] | €[…] |
| [rate+0.5]% | €[…] | €[…] | €[…] |
*Lifetime interest at [rate]%: 20y ≈ €[…] · 25y ≈ €[…] · 30y ≈ €[…]. Shorter term =
higher monthly, much less interest overall.*

## Before you buy — due-diligence checklist
**More red flags in this listing** *(only flags beyond the top 3)*
- [flag, citing the listing wording] — [what to ask / why it matters]

- [ ] Nota simple — owner confirmed, no mortgage/embargos/easements outstanding
- [ ] Community: up-to-date certificate + recent actes + any pending derrama
- [ ] IBI receipt (also gives the real valor catastral)
- [ ] Valid cèdula d'habitabilitat + energy certificate
- [ ] Built m²: listing vs cadastre vs reality
- [ ] Older building: ITE / structural history; protected-status limits
- [ ] Arres contract type + completion deadline understood
- [ ] Delivered vacant (no tenant / registered occupants)

## Verify these (they move the number most)
- Valor catastral — from the seller's IBI receipt (drives IBI; [used/pending]).
- IBI rate — [used from table/search, with source, or pending].
- Waste tax — [used from table/search, with source, or pending].
- Community fees + any pending derrama — from the seller.
- Your actual mortgage rate/term — replaces the assumed [rate]%/[term]y.
- Reduced-ITP eligibility — confirm with a gestor if you think you qualify.
- Protected housing (if the 7% rate was used) — that the qualificació is still in force.
```

When buy-vs-rent mode runs, append it as a clearly separate section AFTER the above,
titled "Buy vs rent (assumption-based — softer than the figures above)", stating the
break-even horizon, the assumptions used, and that appreciation is the biggest lever.

## Caveats to include once, briefly
This is a planning estimate, not formal advice; a gestor or the bank confirms final
figures. ITP rates per Decret-llei 5/2025 (Catalonia-wide, current as of 2026); protected
housing 7% per art. 641-1.b of the Codi tributari. IBI and
waste-tax figures come from the Municipal data table in this skill or, if pending, from
a search of that municipality's current fiscal ordinances — the source and year are
stated in the relevant section. If anything looks materially off, say so rather than
forcing the total.
