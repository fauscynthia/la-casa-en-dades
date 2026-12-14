*[Llegeix en català](README.md)*

# La casa, en dades

Buying a flat costs far more than the asking price: ITP purchase tax, notary, registry,
gestoria, IBI property tax, waste tax… and with a mortgage you need close to **a third of
the price in cash**. This system, built with [Claude](https://claude.ai), makes those hidden
costs visible for any home in Catalonia, at any price. It then helps you score each flat on
your own criteria, keep it in a Notion table and, if you want, get an email every evening
with the new flats from your alerts. No coding needed.

```mermaid
flowchart LR
  A[Listings or alerts] --> B[True cost]
  B --> C[Fit score]
  C --> D[Notion table]
  D --> E[Evening email]
```

## Five steps, stop at any of them

Each step adds to the one before. Do only the ones you need: the first is useful on its
own.

| Step | What you get | What you need | Time |
|---|---|---|---|
| [1 · True cost](#1--the-true-cost-of-each-flat) | A report with everything each flat costs | Claude, any plan | 5 min |
| [2 · Fit score](#2--your-fit-score) | A 0–100 score on your own criteria | Nothing more | 10 min |
| [3 · The table](#3--every-flat-in-one-table) | Every flat in one Notion table | Notion (free is fine) | 10 min |
| [4 · Alerts](#4--the-portals-alerts) | Claude reads the portals' alert emails | Gmail | 10 min |
| [5 · Evening email](#5--the-evening-email) | The new flats in your inbox every evening | A plan with scheduled tasks | 5 min |

Install from a computer: uploading skills from a phone is still awkward. Once installed,
you can use it from your phone too.

Installed it before? Go to [Updating](#installed-it-before-update).

## 1 · The true cost of each flat

Give it a price and a town (or paste a listing, or several) and you get a report with
**everything buying costs**: cash to close (deposit, ITP, notary, registry, gestoria,
valuation), the monthly cost of owning it, the mortgage on 30 and 20 years, how the payment
moves if rates go up or down, and a checklist before you sign.

👉 **[See an example report](https://fauscynthia.github.io/la-casa-en-dades/example-report.html)**
("289.000 € a Girona", a made-up flat, in Catalan, with an example couple's fit score).

A *skill* does it: a bundle of instructions that teaches Claude one specific job.

**Before installing: check it yourself**

The skill is text only: instructions for Claude and a report template, no program. It
connects to none of your accounts (no Gmail, no Notion, no bank). All it does is look up
municipal rates online and open the listings you give it, and it leaves the report in a
file. Don't take my word for it: download the `.zip` (step 1 below), upload it to a normal
chat and ask:

> "Before I install this skill, read every file and explain in plain words what it does,
> whether it accesses anything beyond what it says, and whether anything looks suspicious."

No review is a guarantee, but you don't have to trust me. Do it with any skill you install.

**Steps**

1. Download `catalonia-house-cost.zip` from the
   [downloads page](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
   **Don't unzip it.**
2. In Claude, open **Settings → Capabilities** and make sure *Create and edit files* is on
   (skills need it).
3. Upload the skill: **Plugins → Skills → Add → Upload plugin → Upload** and pick the
   `.zip`. Upload the whole `.zip`: don't let Claude recreate it from the text, or it will
   miss the report template and the criteria profile.
4. Start a new chat and type e.g. **"How much does a €300,000 flat in Girona cost?"**, or
   paste a listing link. The skill triggers by itself.
5. Open the report and check every number.

## 2 · Your fit score

Once you tell it what you're looking for, the same skill adds a **0–100 fit score** to the
report of each listing, on your criteria: dealbreakers, weighted criteria, and penalties
that only subtract. The score is yours alone: it doesn't judge whether the price is fair
and doesn't touch any cost figure. Until you set up your criteria, it doesn't score; it
reminds you how to set them up.

**Steps**

1. In a new chat, type **"set up my criteria"** and answer the questions.
2. Claude gives you `catalonia-house-cost.skill`, the same as a `.zip`, and
   `scoring-profile.md`.
3. In Claude, open *catalonia-house-cost* under **Plugins → Skills** and choose **Upload new
   version** to upload the `.skill`. If that option isn't there, delete the skill and
   install the `.zip` as in step 1.
4. **Keep the `scoring-profile.md`.** Installing a newer version of the skill resets the
   criteria to the example; with this file you won't have to answer everything again.
5. In a new chat, paste a listing: the report now carries the **fit score**.

To change your criteria, type "set up my criteria" again.

## 3 · Every flat in one table

A second skill, **property-alerts-digest**, keeps every flat you look at in one Notion
table, **"Seguiment de pisos"**: one row per flat, with the cost report and fit score
inside. It skips flats already there and the same flat listed on another portal or by
another agency. The **Estat** and **Notes** columns are yours: Claude doesn't touch them.

**Before installing: check it yourself.** This skill does connect to your accounts: it
writes to your Notion table and, if you get to step 4, reads the portals' alerts in your
Gmail. Do the same review as in step 1: upload the `.zip` to a normal chat and ask Claude
to explain what it does and what it accesses.

**Steps**

1. Download `property-alerts-digest.zip` from the
   [downloads page](https://github.com/fauscynthia/la-casa-en-dades/releases/latest) and
   install it as in step 1 (**the whole `.zip`**).
2. In Claude, connect **Notion** (**Settings → Connectors**).
3. In a new chat, type **"set up my property tracker"**. Claude asks where you want it and
   creates the table.
4. Paste a few listings (links or text, up to 10 at a time) and type **"add these flats to
   my tracker"**.

You can stop here: with Notion alone, the table works. Connect Gmail once you've seen how
it works.

## 4 · The portals' alerts

Connect Gmail and Claude reads your idealista, habitaclia and fotocasa alerts and saves
the flats to the table. You say **"process the alerts"**.

**Gmail, read-only.** The skill only searches and reads the three portals' alert emails: it
doesn't send, delete or label anything and touches no other email. In the Gmail connector's
settings you can choose which tools Claude may use: turn off every tool that sends or
changes email, and Claude can only read.

Step by step (creating the alerts on the portals and connecting Gmail):
**[docs/setup-alerts.en.md](docs/setup-alerts.en.md)**.

## 5 · The evening email

A Claude scheduled task processes the alerts every evening and emails you the new flats and
the price drops. Schedule it once you trust it.

You need a Claude plan with scheduled tasks. If yours doesn't have them, paste the same
text into a chat by hand each evening.

To email you, the task needs Gmail's send tool: leave only that one on (every other tool
that sends or changes email off), set to ask. Save the task in Auto mode so it can send when
it runs. It sends one email, to the address you put in it.

Step by step: **[docs/scheduled-task.en.md](docs/scheduled-task.en.md)**.

## Installed it before? Update

**The cost skill.** The latest version applies the 7% ITP rate to buying a second-hand
officially protected home (VPO/HPO).

1. Download `catalonia-house-cost.skill` from the
   [downloads page](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
2. Upload it with **Upload new version**, as in step 2.
3. The criteria reset to the example. Type "set up my criteria", attach the
   `scoring-profile.md` you kept and type **"use these values"**. Claude gives you the
   skill back with your criteria: upload it again.

If you don't have the `scoring-profile.md`, answer the questions again.

**The table, alerts and evening email** (steps 3 to 5) are new: follow them as written.

## What to ask

Claude replies in the language you write in (Catalan, Spanish or English).

**Costs and score**

- "How much does a €320,000 flat in Girona cost?"
- Paste a listing link or text → the full report.
- Paste **several listings or prices** at once (up to 10) → a summary table first, one flat
  per row, then pick which ones get a full report.
- "And with a 30% deposit?"
- "Buy or rent? Rent would be €1,100 a month."
- "What should I check before signing the arras?"
- "set up my criteria"

**The table**

- "add these flats to my tracker" (with pasted links or text)
- "process the alerts", "process yesterday's alerts", "… this week's"
- "preview my property alerts" (only counts, touches nothing)
- "reprocess 112757423" (redoes one flat)

## Limits

- It works out costs; it doesn't say whether the price is fair or whether you can afford
  the mortgage on your income.
- Municipal rates (IBI, waste tax) are only verified for the towns in the skill's table.
  For the rest, Claude looks them up in the tax ordinances and cites the source. If it
  can't find them, it says so, gives an estimate marked as such, and asks for the seller's
  IBI bill. **It never makes up a rate.**
- If Claude can't open a listing link, paste the text: it works the same.
- The fit score only works on listings (or descriptions), not a bare price and town.
  Walking and driving times, light and works are estimates from the listing, marked
  **(est.)**: check them on the visit.
- **Habitaclia** doesn't allow its listings to be opened from the alert emails, and Claude
  respects that. Those flats stay "Cal enganxar" (paste needed) until you paste the link
  from your browser.
- **Don't rename the table's columns**: the skill finds them by name.
- Repeated flats are spotted by town, price and m² (±5). It can get one wrong: check the
  "Duplicat" rows.

> **Disclaimer.** A planning estimate, not financial, tax or legal advice, and no
> substitute for a gestoria. Municipal data was verified in 2026 and can change. Always
> confirm the figures with a gestoria, the notary or your bank.

## The posts

The system was released post by post alongside the Catalan newsletter series **«La
casa, en dades»**. Each post explains one piece: what it works out, why, and how to do it
on paper too.

| | Post (Catalan) | Steps |
|---|---|---|
| 00 | [Recepta 00](https://cyncuriosia.substack.com/p/filtrar-alertes-pisos-ia) · the problem, and what the system looks like | Nothing to install |
| 01 | [Recepta 01](https://cyncuriosia.substack.com/p/quant-costa-comprar-un-pis-catalunya) · the true cost of each flat | 1 |
| 02 | [Recepta 02](https://cyncuriosia.substack.com/p/com-puntuar-un-pis-ia) · how to score a flat | 2 |
| 03 | [Recepta 03](https://cyncuriosia.substack.com/p/seguiment-pisos-alertes-ia) · every flat in one place | 3–5 |

## Contributing

Know your town's IBI rate or waste tax, with the official source? See
[CONTRIBUTING.md](CONTRIBUTING.md). To build and test the project: `python3 build.py` and
`node --test tests/*.test.mjs`.

## Licence

[MIT](LICENSE): do what you like with it, crediting the source.
