# 09 – Változásnapló (Changelog)

A formátum a [Keep a Changelog](https://keepachangelog.com/hu/1.1.0/) elvein alapul, a verziószámozás a [Semantic Versioning](https://semver.org/lang/hu/) szerint: `MAJOR.MINOR.PATCH`.

- **MAJOR:** nem kompatibilis változás (pl. adatbázis-séma törő módosítása).
- **MINOR:** új funkció, visszafelé kompatibilis.
- **PATCH:** hibajavítás, apró javítás.

Kategóriák: `Hozzáadva`, `Módosítva`, `Javítva`, `Eltávolítva`, `Biztonság`, `Dokumentáció`.

---

## [Unreleased]

### Hozzáadva
- (A fejlesztés során ide kerülnek az új funkciók.)

---

## [0.1.0] – 2026-12-15 – Projekt előkészítés (dokumentációs kiadás)

### Hozzáadva
- Teljes projekt-előkészítési dokumentációs csomag (15 dokumentum a `docs/` mappában):
  - `00_FEASIBILITY_AND_TECH_STACK.md` – megvalósíthatósági elemzés, technológiai döntések.
  - `01_PROJECT_CHARTER.md` – projekt charter.
  - `02_ROADMAP.md` – 8 hetes, munkamenetekre bontott ütemterv (24 feladat).
  - `03_TASKS.md` – feladatlista prioritással, idővel, státusszal.
  - `04_REQUIREMENTS.md` – FR/NFR/SR/TR/SEC követelmények.
  - `05_ARCHITECTURE.md` – rendszerarchitektúra, modulok, adatáramlás.
  - `06_DATABASE.md` – SQLite séma, DDL, példák.
  - `07_TEST_PLAN.md` – tesztstratégia, tesztesetek.
  - `08_DEVELOPMENT_GUIDE.md` – Arch Linux fejlesztői környezet.
  - `09_CHANGELOG.md` – ez a fájl.
  - `10_PROGRESS.md` – haladáskövetés.
  - `11_NETWORK_TESTING.md` – biztonságos tesztlabor és forgatókönyvek.
  - `12_USER_MANUAL.md` – felhasználói kézikönyv.
  - `13_START_GUIDE.md` – indulási útmutató, első hét, első munkamenet.
  - `14_GITHUB_GUIDE.md` – Git és GitHub tananyag lépésről lépésre.
- Angol nyelvű `README.md` portfólió célra.
- `.gitignore` (Python, venv, titkok, adatbázis, naplók, riportok kizárása).
- `config/config.example.yaml` példakonfiguráció.
- `requirements.txt`, `pyproject.toml` váz.
- Projektmappastruktúra (`src/nexora/...`, `tests/...`, `scripts/`, `reports/`, `logs/`, `data/`).

### Dokumentáció
- Magyar nyelvű tervezési dokumentumok Markdown formátumban, Mermaid diagramokkal.
- Dokumentációs csomag ZIP-ben (`NeXora_dokumentacio.zip`).

### Megjegyzés
- Ebben a kiadásban **még nincs programkód** – a cél a projekt előkészítése. A kód a `docs/02_ROADMAP.md` 1. hetében indul (W1S1).

---

## Verzióterv (előre látható kiadások)

| Verzió | Tervezett tartalom | Tervezett időpont |
|---|---|---|
| 0.1.0 | Projekt előkészítés, dokumentáció | 2026-12-15 (kész) |
| 0.2.0 | 1–2. hét: környezet, ping prototípus, eszközfelderítés | 1–2. hét |
| 0.3.0 | 3. hét: ping, DNS, portellenőrzés | 3. hét |
| 0.4.0 | 4. hét: SQLite, monitorozás | 4. hét |
| 0.5.0 | 5. hét: riasztási rendszer | 5. hét |
| 0.6.0 | 6. hét: REST API, dashboard | 6. hét |
| 0.7.0 | 7. hét: topológia, riportok (CSV/PDF) | 7. hét |
| 1.0.0 | 8. hét: tesztelés, biztonsági ellenőrzés, kiadás | 8. hét |

A tényleges verziókat a fejlesztés során itt kell dokumentálni (dátummal, változtatásokkal).
