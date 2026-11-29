# ForeUnder Coffee House

Home espresso bar site and shot log: Gaggia Classic Evo Pro · GaggiMate Pro · DF64 II · BOOKOO.
Live at https://foreunder.github.io/Coffee/ (GitHub Pages, publishes on every push to `main`). Claude maintains this repo.

## Master copies
| Data | Master | Generated from it |
|---|---|---|
| Shot log | `data/shots.json` | `data/shots.csv`, `data/shots.js` (`window.SHOTS`) |
| Beans, drinks, menu settings | `menu/data.js` | `data/beans.json`, `window.BEANS` in `data/shots.js` |
| Photo album | `album/album.json` + `album/photos/` | — |

Never hand-edit a generated file. Bean purchases and spend live in Jamey's private Google Sheets, not here.

## Updating
- **Shots:** write `/home/claude/pending_shots.json` (`add`, `update`, `beans`, `message`) and run `python3 scripts/sync_shots.py`. It pulls, merges by `n`, rewrites the json/csv/js, sets `left`/`status` on beans in `menu/data.js`, regenerates the bean files, commits and pushes.
- **Beans:** edit `menu/data.js`, then `python3 scripts/beans.py`. A bean's key (the `bean` name in the shot log) is `logName` if set, otherwise `<roaster short> <name>`, e.g. "Hill of Beans Java Estate".
- **Album:** `python3 scripts/album.py PHOTOS... [--place] [--date] [--caption]` for local files; `scripts/album_stage.py` + `scripts/album_merge.py --set "<name>"` for Drive downloads. Published copies are resized and stripped of all metadata (no GPS).

## Pages
| Path | What it is |
|---|---|
| `/` (`index.html`) | Shot log: every pull, reference shots, stats |
| `menu/` | Guest menu. `?order` = ordering version; `#board` = TV board; `?order#bar` = order screen; `?order#table` = table iPad queue |
| `tv/`, `ordertv/`, `quiz/` | Short redirects for the Fire TVs: board, ordering board, Pub Quiz |
| `menu/recipes.html` | Bar recipes, barista-standard milk per drink, current dial-ins, Dial-In Coach |
| `menu/scorecard.html` | Coffees rated golf-style (eagle to double bogey); family ratings via the guest backend |
| `menu/share.html` | Guest photo upload to Jamey's Drive |
| `menu/about.html` | "Why a Thistle?" story |
| `menu/links.html` | Every link in one page (Jamey's admin page) |
| `menu/table.html`, `card.html`, `coaster.html` | Static iPad table card; printable 4×6 QR card; 3×3 coaster inserts (`?order` for ordering QR) |
| `menu/trivia/` | Pub Quiz: `index.html` on the TV, `play.html` on phones (`?qm=1` once = quizmaster), `range.html` solo practice |
| `album/` | Photo slideshow for TV or iPad (`?order=date\|shuffle`, `?s=` seconds) |

## Services
- **Orders:** ntfy.sh topic `ntfyTopic` in `menu/data.js` (no account). Ordering is off unless `ordering: true` or the URL has `?order`.
- **Pub Quiz:** public MQTT brokers over WSS (HiveMQ, EMQX fallback), topics `<ntfyTopic>-quiz-<room>-tv|-in` and `-quiz-live`. Questions: `questions.js`, Open Trivia DB (`otdb.js`, CC BY-SA 4.0) and the family Google Sheet (`family.js`, must stay anyone-with-link viewer).
- **Guest backend:** Google Apps Script web app bound to the "Foreunder Guest Data" sheet; source in `tools/foreunder-guest.gs`, URL in `guestApi` in `menu/data.js`. Takes ratings, pour photos (to Drive "Foreunder Pours") and quiz rounds; GET returns ratings, course records and round history. Editing the `.gs` here does nothing until it's pasted into the Apps Script project and redeployed.

## GaggiMate userscripts (`tools/`)
Safari + Userscripts extension on the iPad; both run on `gaggimate.local`.
- `gaggimate-fahrenheit.user.js` – shows temperatures in °F (display only).
- `gaggimate-autonotes.user.js` – when a shot saves, fills blank Beans, Grind and Dose In from the last shot on the same profile. The GaggiMate page must be open during the shot.
