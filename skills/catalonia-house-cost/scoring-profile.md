# Scoring profile (edit numbers here, not in SKILL.md)

# This is the EXAMPLE profile that ships with the skill: the fictional Girona couple
# (Laia and Oriol) used in every sample of "La casa, en dades". Not anyone's real search.
# While it says "example", the skill shows no fit score and invites the user to run setup.
# Say "configura els meus criteris" / "set up my criteria" to replace it with your own.
profile_status: example

## Dealbreakers
# Any rule set to "none" is skipped.
min_usable_m2: 70             # fallback: built × 0.8 (est.)
min_bedrooms: 2
min_bathrooms: 1
price_cap_eur: 340000         # asking price above this → OUT
outdoor: balcony or terrace of any size; not stated → "check", not OUT
exclude: ocupada, nuda propiedad, tenant in place, VPO, protección oficial, HPO

## Check lines (shown under dealbreakers, never scored, never OUT)
living_space: stated salón/menjador m², or "cocina abierta" / "cuina oberta" / similar;
              otherwise "check photos"

## Work cost rates (assumed; per usable m², whole usable area; user can override)
cosmetic: 150–300 €/m²
partial: 400–700 €/m²
full: 900–1,400 €/m²

## Work-level bumps (each moves the estimate up one level; max one level up in total)
# None → Cosmetic → Partial → Full
energy_rating_EFG: bump       # rating not stated / "en trámite" → "check", no bump
asbestos_pending: bump        # also listed as a red flag (common pre-2002, fixable)

## Price + work soft penalty (points subtracted from the final score)
# Uses the UPPER end of the price + work range. "none" = no penalty.
penalty_start_eur: 320000     # ≤ this → 0 points
penalty_full_eur: 360000      # ≥ this → full penalty
penalty_max_points: 10        # linear in between; keep the "borderline: check" flag

## Base weights (sum to 100; rescaled if one can't be assessed; 0 = skip)
walk_to_centre: 40
house_over_flat: 0
private_parking: 15
light: 35
pool_and_communal: 10         # private pool 100 / communal garden + pool 75 /
                              # communal pool 50 / communal garden 25 / none 0

## Walk to centre
walk_curve: ≤8 min → 100 %, 15 → 70 %, 25 → 35 %, ≥40 → 0 %   # linear between points
walk_target:                  # rules in order, first match wins
  Girona: Plaça del Vi (Barri Vell)
  anywhere: the town's own historic centre — full credit, no cap

## Drive penalties (subtract only; never add points). "none" = skip.
drive_airport: none           # e.g. "0 at ≤15 min → −10 at ≥60 min, linear;
                              #  airports: GRO, BCN, REU; skipped in Girona, Barcelona, Reus"
drive_big_city: none          # e.g. "0 at ≤15 min → −10 at ≥60 min, linear;
                              #  cities: Girona, Barcelona, Tarragona, Lleida; skipped in those"

## Change log
- example profile shipped with the skill (the fictional Girona couple)
