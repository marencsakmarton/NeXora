# 10 – Haladáskövetés (Progress)

> Ezt a fájlt **minden munkamenet végén** frissíteni kell. Új beszélgetés elején innen lehet folytatni.

## Aktuális állapot

| Mező | Érték |
|---|---|
| Dátum | 2026-12-15 |
| Verzió | 0.1.0 (előkészítés + W1S1) |
| Aktuális hét | 1. hét – Projektindítás és fejlesztői környezet |
| Aktuális mérföldkő | M1 – Repo + környezet + első ping prototípus (folyamatban) |
| Következő munkamenet | **W1S2** – Config betöltés, csomagváz, `python -m nexora` CLI |
| Tesztek állapota | Nincs még teszt (kód még nincs) |
| Blokkoló hibák | Nincs |

## Elvégzett feladatok

- [x] Megvalósíthatósági elemzés és technológiai döntések (`docs/00_FEASIBILITY_AND_TECH_STACK.md`)
- [x] Project Charter (`docs/01_PROJECT_CHARTER.md`)
- [x] 8 hetes ütemterv (`docs/02_ROADMAP.md`) – 24 munkamenet részletes leírással
- [x] Feladatlista (`docs/03_TASKS.md`)
- [x] Követelmények (`docs/04_REQUIREMENTS.md`)
- [x] Architektúra (`docs/05_ARCHITECTURE.md`)
- [x] Adatbázis-terv (`docs/06_DATABASE.md`)
- [x] Tesztterv (`docs/07_TEST_PLAN.md`)
- [x] Fejlesztői útmutató Arch Linuxhoz (`docs/08_DEVELOPMENT_GUIDE.md`)
- [x] Változásnapló (`docs/09_CHANGELOG.md`)
- [x] Haladáskövetés (`docs/10_PROGRESS.md`)
- [x] Hálózati tesztelési útmutató (`docs/11_NETWORK_TESTING.md`)
- [x] Felhasználói kézikönyv (`docs/12_USER_MANUAL.md`)
- [x] Indulási útmutató (`docs/13_START_GUIDE.md`)
- [x] Git/GitHub tananyag (`docs/14_GITHUB_GUIDE.md`)
- [x] `README.md`, `.gitignore`, `config/config.example.yaml`, `requirements.txt`, `pyproject.toml`
- [x] Mappastruktúra létrehozva
- [x] W1S1 – Fejlesztői környezet, venv, Git repo és első push (2026-12-15)

## Folyamatban lévő feladatok

- Nincs. (A következő lépés a W1S2 munkamenet.)

## Hátralévő feladatok (összefoglaló)

- 1. hét: W1S1, W1S2, W1S3 → M1
- 2. hét: W2S1, W2S2, W2S3 → M2
- 3. hét: W3S1, W3S2, W3S3 → M3
- 4. hét: W4S1, W4S2, W4S3 → M4
- 5. hét: W5S1, W5S2, W5S3 → M5
- 6. hét: W6S1, W6S2, W6S3 → M6
- 7. hét: W7S1, W7S2, W7S3 → M7
- 8. hét: W8S1, W8S2, W8S3 → M8 (v1.0.0 kiadás)
- Opcionális bővítések: EXT-1 – EXT-6

Részletek: `docs/02_ROADMAP.md`, `docs/03_TASKS.md`.

## Következő munkamenet pontos feladata

**W1S2 – Konfiguráció és az első Python modul (45 perc)**

1. `src/nexora/__init__.py` – `__version__ = "0.1.0"`.
2. `src/nexora/config.py` – a `config/config.yaml` betöltése (`pathlib`, PyYAML) és alap validáció. Hiányzó vagy hibás fájl esetén érthető hibaüzenet.
3. `src/nexora/__main__.py` – `argparse`: `--version` és `--config` opciók.
4. Ellenőrzés: `python -m nexora --version` kiírja a verziót; a config betöltődik. Rossz config fájlnév → érthető hiba, nem összeomlás.

Elfogadási kritérium: hibás vagy hiányzó config esetén a program magyarázó hibát ad; a `config/config.yaml` nincs a gitben.
Részletek: `docs/02_ROADMAP.md` → W1S2.

## Munkamenet-napló

Minden munkamenet végén másolható sablon:

```markdown
### Munkamenet W1S1 – 2026-12-15 (időtartam: 60 perc)
- Elvégzett feladatok:
- Módosított / létrehozott fájlok:
- Újonnan megtanult fogalmak:
- Hibák és megoldásuk:
- Tesztek eredménye (`pytest -q`):
- Aktuális projektállapot:
- Következő munkamenet pontos feladata:
```

### Munkamenet 0 – 2026-12-15 – Projekt előkészítés
- Elvégzett feladatok: teljes dokumentációs csomag, mappastruktúra, alap konfiguráció létrehozása.
- Módosított / létrehozott fájlok: `README.md`, `.gitignore`, `docs/00–14*.md`, `config/config.example.yaml`, `requirements.txt`, `pyproject.toml`, mappák.
- Újonnan megtanult fogalmak: (tervezési fázis – a technológiai döntések indoklása a `00_FEASIBILITY_AND_TECH_STACK.md`-ben).
- Hibák és megoldásuk: nincs.
- Tesztek eredménye: nincs még kód.
- Aktuális projektállapot: 0.1.0 – előkészítés kész, fejlesztés 1. héten indul.
- Következő munkamenet pontos feladata: W1S1 (környezet + GitHub repo + első push).

### Munkamenet W1S1 – 2026-12-15 (időtartam: kb. 90 perc)
- Elvégzett feladatok: venv létrehozása, függőségek telepítése, Git repo inicializálása (`main` ág), GitHub repo létrehozása, első commit és push (`9770e98`, `2fb706d`).
- Módosított / létrehozott fájlok: `.gitignore` (2 új sor), `.git/`, `.venv/` (nem kerül a repóba), `docs/03_TASKS.md`, `docs/10_PROGRESS.md`.
- Újonnan megtanult fogalmak: virtuális környezet (venv), `git init`, `git add`, staging area, `.gitignore`, `main` ág, remote, push.
- Hibák és megoldásuk: `pip install` ERRNO2 – rossz mappából futtatva; megoldás: `.venv/Scripts/pip.exe`. A `git init` `master` ágat csinált → `git branch -m main`. A W1S1 napló először a sablon kódblokkjába került → átkerült a Munkamenet 0 bejegyzés alá.
- Tesztek eredménye (`pytest -q`): „no tests ran” (még nincs teszt – normális).
- Aktuális projektállapot: 0.1.0 – környezet és repo kész, W1S2 következik.
- Következő munkamenet pontos feladata: W1S2 – config betöltés, csomagváz, `python -m nexora` CLI.
