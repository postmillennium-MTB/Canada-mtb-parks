# Canada Lift-Served MTB Parks — Guide interactif

**30 parks · 7 provinces & territories · Bilingual EN/FR**
Part of [postmillenniumrenaissance.com](https://postmillenniumrenaissance.com)

Last update: December 2026.

[English](#english) · [Français](#français)

---

## English

### About

A single-file interactive HTML guide to every lift-served mountain bike park in Canada: parks reached by chairlift, gondola, funicular or similar fixed lift for bike uplift, with dedicated downhill trails to ride back down. It covers seven provinces and territories and was built for trail advocacy, tourism research and the Canadian MTB community.

It is fully bilingual (English/French), supports Metric / Imperial / Both unit display, and is self-contained. The only thing loaded from the network is the Google Fonts stylesheet; the map is built in.

**Scope.** "Bike park" here means lift-access, downhill-oriented riding: a chairlift, gondola or funicular carries bikes up to dedicated downhill trails. Pump tracks, dirt-jump lines, skills parks and shuttle-only operations are excluded even when the operator calls them a bike park. The test is "is there a lift", never "does the operator call it a bike park". (Nitehawk, Sir Sam's, Mont Sutton and Vélo MSM are included with the *Surface Lift* or *Limited Uplift* badges so the limitation is visible.) See `CLAUDE.md` for the reasoning.

### Features

- Province-by-province accordion with park cards: vertical, trails, season, lift type, badges, and the province's or territory's flag in the bottom-right corner
- French/English toggle: UI strings, park notes and badge labels all switch
- Metric / Imperial / Both unit toggle (both figures are stored, never converted, so published numbers aren't distorted by rounding)
- Interactive Leaflet map with province-coloured markers and clustering
- **Card buttons**, the same three the Patent Atlas and Europe guide cards carry: a heart to save the park to Favorites (kept in this browser only, under `pmr-ca-parks-favorites`), share (copies a link that opens the guide at that park's card, `#park=<slug>`, plus `&lang=fr` when the guide is in French) and copy (copies the park's name, town, vertical and trails, with the link). Once a park is saved, a **Favorites** button appears beside the province menu and shows only the saved parks.
- **Road-trip mode** on the map: press *Plan a road trip*, draw your route with a finger or mouse, and it snaps to real highways (ferries included, so Vancouver Island works). Parks within a chosen distance are numbered in travel order with their km marker and how far off the route they sit; tick up to 9 as stops and open the trip in Google Maps. A loop drawn back to its start is planned as a round trip. Follows the language and units toggles.
- **Stats** view: rank all parks by vertical drop or trail distance, or filter by badge
- **Mountain** view, six styles picked from an icon grid (two rows of three) and remembered on the device:
  - **Spike map** (default): a tilted map with a spike rising from each park, spike height = vertical drop. BC & Rockies close-up, Eastern Canada close-up or all of Canada, with a tilt slider. Zoom with a pinch, the + and − buttons or Ctrl + scroll; once zoomed, drag to move around. Zoomed in, the spikes keep their size and spread apart, so a crowded cluster can be told apart.
  - **Summit crown**: a ring of peaks, one per park, grouped by province from west to east, or sorted tallest first.
  - **Classic**: pick parks and see their vertical drop as a skyline of peaks (the shared peak chart, unchanged).
  - **Ridgeline**: one ridge per province or territory, north at the back; each peak is a park, placed west to east. Scrolls sideways on phones.
  - **Province columns**: a dot per park in a column per province, with a bar at the median.
  - **Province mosaic**: a tile per park sized by its vertical, grouped by province. Published verticals don't all measure the same thing, and the chart says so.
  Every style but Classic follows the search and province filter, and draws every park on one shared scale. Their code is the same block in all four PMR park guides (Canada, USA, New Zealand, Europe); only the `MV` settings object above it differs.
  - label style adapts to how many peaks are shown (names under each peak, rotated names, or hover/tap only)
  - hover or keyboard focus floats the park name over its peak; on touch, first tap shows the name and a second tap removes the peak
  - a newly added peak shimmers once
- Trail Map and Learn More buttons on every park card
- Badge system with 11 badge types (see Badge Key) and a collapsible bilingual key
- Province filter and search
- Four colour schemes, each named for a Father of Confederation — Sir John A. Macdonald (light, the default), Sir George-Étienne Cartier (blue), George Brown (brown) and Thomas D'Arcy McGee (green) — with a theme switcher that remembers your choice

### Opening the widget

Open `index.html` in any modern browser. No web server, build step or installation is needed. All JavaScript (Leaflet 1.9.4, Leaflet.MarkerCluster 1.5.3) is embedded in the file.

For GitHub Pages, enable Pages on the repository; the file is already named `index.html`, so it is served at the site root.

### 30 parks by province / territory

28 operated in 2026, Sir Sam's was closed for the season, and 1 (Cypress Mountain) is announced.

| Province / Territory | # | Parks |
|---|---|---|
| British Columbia | 12 | Whistler, Revelstoke, Kicking Horse, Fernie, Mount Washington, Sun Peaks, SilverStar, Big White, Panorama, Grouse Mountain, RED Mountain, Cypress Mountain (opening 2027) |
| Québec | 10 | Mont-Sainte-Anne, Bromont, Le Massif de Charlevoix, Camp Fortune, Montcalm, Sommet Saint-Sauveur, MbPark / Mont Blanc, Mont Sutton, Vélo MSM, Centre Vorlage |
| Ontario | 2 | Horseshoe Valley, Sir Sam's (closed 2026; 2027 uncertain) |
| Alberta | 2 | WinSport, Nitehawk Adventure Park |
| New Brunswick | 2 | Parc-Vélo Sugarloaf, Poley Mountain |
| Nova Scotia | 1 | Wentworth |
| Yukon | 1 | Mount Sima |

Manitoba, Saskatchewan, Prince Edward Island, Newfoundland & Labrador, the Northwest Territories and Nunavut have no confirmed lift-served mountain bike parks.

### Badge key

| Badge | English | Français |
|---|---|---|
| Closed | Not operating this season — closed temporarily or for good; see the park note for the reason and any reopening plan | N'exploite pas cette saison — fermé temporairement ou définitivement ; voir la note du parc pour la raison et tout projet de réouverture |
| Opening 2027 | Announced, not yet open — construction underway, targeting a 2027 opening | Annoncé, pas encore ouvert — construction en cours, ouverture ciblée pour 2027 |
| New 2025 | Opened or debuted in 2025 | Ouvert ou inauguré en 2025 |
| UCI World Cup | Has hosted UCI Downhill World Cup rounds | A accueilli des épreuves de Coupe du Monde UCI de descente |
| UCI World Championships | Has hosted the UCI Mountain Bike World Championships | A accueilli les Championnats du Monde UCI de vélo de montagne |
| Gravity Logic | Designed and/or built by Gravity Logic (Whistler, BC) | Conçu et/ou construit par Gravity Logic (Whistler, C.-B.) |
| Kodiak TW | Designed and/or built by Kodiak Trail Works | Conçu et/ou construit par Kodiak Trail Works |
| Community / Non-Profit | Community-owned, publicly-operated, or non-profit | Propriété communautaire, gestion publique ou OBNL |
| Surface Lift | Uses a surface/drag lift — not a chairlift or gondola | Utilise une remontée de surface — pas un télésiège ni une télécabine |
| Limited Uplift | Lift access is limited: specific days, times, or ride counts only | Accès par remontée limité : jours, horaires ou montées spécifiques |
| Loam Pass | Included in the Loam Pass multi-resort pass | Inclus dans le laissez-passer multi-destinations Loam Pass |

The badge list and its order live in one place (`BADGE_ORDER` in `index.html`); the descriptions are in the `badgeDesc` translations (both languages).

### Data sources

- Official park and resort websites
- Trailforks (trail network data and trail counts)
- Gravity Logic official client list (whistlergravitylogic.com/clients)
- Kodiak Trail Works
- UCI MTB World Series historical records
- Mountain Biking BC / Tourism BC
- Bike Magazine, Singletracks and Pinkbike for supplementary park details
- Base list: Two Wheeled Wanderer (Becky Timbers)

### Data notes

- Every English park note lists its sources on the card, with the date they were last checked.
- Trail distances (km) are confirmed from official sources for two parks: Whistler (80 km) and Sun Peaks (89 km). Other parks list a trail count only; the guide does not guess a distance.
- Vertical drop is the lift-served vertical from the highest accessible lift terminal to the base, as published by the park. Both metres and feet are stored.
- Season dates, hours and lift availability change annually. Verify with each park before a visit.
- Grouse Mountain and RED Mountain opened in 2025 (Phase 1); counts and distances will grow. RED Mountain is Phase 1 of a four-phase Gravity Logic master plan.
- **Cypress Mountain** is announced but not open; construction is underway toward a summer 2027 target. The vertical shown (279 m / 915 ft) is the trail's published top-to-bottom descent, not the 356 m / 1,168 ft rise of the Raven Ridge chairlift. Trail count and distance haven't been published.
- **Sir Sam's** (ON) carries the *Closed* badge: the 2026 mountain bike season was cancelled (trails closed, camps not held) while a new quad chairlift is built. The resort says only that it will assess resuming operations for 2027, so next season is uncertain. Its figures reflect the last season it operated (2025). Source: sirsams.ca/explore/mountain-biking.
- **Mont Sutton** carries *Limited Uplift*: the network is mostly XC/enduro with some downhill, and chairlift access is per ride or a pass add-on.
- **Vélo MSM** is a volunteer-run trail network; lift days are run by Mont Ste-Marie resort management, so confirm lift operation before visiting.
- Calabogie Peaks (ON) was a lift-served DH park but discontinued bike uplift in the mid-2000s and is excluded.

### Closed parks

<!-- CLOSED-PARKS:BEGIN -->
**Closed parks stay on record** (Jon's rule, December 2026). A park that closes keeps its card,
marked Closed, and gets a row here with the date, what closed and a source. Rows are never deleted:
a park that reopens or changes its name moves to the last table. `tools/check-closed-parks.py`
runs on GitHub after every change and fails if a park goes missing from these tables or from the
guide. The check reports the problem; it can't stop a change made directly on `main`, so fix a red
result when it appears.

#### Closed or paused, still on the guide

| Park | Location | Status | Since | What closed | Coming back? | Source |
|---|---|---|---|---|---|---|
| Sir Sam's Bike Park | Eagle Lake (Haliburton), ON | Closed | Summer 2026 | Trails and camps, while a quad chairlift is built | To be assessed for 2027 | [Sir Sam's](https://www.sirsams.ca/explore/mountain-biking) |

#### Closed, no card on the guide

| Park | Location | Since | What closed | Source |
|---|---|---|---|---|
| Calabogie Peaks | Calabogie, ON | Mid-2000s | Bike uplift | From the data notes above; source not recorded |

#### Reopened, renamed or removed

| Park | What happened |
|---|---|

<!-- CLOSED-PARKS:END -->

### Technical notes

- Single HTML file (about 1 MB including the embedded libraries and highway data); no build step, bundler or package manager
- Leaflet 1.9.4 and Leaflet.MarkerCluster 1.5.3 embedded inline
- **Map:** real province, territory, neighbouring-country and lake outlines from Natural Earth (public domain) baked into the file, with city labels that appear as you zoom. No tile server, no outside requests, re-coloured by each theme. (It used OpenStreetMap tiles until November 2026; CARTO before that, until CARTO required an API key.)
- **Road-trip highways:** `NA_ROADS`, one US + Canada network shared with the USA guide: every Canadian road class plus ferries, US interstates, US routes and Alaska's highways from Natural Earth's public-domain 1:10m roads, plus about 50 park access roads from OpenStreetMap (~344,000 km in ~177 KB), baked into the file. `tools/build-road-network.py` with `0.01 4 250 NA tools/park-access.geojson` rebuilds it exactly, and `tools/install-road-network.py` writes it into both guides. No routing server. Trips cross the border where highways do.
- **Mountain tab styles** (every style but Classic, and the icon grid) are one block marked `MOUNTAIN TAB STYLES (shared)`, the same in all four PMR park guides. What is Canada's own sits in the `MV` settings object just above it: the map frames (`frames`, in degrees), the land shapes, colours, wording and how a park card opens. Change the shared block in all four guides or none; see Sister guides below.
- Iframe-safe and mobile-first; designed to embed on postmillenniumrenaissance.com and in Pinkbike articles

### How park cards are written

The standard for all four PMR park guides (USA, Canada, New Zealand and Europe), set by the
author in December 2026. It applies to new and rewritten cards; older cards here keep their
text until they are next rewritten.

**Voice.** The author's own, "redfoxrun" (their Pinkbike handle): plain, short, data-first
sentences that say what is not known. Never invent ride experiences, and never write as if the
author rode somewhere unless they say so.

**What makes a park different.** Cover what applies and skip what doesn't:

- the nearest big city, and how far it is in a straight line
- **Funiculars and easyLOOP systems: call them out in almost every case.** Funiculars above all,
  because they are relatively unique. An easyLOOP is a tow hook that lets a drag lift pull bikes
  by the stem. Mention any other lift only when it's worth knowing about
- a well-known racer from the town or the area
- bike and component makers, and notable residents, near the park, in the province or territory, or
  elsewhere in Canada. Not every park will have one, so leave this out when nothing fits
- races, festivals and local history or geography

**Sources.** Every claim needs one that can be checked. If there is none, leave the claim out.

### Sister guides

This guide is one of four PMR lift-served bike park guides. Each one is its own repo
with its own single `index.html`, and each links to the other three from the
"Other bike parks:" flag row under its title.

| Guide | Repo | Live page |
|---|---|---|
| USA | `postmillennium-MTB/USA-bike-parks` | postmillenniumrenaissance.com/parks-us/ |
| Canada | `postmillennium-MTB/Canada-mtb-parks` | postmillenniumrenaissance.com/parks-ca/ |
| New Zealand | `postmillennium-MTB/kiwi` | postmillenniumrenaissance.com/kiwi/ |
| Europe | `postmillennium-MTB/euro` | postmillenniumrenaissance.com/euro/ |

Nothing is shared at runtime. These blocks are copied into every guide and must stay
identical:

- **Mountain tab styles:** everything between `MOUNTAIN TAB STYLES (shared)` and
  `END MOUNTAIN TAB STYLES` (the icon grid and every chart but Classic), and its styles
  between `MOUNTAIN STYLE GRID CSS (shared)` and `END MOUNTAIN STYLE GRID CSS`. Each guide
  sets its own frames, colours, groups and data hooks in the `var MV = {...}` object just
  above the script block, never inside it.
- **Classic peak chart:** `function renderPeakChart`. Each guide only supplies the items.
- **"Other bike parks:" flag row:** the styles between `SISTER GUIDES ROW STYLES (shared)`
  and `END SISTER GUIDES ROW STYLES`, and the markup between `SISTER GUIDES ROW (shared)`
  and `END SISTER GUIDES ROW`. Each guide sets the five `--sg-*` colours and hides its own
  flag outside the block. The flags are drawn inline, so they need no image files.
- **`tools/check-shared.py`**, the script that compares all of the above.

The rule: change a shared block in all four guides or in none. After a change, run
`python3 -I tools/check-shared.py` from any one repo with the other three cloned next to
it, or add `--github` to compare what is on GitHub. It prints OK for each block or shows
the lines that drifted. A new feature that every guide should get belongs in a shared
block, with the per-guide settings kept outside it.

**Same inclusion rule in all four, and the same "What counts?" list:**

- Chairlifts: yes
- Gondolas: yes
- Surface lifts (drag lifts such as T-bars and platters, marked with the Surface Lift badge): yes
- Funiculars: yes
- easyLOOPsystem (a tow hook that lets a drag lift pull bikes by the stem): yes, with its own badge in Europe and Canada
- Shuttles: no

A park is in when one of the "yes" lifts carries bikes up to dedicated downhill trails. Pump
tracks and skills parks are out, whatever the operator calls them, and so is shuttle-only
riding (a park that is mostly lift-served and shuttles one lower section stays in). Each guide
states the rule on the page (USA and Canada in the footer, in French too in Canada; New Zealand
and Europe in the note above the map), so a change to the rule goes into all four.

The USA and Canada guides also share the cross-border road-trip data. Their `tools/`
folders are identical: `install-road-network.py` writes the same `NA_ROADS` road network
into both pages, and `sync-other-parks.js` copies each country's parks into the other
guide's road trips.

**Possible later move:** keep one master copy of each shared block and have a small
script copy it into the four pages before upload. That ends the hand copying, but it adds
a build step to a workflow that today is "replace `index.html` in GitHub's web UI". Not
done yet; until then the drift check is the safeguard.
- No analytics and no data collection; the only external request is Google Fonts

### Appearance

- **Colour schemes** are solved numerically, not by eye, for the "would this survive being printed or saved as a PDF?" standard: main text ≥ 11.5:1, secondary ≥ 9:1, muted ≥ 7:1, accent-as-text ≥ 7:1. Province colours each hold ≥ 3:1 on all four themes.
- **Print / Save as PDF** uses a built-in light palette for every theme, with the page texture hidden. There is deliberately no print button.
- **Page texture** is two faded layers from the PMR texture catalogue, and each scheme has its own pairing: Macdonald uses `crowe-1882-12657` + `us-d268339`; Cartier `us-d268339` + `crowe-1882-12657` (teal inks); Brown `crowe-1884-14685` + `crowe-1882-13102` (amber inks); McGee `us-d268339` + `crowe-1882-13102` (green and purple inks, vertical fades). The Crowe patents (1882–1884) are adapted and long expired; `us-d268339` is US Design Patent 268,339. The dark schemes run their textures at low strength to protect text contrast. The credit line in the footer is required.
- `low-pile-carpet.css` is an unused, reusable procedural texture kit for small accents (cards, plates). It is not wired into the page.

### Colour scheme names

The four colour schemes are named for Fathers of Confederation. The active name shows beside the colour dots in the top bar on wide screens, and as a tooltip everywhere.

- **Sir John A. Macdonald** (light, the default): the primary architect of Confederation and the first Prime Minister of Canada, who led the movement to unite the British North American colonies into a single dominion.
- **Sir George-Étienne Cartier** (blue): a key joint-premier from Canada East (Quebec) who strongly promoted federalism and worked to ensure the protection of French-Canadian rights, language and civil law within the new union.
- **George Brown** (brown): a prominent journalist (founder of *The Globe* newspaper) and politician who built a crucial political coalition to help break a legislative deadlock and advance the framework for a federal system.
- **Thomas D'Arcy McGee** (green): a Father of Confederation, orator and journalist who passionately championed a unified, multi-ethnic Canadian nationality stretching from sea to sea.

### Credits

Developed for Post Millennium Renaissance for trail advocacy and community planning. Trail data and builder attributions were researched from publicly available sources.

Built with Leaflet.js (BSD 2-Clause) and Leaflet.MarkerCluster (MIT). Map outlines, place names and road-trip highways from Natural Earth (public domain); park access roads © OpenStreetMap contributors (ODbL). Background patterns from US Design Patent Nos. 12,657 and 268,339.

### Changelog

- Dec 2026 — Two fixes. Mount Sima's map pin moved from 60.7600, -135.0700 (north of Whitehorse) to 60.6122, -135.0458, about 16 km south. That is the point on freeride.com's Mount Sima page; Trailforks, Mountain Forecast and the Yukon weather station on the hill are all within 2 km of it. The French note on Bromont now says 1992 was the third World Championships, not the second. The USA guide's road trips keep a copy of the pin and need the same change.
- Dec 2026 — All 30 English park notes rewritten to the card rules above, each with its sources and a "checked" date shown under the note (`sources` and `checked` in `PARKS`; same look as the Europe guide). French notes are unchanged and older, so the source line stays off in French. Corrected from the parks' own pages and results: Bromont's 1992 Worlds were the third, not the second; Panorama's bike lift is the Mile 1 Express, not the Champagne Express; Fernie's daily lift is the Elk Chair; Bromont runs two lifts for bikes, not four; Mont-Sainte-Anne's World Cup years now read 1991–2025 (it was not on the 2026 calendar); Whistler (2026) and Grouse (2001, 2003) gained the UCI World Cup badge; Poley lost the Community / Non-Profit badge (it was owned by local shareholders and was sold in December 2026); trail counts updated for eleven parks, seasons for four and lift names for five. Vertical drops and coordinates are unchanged.
- Dec 2026 — The mark at the top left of the page is now a moose (🫎) in place of the maple leaf (Jon's request). Phones and computers from before 2023 may show an empty box in its place, since the moose emoji is newer.
- Dec 2026 — Each park card shows its province's or territory's flag in the bottom-right corner, 36 px tall like the country badges in the Europe guide. The seven flags are the current official ones from Wikimedia Commons, stored inside the page as small WebP images in `FLAGS` (just above `PROVINCES`), so nothing is loaded from the network. They add about 29 KB.
- Dec 2026 — Picking a park in the Mountain tab's Province mosaic shows the same flag on the card under the chart.
- Dec 2026 — Inclusion rule now names funiculars: "chairlift, gondola or funicular access for bikes, with dedicated downhill trails to ride back down" (footer, EN/FR; same rule in all four guides). No Canadian park was left out for having a funicular, so the park list is unchanged.
- Dec 2026 — Mountain tab: three more styles (Ridgeline, Province columns, Province mosaic), in English and French, brought over from the Europe guide into the shared block; the three Style buttons became an icon grid.
- Dec 2026 — "Other bike parks:" row under the title, with flag links to the USA, Europe and New Zealand guides (the same row in all four guides; text in French when the page is). `tools/check-shared.py` added to catch shared code that drifts between the guides.
- Dec 2026 — Mountain tab: Spike map is now the default (a tilted map of Canada, one spike per park, height = vertical drop; BC & Rockies, Eastern Canada or all of Canada, with a tilt slider). Summit crown (a ring of peaks by province, or tallest first) and Classic (the original skyline) are a tap away under Style, and the choice is remembered. Built from the Europe guide's version; the same code block runs in the USA and New Zealand guides. All 30 parks publish a vertical, so all 30 appear.
- Dec 2026 — Link previews: description, canonical link to postmillenniumrenaissance.com/parks-ca/, and Open Graph / Twitter tags (EN + FR text, PMR icon), so a shared github.io link shows a title and a line of text instead of a bare URL. Footer links to the US guide's PMR page (EN/FR). Timeline's third milestone now reads 2026 (its park count was already live); footer "Last update" moved to December 2026.
- Dec 2026 — Road network: NM-68 (Española–Taos) added from OpenStreetMap, so trips from Albuquerque or Santa Fe reach Taos and Angel Fire directly. Earlier: access roads (OpenStreetMap) to two new US parks, Granite Gorge (NH) and Taos Ski Valley (NM); same NA_ROADS as the USA guide.
- Dec 2026 — Centre Vorlage (Wakefield, QC) added: chairlift-served, Loam Pass. 415 ft / 15 trails from Loam Pass; 20+ km of trails and the lift passes from centrevorlage.ca. The 126 m figure is converted from Loam's 415 ft (no metric figure is published). 30 parks.
- Dec 2026 — Loam Pass flags checked against loampass.com's destination list (81 destinations, Dec 3, 2026): Panorama and Montcalm (listed as Ski Montcalm) added, so 7 Canadian parks now carry the Loam Pass badge.
- Nov 2026 — Road trips: “Highlight Loam Pass” option (EN/FR) colours Loam Pass parks along the trip, in Canada and the US. Map: parks only group at country / multi-province zoom; zoomed into a region, each park is its own dot.
- Nov 2026 — Share button in the top bar (EN/FR): opens the phone's share sheet, or copies the postmillenniumrenaissance.com/parks-ca/ link (icon only on phones).
- Nov 2026 — Map / Stats / Mountain panel moved to the top, right under its tabs and above the province list (same layout as the USA guide); on phones it used to sit below all 29 park cards.
- Nov 2026 — Park access roads: the last stretch of road to ~50 parks the highway data didn't reach (Sun Peaks, Panorama, Mont Sutton, Montcalm, Crested Butte, Mt. Hood…) added from OpenStreetMap, so trips can end at those parks. Baked into the file; nothing fetched at runtime. Park sync now has a read-only `--check` mode.
- Nov 2026 — Cross-border road trips: one shared US + Canada road network, so trips cross the border where highways do; US parks along a route are listed, tagged É.-U./USA and linked to the USA guide (snapshot refreshed by tools/sync-other-parks.js). Drawn loops are followed all the way round.
- Nov 2026 — Add to my trip: after a route is drawn, other parks stay on the map as dots; tapping one (or ticking “Stop”) re-plans the route through that park and adds it to the Google Maps link (EN/FR).
- Nov 2026 — Map tiles replaced by built-in Natural Earth outlines (provinces, neighbouring countries, lakes) and zoom-aware city labels; no tile server or outside requests, re-coloured by every theme.
- Nov 2026 — Road-trip review fixes: sharp corners in a drawing are must-visit points (Tremblant detours no longer get cut); clear EN/FR messages for lines over water, past the US border (with a link to the USA guide) or too short; park dots and dashed highways while drawing; overlapping trip pins merge into a "4–8" badge; Start/Finish labels kept clear of pins; one-row controls on phones; switching language mid-drawing keeps the instructions.
- Nov 2026 — Road-trip mode on the Map tab (draw a route, snap to highways and ferries, parks listed in travel order, Google Maps export); bilingual, follows units. Colours checked in all four schemes and print.
- Oct 2026 — Mountain tab rebuilt: legible labels at any park count, hover/tap name, one-time shimmer for new peaks
- Oct 2026 — Colour schemes revised for print/PDF-level contrast; print palette added
- Oct 2026 — Two-layer page texture from the PMR catalogue; footer wording unified with the USA guide
- Oct 2026 — `closed` badge added (Sir Sam's: 2026 season cancelled for a new quad chairlift, 2027 uncertain)
- Oct 2026 — README converted from README.docx to README.md and brought up to date (park count by province, tiles, Cypress and Sir Sam's status)

---

## Français

### À propos

Guide HTML interactif en fichier unique répertoriant les parcs de vélo de montagne desservis par remontée mécanique au Canada : parcs accessibles par télésiège, télécabine, funiculaire ou remontée fixe similaire pour le transport des vélos, avec des sentiers de descente aménagés pour redescendre. Il couvre sept provinces et territoires et a été conçu pour le plaidoyer en faveur des sentiers, la recherche touristique et la communauté canadienne du vélo de montagne.

Il est entièrement bilingue (anglais/français), prend en charge l'affichage des unités métriques / impériales / les deux, et est autonome. Seule la feuille de style Google Fonts est chargée depuis le réseau ; la carte est intégrée.

**Portée.** Ici, « parc de vélo » signifie une descente desservie par remontée : un télésiège, une télécabine ou un funiculaire monte les vélos jusqu'à des sentiers de descente aménagés. Les pumptracks, lignes de dirt jump, parcs d'habiletés et services de navette seulement sont exclus, même si l'exploitant les appelle « parc de vélo ». Le critère : y a-t-il une remontée ? Voir `CLAUDE.md`.

### Fonctionnalités

- Affichage en accordéon par province avec fiches de parc (dénivelé, sentiers, saison, remontée, badges) et le drapeau de la province ou du territoire dans le coin inférieur droit
- Bascule français/anglais — interface, descriptions et libellés de badges
- Bascule d'unités métrique / impérial / les deux
- Carte Leaflet interactive avec marqueurs colorés par province et regroupement automatique
- **Mode virée** sur la carte : appuyez sur *Planifier une virée*, tracez votre trajet au doigt ou à la souris, et il s'aligne sur les routes réelles (traversiers compris, donc l'île de Vancouver fonctionne). Les parcs à la distance choisie sont numérotés dans l'ordre du trajet, avec leur repère kilométrique et leur distance du trajet ; cochez jusqu'à 9 arrêts et ouvrez la virée dans Google Maps. Suit les bascules de langue et d'unités.
- Vue **Stats** : classer les parcs par dénivelé ou distance de sentiers, ou filtrer par badge
- Vue **Montagne**, six styles choisis dans une grille d'icônes et mémorisés sur l'appareil : **Carte à pics** (par défaut, carte inclinée avec un pic par parc, hauteur = dénivelé ; gros plan C.-B. et Rocheuses, Est du Canada ou tout le Canada, avec curseur d'inclinaison), **Couronne de sommets** (un cercle de sommets regroupés par province d'ouest en est, ou les plus hauts d'abord), **Classique** (choisir des parcs et comparer leur dénivelé sous forme de sommets, inchangé), **Lignes de crête** (une crête par province, le nord à l'arrière), **Colonnes par province** (un point par parc, avec la médiane) et **Mosaïque par province** (des tuiles proportionnelles au dénivelé)
- Boutons Carte des sentiers et En savoir plus sur chaque fiche
- Système de 11 badges avec légende rétractable bilingue
- Filtre par province et barre de recherche
- Quatre thèmes de couleurs, chacun nommé d'après un Père de la Confédération : Sir John A. Macdonald (clair, par défaut), Sir George-Étienne Cartier (bleu), George Brown (brun) et Thomas D'Arcy McGee (vert) ; le choix est mémorisé

### Ouverture

Ouvrez `index.html` dans un navigateur moderne. Aucun serveur, processus de construction ou installation n'est requis. Tout le JavaScript (Leaflet 1.9.4, Leaflet.MarkerCluster 1.5.3) est intégré au fichier. Pour GitHub Pages, activez Pages sur le dépôt : le fichier s'appelle déjà `index.html`.

### 30 parcs par province / territoire

Voir le tableau de la section anglaise — 28 parcs ont été exploités en 2026, Sir Sam's était fermé pour la saison et 1 (Cypress Mountain) est annoncé. Les noms de parcs sont identiques en anglais et en français pour la plupart des parcs québécois. Le Manitoba, la Saskatchewan, l'Île-du-Prince-Édouard, Terre-Neuve-et-Labrador, les Territoires du Nord-Ouest et le Nunavut n'ont aucun parc de vélo desservi par remontée mécanique confirmé.

### Légende des badges

Voir le tableau bilingue de la section anglaise.

### Sources de données

Sites officiels des parcs et stations ; Trailforks ; liste officielle des clients de Gravity Logic ; Kodiak Trail Works ; archives de la Série mondiale UCI ; Mountain Biking BC / Tourisme BC ; Bike Magazine, Singletracks et Pinkbike ; liste de base : Two Wheeled Wanderer (Becky Timbers).

### Notes sur les données

- Les distances de sentiers (km) sont confirmées par des sources officielles pour deux parcs seulement : Whistler (80 km) et Sun Peaks (89 km). Les autres parcs n'indiquent que le nombre de sentiers.
- Le dénivelé est celui desservi par remontée, du terminus le plus haut jusqu'au pied, tel que publié par le parc. Mètres et pieds sont tous deux conservés.
- Les dates de saison, heures et disponibilité des remontées changent chaque année. Vérifiez auprès de chaque parc avant de planifier une visite.
- Grouse Mountain et RED Mountain ont ouvert en 2025 (phase 1). RED Mountain est la phase 1 d'un plan directeur en quatre phases de Gravity Logic.
- **Cypress Mountain** est annoncé mais pas encore ouvert ; ouverture ciblée pour l'été 2027. Le dénivelé indiqué (279 m / 915 pi) est la descente totale publiée du sentier, et non le dénivelé de 356 m / 1 168 pi du télésiège Raven Ridge.
- **Sir Sam's** (Ontario) porte le badge Fermé : la saison de vélo de montagne 2026 a été annulée pendant la construction d'un nouveau télésiège quadruple. Le centre indique seulement qu'il évaluera la reprise pour 2027 ; la saison prochaine est incertaine.
- **Mont Sutton** porte le badge Remontée limitée : le centre positionne son réseau comme XC/enduro, non descente.
- **Vélo MSM** est un réseau géré par des bénévoles ; les jours de remontée sont assurés par la direction de Mont Ste-Marie — confirmez avant de vous déplacer.
- Calabogie Peaks (Ontario) a cessé le transport de vélos au milieu des années 2000 et est exclu.

### Parcs fermés

Les parcs fermés restent dans le guide et dans le tableau « Closed parks » de la section anglaise, avec la date, ce qui a fermé et une source. Ce tableau n'est tenu qu'en anglais. Une vérification automatique échoue si un parc en disparaît.

### Notes techniques

- Fichier HTML unique (environ 1 Mo avec les bibliothèques et les données routières intégrées) ; aucun processus de construction
- **Carte :** contours des provinces, territoires, pays voisins et lacs tirés de Natural Earth (domaine public), intégrés au fichier, avec des noms de villes qui apparaissent au zoom. Aucun serveur de tuiles ni requête externe ; la carte suit chaque thème.
- **Routes des virées :** `NA_ROADS`, un seul réseau États-Unis + Canada partagé avec le guide américain : routes et traversiers canadiens, autoroutes et routes américaines tirés des routes 1:10m de Natural Earth (domaine public), plus une cinquantaine de routes d'accès aux parcs tirées d'OpenStreetMap, intégrés au fichier ; aucun serveur d'itinéraires. Les virées traversent la frontière là où passent les routes.
- Aucune analytique ni collecte de données ; seule requête externe : Google Fonts

### Rédaction des fiches

Règle commune aux quatre guides PMR, fixée par l'auteur en décembre 2026. Elle vaut pour les fiches nouvelles ou réécrites ; les autres gardent leur texte d'ici là.

**Ton.** Celui de l'auteur, « redfoxrun » (son pseudo Pinkbike) : des phrases simples et courtes, les données d'abord, en disant ce qu'on ne sait pas. Aucun récit de sortie inventé ; ne jamais laisser entendre que l'auteur a roulé quelque part, à moins qu'il ne le dise.

**Ce qui distingue un parc** (seulement ce qui s'applique) :

- la grande ville la plus proche et sa distance à vol d'oiseau
- **les funiculaires et les systèmes easyLOOP : à signaler dans presque tous les cas.** Surtout les funiculaires, car ils sont relativement uniques. Un easyLOOP est un crochet qui permet à un téléski de tirer le vélo par la potence. Les autres remontées, seulement si elles sortent de l'ordinaire
- un pilote connu de la ville ou de la région
- les fabricants de vélos et de composants, et les résidents connus, près du parc, dans la province ou le territoire, ou ailleurs au Canada. Tous les parcs n'en auront pas : on omet ce point si rien ne convient
- les courses, les festivals, et l'histoire ou la géographie locales

**Sources.** Chaque affirmation en demande une, vérifiable ; sinon, on la laisse de côté.

### Guides apparentés

Ce guide est l'un des quatre guides PMR des parcs avec remontée (États-Unis, Canada, Nouvelle-Zélande, Europe), reliés par la rangée « Autres parcs vélo : » sous le titre. Certains blocs de code sont copiés à l'identique dans les quatre pages (vue Montagne, graphique classique, rangée de drapeaux) et doivent le rester : on les modifie dans les quatre guides ou dans aucun, puis on lance `tools/check-shared.py`. Détails dans la section anglaise *Sister guides*.

### Apparence

Les thèmes sont calculés pour rester lisibles à l'impression ou en PDF (texte principal ≥ 11,5:1). Une palette claire intégrée s'applique à l'impression ; il n'y a volontairement aucun bouton d'impression. Le motif de fond combine deux couches du catalogue PMR : `crowe-1882-12657` (adapté du brevet américain de dessin no 12 657, Eugene A. Crowe, 1882 ; brevet expiré depuis longtemps) et `us-d268339` (brevet américain de dessin no 268 339).

### Noms des thèmes de couleur

Les quatre thèmes portent le nom de Pères de la Confédération. Le nom actif s'affiche à côté des pastilles de couleur dans la barre du haut sur grand écran, et en info-bulle partout.

- **Sir John A. Macdonald** (clair, par défaut) : principal architecte de la Confédération et premier premier ministre du Canada, qui a mené le mouvement visant à unir les colonies de l'Amérique du Nord britannique en un seul dominion.
- **Sir George-Étienne Cartier** (bleu) : co-premier ministre du Canada-Est (Québec) qui a fermement défendu le fédéralisme et veillé à protéger les droits, la langue et le droit civil des Canadiens français au sein de la nouvelle union.
- **George Brown** (brun) : journaliste et politicien de premier plan (fondateur du journal *The Globe*), qui a bâti une coalition politique décisive pour sortir de l'impasse législative et faire avancer le cadre d'un système fédéral.
- **Thomas D'Arcy McGee** (vert) : Père de la Confédération, orateur et journaliste, ardent défenseur d'une nationalité canadienne unie et multiethnique, d'un océan à l'autre.

### Crédits

Développé pour Post Millennium Renaissance pour le plaidoyer en faveur des sentiers et la planification communautaire. Construit avec Leaflet.js (BSD 2-Clause) et Leaflet.MarkerCluster (MIT). Contours, localités et routes des virées : Natural Earth (domaine public) ; routes d'accès aux parcs © les contributeurs d'OpenStreetMap (ODbL).

## Icons

When the guide needs a new icon, look in these sets first, in this order, so new icons match the line style of the ones already here (24 px grid, 2 px stroke, round ends, `currentColor`):

- **Lucide** (lucide.dev, ISC License): the first choice; most of this guide's icons come from it.
- **Tabler Icons** (tabler.io/icons, MIT License): when Lucide has nothing suitable. The Europe guide's Eiffel Tower mark is Tabler's `building-eiffel-tower`.
- **Google Material Symbols** (fonts.google.com/icons, Apache License 2.0): when neither has it. Pick the Outlined style at a weight close to the 2 px stroke.

Paste the icon into the file as inline SVG (nothing loaded from the network) and keep a one-line comment naming the set, the icon and its license.

## License

© 2026 Post Millennium Renaissance. All rights reserved. Patent documents and third-party images are not covered.

Earlier copies: versions of this repository published before this notice were offered under the PolyForm Noncommercial License 1.0.0. Copies already obtained under that license keep the rights it gave them. See [LICENSE](LICENSE).

Facts, figures and quotations taken from third-party studies and sources remain the property of their authors. This notice covers only this project's own code, selection and arrangement of material, and original text. Third-party components keep their own licenses.
