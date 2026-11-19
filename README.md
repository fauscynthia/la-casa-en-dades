# La casa, en dades

Comprar un pis costa molt més que el preu de l'anunci: ITP, notaria, registre, gestoria,
IBI, taxa de residus… i, amb hipoteca, cal tenir en efectiu prop d'**un terç del preu**.
Aquest sistema, fet amb [Claude](https://claude.ai), fa visibles aquests costos amagats per
a qualsevol pis de Catalunya, a qualsevol preu. Després t'ajuda a puntuar-lo amb els teus
criteris i a desar-lo en una taula de Notion. No cal saber programar.

Es publica per capítols, un cada setmana, al costat de la sèrie **«La casa, en dades»**.
Cada capítol afegeix una peça que funciona amb les anteriors.

> **In English.** A Claude-based toolkit that makes the hidden costs of buying a home in
> Catalonia visible (purchase tax, notary, IBI, the ~1/3 of the price needed in cash), at
> any price. Released one chapter a week alongside a Catalan newsletter series. Chapter 01
> is a skill that works
> out everything buying a flat or house really costs in any Catalan town: cash to close,
> monthly cost, down-payment tables on 30 vs 20 years. No accounts to connect, no coding
> needed.

```mermaid
flowchart LR
  A[Anuncis] --> B[Cost real]
  B --> C[Puntuació]
  C --> D[Taula de Notion]
```

## Capítols

| | Capítol | |
|---|---|---|
| 00 | **Cada vespre m'arribaven una pila d'alertes de pisos** · el problema, i com és el sistema | 📖 [Recepta 00](https://cyncuriosia.substack.com/p/filtrar-alertes-pisos-ia) |
| 01 | **El preu del pis no és el preu del pis** · el cost real de cada pis | ✅ [Recepta 01](https://cyncuriosia.substack.com/p/cost-real-comprar-pis) |
| 02 | Com puntuar un pis · els teus criteris | Properament |
| 03 | Tots els pisos en un sol lloc · la teva taula de seguiment | Properament |
| 04 | Ja no cal que les llegeixis · tot plegat, cada vespre | Properament |

El capítol 00 no té res per instal·lar: explica el problema i ensenya el sistema funcionant.

## Capítol 01 · El cost real de cada pis

📖 [Recepta 01](https://cyncuriosia.substack.com/p/cost-real-comprar-pis)

**Què fa**

Li dones un preu i un municipi (o enganxes un anunci) i et torna un informe amb **tot el
que costa comprar**:

- l'**efectiu que necessites per tancar**: entrada, ITP, notaria, registre, gestoria… (en un
  pis de segona mà amb hipoteca: 20% d'entrada + 10% d'ITP + ~2% de despeses ≈ un terç del
  preu);
- el **cost mensual** de tenir-lo: hipoteca, IBI, taxa de residus, comunitat, assegurança;
- quanta **entrada** posar, del 20% al 100%, amb hipoteca a 30 i a 20 anys;
- com canvia la quota si el **tipus d'interès** puja o baixa;
- una **llista de comprovacions** abans de signar res.

L'informe és un fitxer que obres al navegador: hi pots clicar una altra entrada i els
números es recalculen.

👉 **[Mira un informe d'exemple](https://fauscynthia.github.io/la-casa-en-dades/example-report.html)**
(«289.000 € a Girona», un pis inventat). Inclou la puntuació d'encaix d'una parella
d'exemple; la teva arriba al capítol 02.

**Què necessites**

- Un compte de **Claude** (web, escriptori o mòbil). Res més: cap compte per connectar.

**Instal·lació (5 minuts)**

1. Descarrega `catalonia-house-cost.zip` de la
   [pàgina de descàrregues](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
   **No el descomprimeixis.**
2. A Claude, ves a **Settings → Capabilities** i comprova que *Code execution and file
   creation* està activat (les skills ho necessiten).
3. A la mateixa pàgina, a **Skills → Upload skill**, puja el `.zip`.
4. Obre un xat nou i escriu, per exemple: **«289.000 € a Girona»**. La skill s'activa sola;
   no cal esmentar-la.

**Què pots demanar**

- «Quant costa un pis de 320.000 € a Girona?»
- Enganxa l'enllaç o el text d'un anunci → l'informe complet.
- Enganxa **diversos anuncis o preus** alhora (fins a 10) → primer una taula resum, un pis
  per fila, i després tries de quins vols l'informe complet.
- «Tinc 90.000 € estalviats, quina entrada em convé?» (mira les taules d'entrada)
- «Comprar o llogar? El lloguer seria de 1.100 € al mes.»
- «Què he de comprovar abans de signar les arres?»

Claude respon en l'idioma en què li escrius (català, castellà o anglès).

**Límits**

- Calcula costos; no diu si el preu és just ni si et pots permetre la hipoteca amb els teus
  ingressos.
- Els tipus municipals (IBI, taxa de residus) només estan verificats per als municipis de
  la taula de la skill. Per a la resta, Claude els busca a les ordenances fiscals i en cita
  la font; si no els troba, et dirà que els demanis al venedor (rebut de l'IBI). **Mai
  s'inventa un tipus.**
- Si Claude no pot obrir l'enllaç d'un anunci, enganxa'n el text: funciona igual.

> **Avís.** És una eina per planificar, no assessorament financer, fiscal ni legal. Les
> dades municipals es van verificar el 2026 i poden canviar. Confirma sempre les xifres amb
> una gestoria, la notaria o el teu banc.

## Contribuir

Saps el tipus d'IBI o la taxa de residus del teu municipi, amb la font oficial? Mira
[CONTRIBUTING.md](CONTRIBUTING.md). Per construir i provar el projecte: `python3 build.py`
i `node --test tests/*.test.mjs`.

## Llicència

[MIT](LICENSE): fes-ne el que vulguis, citant-ne l'origen.
