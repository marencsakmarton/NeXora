# 13 – Indulási útmutató (Start Guide)

Ez a fájl a kiindulópont. Ha most nyitod meg a projektet (vagy új beszélgetést kezdesz), innen indulj.

## 1. Hol tartunk most?

- **Kész:** a teljes projekt-előkészítés – megvalósíthatósági elemzés, technológiai döntések, 8 hetes ütemterv, minden kötelező dokumentum, mappastruktúra, alap konfiguráció, Git/GitHub tananyag. (Verzió: 0.1.0)
- **Még nincs kész:** programkód. A fejlesztés az 1. héten indul.
- **Következő lépés:** a **W1S1** munkamenet (környezet + GitHub repó + első push), majd W1S2 és W1S3.

## 2. A projektindítás 10 lépése – hol találod?

| # | Lépés | Hol van részletesen |
|---|---|---|
| 1 | Megvalósíthatóság értékelése | `docs/00_FEASIBILITY_AND_TECH_STACK.md` 1. fejezet |
| 2 | Végleges technológiai háttér | `docs/00_FEASIBILITY_AND_TECH_STACK.md` 2. fejezet |
| 3 | 8 hetes ütemterv | `docs/02_ROADMAP.md` |
| 4 | Mind a 12 dokumentum (+ kiegészítők) | `docs/01` – `docs/14` |
| 5 | Mappastruktúra | `docs/05_ARCHITECTURE.md` 2. fejezet; élő mappák a gyökérben |
| 6 | GitHub repó létrehozása | `docs/14_GITHUB_GUIDE.md` 2–4. fejezet |
| 7 | Arch Linux fejlesztői környezet | `docs/08_DEVELOPMENT_GUIDE.md` |
| 8 | Első hét feladatai | `docs/02_ROADMAP.md` 1. hét (W1S1–W1S3) |
| 9 | Első munkamenet teendői | ez a fájl, 5. fejezet + `docs/02_ROADMAP.md` W1S1 |
| 10 | Indulási útmutató | ez a fájl |

## 3. A dokumentumok térképe

| Fájl | Mit tartalmaz | Mikor nyisd meg? |
|---|---|---|
| `README.md` | Angol portfólió leírás | GitHubon, bemutatáskor |
| `docs/00_FEASIBILITY_AND_TECH_STACK.md` | Miért ezek a technológiák, kockázatok | Munka előtt egyszer |
| `docs/01_PROJECT_CHARTER.md` | Cél, hatókör, sikerkritériumok | Áttekintéshez |
| `docs/02_ROADMAP.md` | Heti és munkamenet-szintű feladatok (11 ponttal) | Minden munkamenet előtt |
| `docs/03_TASKS.md` | Feladatlista státusszal, checkboxokkal | Munkamenet végén frissítés |
| `docs/04_REQUIREMENTS.md` | FR/NFR/SR/TR/SEC követelmények | Fejlesztés és tesztelés közben |
| `docs/05_ARCHITECTURE.md` | Modulok, adatáramlás, konfiguráció | Kódolás előtt |
| `docs/06_DATABASE.md` | Táblák, SQL DDL, lekérdezések | 4. héttől |
| `docs/07_TEST_PLAN.md` | Tesztesetek és elvárt eredmények | Teszteléskor |
| `docs/08_DEVELOPMENT_GUIDE.md` | Arch Linux beállítás, kódolási szabályok, debug | Első beállításkor és hibakereséskor |
| `docs/09_CHANGELOG.md` | Verziók és változtatások | Kiadáskor, munkamenet végén |
| `docs/10_PROGRESS.md` | Aktuális állapot, következő feladat, napló | **Minden munkamenet elején és végén** |
| `docs/11_NETWORK_TESTING.md` | Tesztlabor, forgatókönyvek, biztonság | Manuális teszteléskor |
| `docs/12_USER_MANUAL.md` | Használat, dashboard, gyakori hibák | Használat közben |
| `docs/13_START_GUIDE.md` | Ez az útmutató | Induláskor |
| `docs/14_GITHUB_GUIDE.md` | Git/GitHub lépésről lépésre | W1S1-től minden Git-művelethez |

## 4. Az első hét (1. hét) feladatai

| Munkamenet | Feladat | Idő | Eredmény |
|---|---|---|---|
| **W1S1** | Arch Linux környezet, venv, Git beállítás, GitHub repo létrehozása, dokumentáció feltöltése | 60 perc | Repó a GitHubon, venv kész |
| **W1S2** | Config betöltés, projektcsomag váz, `python -m nexora` CLI | 45 perc | `--version` és config betöltés működik |
| **W1S3** | Ping prototípus (`diagnostics/ping.py`) | 45 perc | `python -m nexora ping 127.0.0.1` működik |

**M1 mérföldkő:** repo + környezet + működő ping prototípus, commitolva és pusholva.
Részletes leírás minden lépéssel: `docs/02_ROADMAP.md` → 1. hét.

## 5. Az első munkamenet (W1S1) pontos teendői

Cél: 60 perc alatt kész legyen a fejlesztői környezet és a GitHub repó.

