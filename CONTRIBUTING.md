# Contributing

*(Català: les contribucions més útils són tipus d'IBI i taxes de residus municipals amb
font oficial. Pots obrir una issue en català amb el municipi, la xifra, l'enllaç a
l'ordenança i l'any.)*

## Municipal tax data (most useful)

The skill's accuracy depends on the **Municipal data table** in
`skills/catalonia-house-cost/SKILL.md`. To add or fix a town:

1. Find the current-year *Ordenances Fiscals*. See
   [docs/verifying-municipal-data.md](docs/verifying-municipal-data.md) for where to look
   and the traps (wrong-town PDFs are common).
2. Open an issue or pull request with: municipality, comarca, urban IBI rate, domestic
   waste tax, a link to the official source, and the year on the document.
3. **No source, no number.** Leave `—` rather than an estimate. Mark anything approximate
   `(est.)` and say why in the Notes column.

## Changing the skills

- `python3 build.py --check` must pass (it checks names, the 1024-character description
  limit and that no private data ships). CI runs it on every push.
- `node --test tests/*.test.mjs` tests the report maths. Don't edit the `calc` or `render`
  scripts in `report-template.html` without adding a test.
- Keep the cost logic neutral: the skill doesn't judge whether a price is fair, and the fit
  score stays a separate, clearly labelled section.
- Personal values belong in `scoring-profile.md`, never in `SKILL.md`.
