*[Llegeix en català](configurar-alertes.md)*

# Setting up your property tracker

With the **property-alerts-digest** skill, every flat you look at goes into one Notion
table, each with its cost report and fit score. There are two ways to fill it:

- **By pasting listings** (links or text): no Gmail needed.
- **From the portals' alerts** (optional): Claude reads your idealista, habitaclia and
  fotocasa alert emails in Gmail. You just say "process the alerts".

## What you need

- A **Claude** account with both skills installed: `catalonia-house-cost.zip` and
  `property-alerts-digest.zip` (see the [README](../README.en.md), steps 1 and 3).
- A **Notion** account (free is fine).
- For the alerts only: the **Gmail** account that receives them.

## Step 1 — Connect Notion to Claude

In Claude, open **Settings → Connectors** and connect **Notion** (it asks for permission on
your account). You don't need Gmail yet: it comes in step 5.

## Step 2 — Create the tracker

Start a new chat and say:

> **set up my property tracker**

Claude asks where you want it (inside a Notion page, or private) and creates the
**"Seguiment de pisos"** database with all its columns. It gives you the link. The table
keeps its Catalan name and column names even if you work in English.

## Step 3 — (Recommended) Set up your criteria

For each flat to get a fit score, say **"set up my criteria"** and follow the steps (it
gives you an updated skill to upload). Without it the table still fills, with no score.

## Step 4 — Add the flats you're already looking at

Paste the links (or the listing text) into the chat, up to 10 at a time, and say:

> **add these flats to my tracker**

For each flat Claude makes the report and creates a row with the interactive report inside.
If a flat is already there, or it's the same flat listed by another agency, it isn't added
twice. If you had added a row by hand with only the link, it fills that row in.

## Step 5 — (Optional) The portals' alerts

Once the tracker works for you with pasted listings, connect **Gmail** in
**Settings → Connectors**, with the account that receives the alerts.

**Gmail, read-only.** The skill only searches and reads the three portals' alert emails: it
doesn't send, delete or label anything and touches no other email. In the Gmail connector's
settings you can choose which tools Claude may use: turn off every tool that sends or
changes email, and Claude can only read. (If you go on to step 6, you'll turn the send tool
back on, and only that one.)

Why read-only: trying the system needs nothing more, and what it can't do it can't do by
mistake.

1. On each portal you use, run a search with your filters (area, price, m²…) and save it
   with **email alerts** going to the Gmail account connected to Claude:
   - **idealista**: search → "Guardar búsqueda" → turn on email alerts.
   - **fotocasa**: search → "Guardar búsqueda" / "Crear alerta".
   - **habitaclia**: search → "Crear alerta".

   The tighter the filters, the less noise.
2. Whenever you like, say:

   > **process the alerts**

   Claude reads the alerts since it last processed them (the first time, the last 7 days),
   skips flats you already have, and creates (or updates) a row for each new or reduced
   flat. It ends with a summary table sorted by score.

You can also say "process yesterday's alerts", "… this week's" or "reprocess 112757423" to
redo one flat. To see how many you have without touching anything: "preview my property
alerts".

## Step 6 — (Optional) Every evening, hands-off

Once you trust it, a Claude scheduled task can process the alerts every evening and email
you the new flats: **[scheduled-task.en.md](scheduled-task.en.md)**.
It's the only step that uses Gmail's send tool: turn on just that one, set to ask. With the
task itself set to Auto, it can send the summary when it runs.

## Good to know

- **Habitaclia: you'll have to paste the link.** Habitaclia doesn't allow automated access
  to its listings from the emails (its `robots.txt` says so) and Claude respects that.
  These flats are marked "Cal enganxar" (paste needed): open the link Claude gives you,
  copy the address from your browser and paste it into the chat (several at once is fine).
- **Repeated flats.** The same flat often appears on several portals or agencies. If town,
  price and m² (±5) match, it's marked "Duplicat" and gets no second report.
- **Don't rename the table's columns.** The skill finds them by name. The **Estat** and
  **Notes** columns are yours: Claude only sets "Nou" when it creates the row and never
  touches them again.
- **Responsible use.** The skill only opens the listings you give it or that reach you by
  alert, one by one, as you would. Respect each portal's terms of use.

## If something goes wrong

| Message | What to do |
|---|---|
| "Tracker not found" | Say "set up my property tracker", or check the database is named exactly "Seguiment de pisos". |
| "Missing columns: …" | Rename them back in Notion. |
| "Needs the Notion connector" | Step 1. |
| "No access to Gmail" | Only needed for the alerts: connect it (step 5) or paste the listings (step 4). |
| "Needs the catalonia-house-cost skill" | Install `catalonia-house-cost.zip`. |
| An idealista flat stays "Cal enganxar" | The portal blocked the read that time; paste the link or the listing text, or try again later. |
