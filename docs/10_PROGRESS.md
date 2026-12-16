# 10 – Haladáskövetés (Progress)

> Ezt a fájlt **minden munkamenet végén** frissíteni kell. Új beszélgetés elején innen lehet folytatni.

## Aktuális állapot

| Mező | Érték |
|---|---|
| Dátum | 2026-12-16 |
| Verzió | 0.1.0 (előkészítés + W1S1–W1S2) |
| Aktuális hét | 1. hét – Projektindítás és fejlesztői környezet |
| Aktuális mérföldkő | M1 – Repo + környezet + első ping prototípus (folyamatban) |
| Következő munkamenet | **W1S3** – Első ping prototípus és hálózati alapok |
| Tesztek állapota | Nincs még teszt (a pytest beállítva, tesztfájl még nincs) |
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
- [x] W1S2 – Config betöltés, csomagváz, `python -m nexora` CLI (2026-12-16)

## Folyamatban lévő feladatok

- Nincs. (A következő lépés a W1S3 munkamenet.)

## Hátralévő feladatok (összefoglaló)

- 1. hét: W1S3 → M1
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

**W1S3 – Első ping prototípus és hálózati alapok (45 perc)**

1. Kézzel: `ping -c 1 -W 1 127.0.0.1` és `ping -c 1 -W 1 1.1.1.1` – a kimenet megfigyelése.
2. `src/nexora/diagnostics/__init__.py`.
3. `src/nexora/diagnostics/ping.py`: `PingResult` dataclass (`target`, `success`, `rtt_ms`, `packet_loss_pct`, `error`) és `ping_host(target, count, timeout)` függvény; platformfüggő paraméterek (Linux `-c`, `-W`; Windows `-n`, `-w`).
4. `python -m nexora ping <cím>` alparancs bekötése a `src/nexora/__main__.py`-ba.
5. Ellenőrzés: `127.0.0.1` → online és RTT; `192.0.2.1` → `success=False`, hibaüzenet, a program nem áll le.

Elfogadási kritérium: a `ping_host` mindkét esetben gyorsan (≤ 3 s) visszatér értelmes eredménnyel; a kód a `docs/08_DEVELOPMENT_GUIDE.md` stílusát követi.
Részletek: `docs/02_ROADMAP.md` → W1S3.

## Munkamenet-napló
Minden munkamenet végén másolható sablon:

```markdown
### Munkamenet W?S? – ÉÉÉÉ-HH-NN (időtartam: __ perc)
- Elvégzett feladatok:
- Módosított / létrehozott fájlok:
- Újonnan megtanult fogalmak:
- Hibák és megoldásuk:
- Tesztek eredménye (`pytest -q`):
- Aktuális projektállapot:
- Következő munkamenet pontos feladata:
  
```

```markdown
### Munkamenet W1S1 – 2026-12-15 (időtartam: 90 perc)
- Elvégzett feladatok:
	  venv létrehozása
	  függőségek telepítése
	  Git repo inicializálása (main ág)
	  Github repo létrehozása
	  első commit és push
- Módosított / létrehozott fájlok:
	  .gitignore (2 új sor)
	  .git/.
	  .venv/ (nem kerül a repóba)
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
	  virtuális környezet (venv)
	  git init
	  git add
	  staging area
	  .gitignore
	  main ág
	  remote
	  push
- Hibák és megoldásuk:
	pip install ERRNO2 - rossz mappából futtatva;
		megoldás: .venv/Scripts/pip.exe
	git init master ágat csinált
		megoldás: git branch -m main
- Tesztek eredménye (`pytest -q`):
	  "no tests ran"
- Aktuális projektállapot:
	  0.1.0
- Következő munkamenet pontos feladata:
	  W1S2 - config betöltés
	  csomagváz
	  python -m nexora CLI
```

```markdown
### Munkamenet W?S? – ÉÉÉÉ-HH-NN (időtartam: __ perc)
- Elvégzett feladatok:
	  PyYAML felvétele
	  config/config.yaml létrehozva helyben a példából
	  src/nexora/__init__.py (__version__ = "0.1.0")
	  config.py (ConfigError, DEFAULT_CONFIG_PATH, load_config, validáció)
	  __main__.py (CLI: --version, --config, magyar hiba CongigError esetén)
	  src/nexora/ csomagvázak, mappák
- Módosított / létrehozott fájlok:
	  src/nexora/__init__.py
	  src/nexora/config.py
	  src/nexora/__main__.py
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
	  config/config.yaml (helyi, gitignore védi)
- Újonnan megtanult fogalmak:
	  YAML betöltés (yaml.safe_load)
	  argparse opciók
	  python -m
	  belépési pont (__main__.py)
	  saját kivétel (ConfigError)
	  modulszintű import
- Hibák és megoldásuk:
	  No module named nexora.__main__
		  megoldás: __main__.py pótolva
		ImportError: cannot import name 'any' from 'typing'
			megoldás: from typing import any javítva from typing import Any-ra
		git commit után >
			megoldás: idézőjel nem volt bezárva
- Tesztek eredménye (`pytest -q`):
	  Nincs még teszt.
- Aktuális projektállapot:
	  0.1.0 - W1S2 kész W1S2 következik
- Következő munkamenet pontos feladata:
	W1S3 - ping prototípus.
	EOF
	git add docs/10_PROGRESS.md  
```