1. **Terminál megnyitása.**
2. **Csomagok telepítése:**
   ```bash
   sudo pacman -S --needed python python-pip git iputils iproute2 base-devel
   ```
   Ellenőrzés: `python --version` (3.12+), `git --version`, `ping -c 1 127.0.0.1`.
3. **Git alapbeállítás** (saját adataiddal):
   ```bash
   git config --global user.name "Neved"
   git config --global user.email "email@example.com"
   git config --global init.defaultBranch main
   ```
4. **Virtuális környezet** a projekt mappájában:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   pip install -e .
   ```
   Ellenőrzés: a parancssor elején `(.venv)` látszik; `pip list` mutatja a csomagokat.
5. **GitHub repó létrehozása:** kövesd a `docs/14_GITHUB_GUIDE.md` 2. fejezetét (új **public** repo `NeXora`, README nélkül).
6. **Helyi repó inicializálása és feltöltés:**
   ```bash
   git init
   git status                 # ellenőrizd, hogy .venv NEM szerepel a listában!
   git add .
   git commit -m "docs: initial NeXora project documentation"
   git remote add origin https://github.com/<felhasznalonev>/NeXora.git
   git push -u origin main
   ```
   (Ha a GitHub `git@github.com:...` SSH címet ajánl, a HTTPS cím is használható; a részletek a GitHub útmutatóban.)
7. **Ellenőrzés:**
   ```bash
   git status          # "working tree clean"
   git log --oneline   # látod a commitot
   ```
   A GitHub oldalon frissítsd az oldalt: látszik a README, a `docs/` mappa a dokumentumokkal. A `.venv/` nem látszik.
8. **Munkamenet lezárása:** írd be az eredményt a `docs/10_PROGRESS.md` munkamenet-naplójába, pipáld ki a W1S1-et a `docs/03_TASKS.md`-ben, majd commitold és pushold ezt a két fájlt is:
   ```bash
   git add docs/03_TASKS.md docs/10_PROGRESS.md
   git commit -m "docs(progress): complete W1S1"
   git push
   ```

**Elfogadási kritérium:** a repó elérhető a GitHubon, a push sikeres, `git status` tiszta, venv aktív és a függőségek telepítve, a repóban nincs `.venv`, adatbázis, napló vagy titok.

## 6. Munkamenet-rutin (minden alkalommal)

**Munkamenet elején (2 perc):**
1. `cd` a projekt mappájába, `source .venv/bin/activate`.
2. Nyisd meg a `docs/10_PROGRESS.md` „Következő munkamenet” részét.
3. Nyisd meg a `docs/02_ROADMAP.md`-ban az aktuális munkamenet leírását.

**Munkamenet közben:**
4. Dolgozz a roadmap lépésein; kis lépésekben, gyakran próbáld ki.
5. Hibánál először a hibaüzenetet olvasd el, utána a `docs/08_DEVELOPMENT_GUIDE.md` hibakeresés részét.

**Munkamenet végén (5 perc):**
6. Futtasd a teszteket (ha már van): `pytest -q`.
7. Frissítsd a `docs/10_PROGRESS.md`-t (munkamenet-napló + következő feladat) és pipáld ki a `docs/03_TASKS.md`-ben.
8. `git status` → `git add` → `git commit -m "..."` → `git push`.

## 7. Hogyan kövesd a haladást?

- **Heti mérföldkő:** minden hét végén teljesül a roadmap szerinti M1–M8 mérföldkő (elfogadási kritériummal). Csak akkor lépsz tovább, ha teljesült.
- **Feladatlista:** `docs/03_TASKS.md` checkboxok (`[ ]` → `[x]`).
- **Állapot:** `docs/10_PROGRESS.md` – aktuális munkamenet, következő feladat, munkamenet-napló, tesztek eredménye.
- **Verziók:** `docs/09_CHANGELOG.md` – minden lezárt hét után új verzió (0.2.0, 0.3.0, ... 1.0.0).

## 8. Néhány jó tanács a fejlesztéshez

- **Ne ugorj feladatot.** A hetek egymásra épülnek; a későbbi modulok az előzőekre támaszkodnak.
- **Ne legyen tökéletes az első változat.** Először működjön, aztán tisztítsd, végül teszteld.
- **Kérj segítséget, ha elakadsz**, de előbb próbáld meg 15 percig magad: hibaüzenet, `docs/`, példa parancsok.
- **Rendszeresen commitolj** – kisebb, gyakrabban, értelmes üzenettel.
- **Fotózd/mentsd a képernyőképeket** minden mérföldkőnél – a 8. hét portfóliójához kellenek.
- **Biztonság:** csak saját hálózat, explicit célok, semmi titok a repóban.
- **Ha a terv változik:** írd le a `docs/09_CHANGELOG.md`-be és indokold a `docs/00_FEASIBILITY_AND_TECH_STACK.md` döntési naplójában – de ne találj ki új ütemtervet minden alkalommal.

Jó munkát! Kezdjük a W1S1 munkamenettel: `docs/14_GITHUB_GUIDE.md` + `docs/08_DEVELOPMENT_GUIDE.md`.
