# Tracker config (read by property-alerts-digest)

# Which Notion database to use. With no data_source, the skill searches Notion for a
# database with exactly this title. Say "crea el meu seguiment de pisos" to create it.
tracker_name: Seguiment de pisos
data_source: none             # optional: the database's Notion data-source ID (skips the search)

# Column map: internal key → column name in Notion.
# The skill reads and writes columns ONLY through this map. If you rename a column in
# Notion, change it here too (and re-upload the skill), or the skill can't find it.
# Never change the keys on the left: existing users' Notion tables depend on them.
columns:
  name: Nom                         # title
  listing_id: ID anunci             # text
  listing: Anunci                   # url
  town: Municipi                    # select
  price: Preu                       # number (€)
  previous_price: Preu anterior     # number (€)
  usable_m2: m² útils               # number
  fit_score: Puntuació              # number
  fit_detail: Detall puntuació      # text
  cash_to_close: Efectiu per tancar # number (€)
  monthly_cost: Cost mensual        # number (€)
  fetch: Lectura                    # select (options below)
  alert_date: Data alerta           # date
  processed: Processat              # date
  status: Estat                     # select (options below) — owned by the people using the tracker
  notes: Notes                      # text — owned by the people using the tracker

# Option labels for the select columns.
fetch_options:
  ok: OK
  paste_needed: Cal enganxar
  duplicate: Duplicat
status_options:
  new: Nou
  extra: [Interessant, Visita, Descartat]   # created at setup, never written by the skill
