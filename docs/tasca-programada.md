*[Read in English](scheduled-task.en.md)*

# La tasca del vespre

Aquesta tasca programada fa cada vespre el que faries tu a mà: llegeix les alertes de
pisos, afegeix els nous al teu seguiment de Notion i t'envia un correu amb el resum.

**Necessites:** les dues skills (`catalonia-house-cost` i `property-alerts-digest`), el
seguiment ja creat («crea el meu seguiment de pisos») i els connectors de **Notion** i
**Gmail** activats a Claude. És l'únic pas que fa servir l'eina d'enviar del connector de
Gmail, i només per enviar-te el resum a l'adreça que posis al text. Deixa activada només
aquesta, i que et demani permís; la resta d'eines que envien o modifiquen correu,
desactivades. Com que la tasca va en mode automàtic (pas 3), pot enviar quan s'executa. Si no vols cap enviament, treu del text la part del correu: el resum
queda igualment al xat de la tasca i a Notion.

## Com crear-la

1. A Claude, crea una tasca programada nova que s'executi cada dia a l'hora que vulguis
   (per exemple, a les 19:00).
2. Copia-hi el text de sota tal qual i canvia només `EL_TEU_CORREU` per la teva adreça
   (pots posar-ne dues, separades per una coma, si busques pis en parella).
3. Desa-la en mode automàtic (**Auto**). Si la crees abans de l'hora triada, el primer
   correu arriba aquell mateix vespre; si no, l'endemà.

Si el teu pla no permet tasques programades, fes-ho a mà: cada vespre, en un xat nou,
enganxa el mateix text. És un missatge i un parell de minuts.

## El text per copiar

```text
Fes servir la skill property-alerts-digest: processa les alertes de pisos d'idealista,
habitaclia i fotocasa (no indiquis cap període: la skill ja sap des de quan ha de buscar,
així no es perd cap alerta que hagi arribat tard). Salta els pisos que ja són al
seguiment o repetits entre portals, fes servir la skill catalonia-house-cost amb la
puntuació a cada pis nou o que hagi canviat de preu, i desa cada un amb el seu informe al
seguiment de Notion «Seguiment de pisos».

Quan acabis, envia SEMPRE un sol correu amb el connector de Gmail a EL_TEU_CORREU.
- En HTML (paràgrafs, una llista i enllaços <a href="...">) i també en text pla.
- Assumpte: «Alertes de pisos – <data>: <N> pisos nous o actualitzats» (o «cap pis nou»
  si no n'hi ha).
- Per a cada pis afegit o actualitzat: títol o adreça, municipi, portal, preu (i el preu
  anterior si ha canviat) i la puntuació. Marca'l com a NOU o CANVI DE PREU.
- Cada pis porta dos enllaços, mai adreces soltes a l'HTML: «Veure l'anunci» (l'enllaç
  de la fila al portal) i «Informe a Notion» (la pàgina del pis al seguiment). Al text
  pla, posa-les en línies amb etiqueta («Anunci: <url>», «Informe: <url>»).
- Si no hi ha res nou: un correu curt que ho digui.
No hi posis res més que el resum. Acaba dient què s'ha afegit o actualitzat i confirma
que el correu s'ha enviat.
```

Vols el correu i els informes en anglès? Afegeix al principi: «Treballa i escriu-ho tot en
anglès.»
