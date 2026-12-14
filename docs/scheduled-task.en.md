*[Llegeix en català](tasca-programada.md)*

# The evening task

This scheduled task does every evening what you would do by hand: it reads your property
alerts, adds the new flats to your Notion tracker and emails you a summary.

**You need:** both skills (`catalonia-house-cost` and `property-alerts-digest`), the tracker
already created ("set up my property tracker") and the **Notion** and **Gmail** connectors
turned on in Claude. This is the only step that uses the Gmail connector's send tool, and
only to send the summary to the address you put in the text. Leave only that tool on, set
to ask, and every other tool that sends or changes email turned off. Because the task runs
in Auto mode (step 3), it can send when it runs. If you want no email at all, remove the email part of the text: the
summary still stays in the task's chat and in Notion.

## How to set it up

1. In Claude, create a new scheduled task that runs daily at the time you want (e.g. 19:00).
2. Paste the text below as it is and replace only `YOUR_EMAIL` with your address (two
   addresses separated by a comma also work, if you're searching as a couple).
3. Save it in **Auto** mode. If you create it before the time you chose, the first email
   arrives that same evening; otherwise the next one.

If your plan doesn't allow scheduled tasks, run it by hand: each evening, paste the same
text into a new chat. One message, a couple of minutes.

## The text to copy

```text
Work and write everything in English. Use the property-alerts-digest skill: process the
property alerts from idealista, habitaclia and fotocasa (don't name a period: the skill
knows where to start, so alerts that arrived late aren't missed). Skip listings already
in the tracker or duplicated across portals, run the catalonia-house-cost skill with fit
score on each new or re-priced listing, and log each one with its report in the
"Seguiment de pisos" Notion tracker.

When done, ALWAYS send one email with the Gmail connector to YOUR_EMAIL.
- As HTML (paragraphs, a list, <a href="..."> links) plus a plain-text version.
- Subject: "Property alerts – <date>: <N> new/updated listings" ("no new listings" when
  there are none).
- For each listing added or updated: title or address, town, portal, price (and the old
  price if it changed) and the fit score. Mark it NEW or PRICE CHANGE.
- Each listing gets two links, never bare URLs in the HTML: "View listing" (the row's
  portal link) and "Notion report" (the listing's page in the tracker). In the plain text,
  put them on labelled lines ("Listing: <url>", "Report: <url>").
- If nothing is new: a short email saying so.
Include nothing beyond the summary. Finish by saying what was added or updated and confirm
the email was sent.
```
