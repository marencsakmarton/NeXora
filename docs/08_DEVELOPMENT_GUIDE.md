# 08 – Fejlesztői útmutató (Development Guide)

Ez a dokumentum lépésről lépésre leírja, hogyan állítsd be a NeXora fejlesztői környezetét **Arch Linuxon** (és röviden Windowson is), hogyan használd a Git-et, és milyen kódolási szabályokat kövess.

---

## 1. Szükséges programok (Arch Linux)

Telepítés:

```bash
sudo pacman -S --needed python python-pip git iputils iproute2 base-devel
```

| Csomag | Miért kell |
|---|---|
| `python` | Python 3.12+ értelmező |
| `python-pip` | Csomagtelepítés (venv-en belül is) |
| `git` | Verziókezelés |
| `iputils` | `ping` parancs (ICMP méréshez) |
| `iproute2` | `ip neigh` (ARP tábla olvasásához) |
| `base-devel` | Alap fejlesztői eszközök (szükség esetén) |

Ellenőrzés:

```bash
python --version        # Python 3.12.x vagy újabb
pip --version
git --version
ping -c 1 127.0.0.1     # működik-e a ping
ip neigh                # elérhető-e az ARP tábla parancs
```

Ha `ping` jogosultsági hibát ad, ellenőrizd a `ping` fájl képességeit:

```bash
getcap /usr/bin/ping    # elvárt: cap_net_raw=ep vagy hasonló
```

Az Arch `iputils` csomagjában ez alapból be van állítva. Ha nem, `sudo pacman -S iputils` újratelepítés vagy `sudo setcap cap_net_raw+ep /usr/bin/ping` segít.

### Windows fejlesztői gépen (opcionális)

- Telepítsd a Python 3.12+-t (python.org, „Add Python to PATH”).
- Telepítsd a Git for Windowst.
- A `ping` és `arp -a` a rendszerből elérhető; a `platform_utils.py` választja ki a megfelelő kapcsolókat.
- A fejlesztés elsődleges célja továbbra is Linux; Windows alatt csak alapfunkciók tesztelése javasolt.

---

## 2. Projekt letöltése

Ha még nincs helyi példány (vagy csak dokumentációs mappa van):

```bash
cd ~/projects            # vagy a választott hely
git clone https://github.com/<felhasznalonev>/NeXora.git
cd NeXora
```

Ha már megvan a helyi mappa (dokumentumokkal), ott inicializáljuk a repót (`docs/14_GITHUB_GUIDE.md` szerint).

---

## 3. Python virtuális környezet (venv)

Miért: a projekt függőségei ne keveredjenek a rendszer Python csomagjaival.

```bash
cd NeXora
python -m venv .venv
source .venv/bin/activate
```

A parancssor elején megjelenik: `(.venv)`. Kilépés: `deactivate`.

Frissítsd a pip-et és telepítsd a függőségeket:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

Mit jelent a `pip install -e .`? A `src/nexora` csomagot „szerkeszthető” (editable) módban telepíti, így a `python -m nexora` mindenhonnan működik a venv-ben, és a kódmódosítás azonnal érvényes.

> **Fontos:** minden új terminál ablakban előbb aktiváld a venv-et: `source .venv/bin/activate`

---

## 4. Függőségek

A `requirements.txt` tervezett tartalma:

```text
fastapi
uvicorn[standard]
pydantic
PyYAML
dnspython
reportlab
matplotlib
pytest
pytest-asyncio
httpx
```

Hasznos parancsok:

```bash
pip list                    # telepített csomagok
pip freeze > requirements-lock.txt   # pontos verziók (opcionális)
pip install <csomag>        # új csomag
```

Ha új csomagot adsz hozzá, írd be a `requirements.txt`-be is, és commitold.

---

## 5. Konfiguráció

```bash
cp config/config.example.yaml config/config.yaml
```

Szerkeszd a `config/config.yaml`-t:
- `network.allowed_cidrs`: a **saját** teszt alhálózatod (pl. `192.168.1.0/24`). A helyes értéket így találod meg:

```bash
ip -4 addr show | grep inet
ip route | grep default
```

  Példa: `inet 192.168.1.42/24` → az alhálózat `192.168.1.0/24`.
- `ports.allowed_targets`: csak azt az IP-t írd be, amelyet vizsgálhatsz (pl. a saját géped vagy a tesztlab eszköze).
- `web.host`: alapból `127.0.0.1` (csak helyi elérés). Csak akkor változtasd `0.0.0.0`-ra, ha a saját LAN-odban másik gépről is el akarod érni – ezt csak megbízható hálózaton tedd.

A `config/config.yaml` **nincs a gitben** (`.gitignore`), a `config/config.example.yaml` igen. Titkot (jelszó, token) soha ne írj a példakonfigba.

---

## 6. A projekt elindítása (tervezett parancsok a fejlesztés során)

```bash
python -m nexora --version              # verzió
python -m nexora --help                 # parancsok listája
python -m nexora discover               # eszközfelderítés
python -m nexora discover --json        # JSON kimenet
python -m nexora ping 127.0.0.1         # ping mérés
python -m nexora dns example.com        # DNS diagnosztika
python -m nexora ports 127.0.0.1        # portellenőrzés (engedélyezett cél)
python -m nexora db init                # adatbázis létrehozása
python -m nexora monitor --once         # egy monitor ciklus
python -m nexora monitor                # folyamatos monitorozás (Ctrl+C leállítja)
python -m nexora report --kind daily    # napi riport generálása
python -m nexora web                    # web szerver: http://127.0.0.1:8000
```

Az egyes parancsok a megfelelő hét munkamenetében készülnek el (`docs/02_ROADMAP.md`).

---

## 7. Git használata – mindennapi munkafolyamat

```bash
git status                              # mi változott?
git diff                                # milyen változás van?
git add <fájl>                          # egy fájl hozzáadása
git add .                               # minden változás (ellenőrizd, mi kerül be!)
git commit -m "feat(ping): add RTT parsing"   # commit
git push                                # feltöltés a GitHubra
git log --oneline                       # előzmények
```

Ajánlott munkamenet-vége rutin:
1. `pytest -q` – tesztek zöldek.
2. `git status` – nincs véletlen fájl (DB, napló, `.venv`).
3. `git add` + `git commit` értelmes üzenettel.
4. `git push`.
5. `docs/10_PROGRESS.md` és `docs/03_TASKS.md` frissítése (ez is kerüljön a commitba).

Részletes Git/GitHub tananyag: `docs/14_GITHUB_GUIDE.md`.

### Commit üzenet ajánlás (Conventional Commits)

`típus(részleg): rövid leírás`

| Típus | Mikor |
|---|---|
| `feat` | új funkció |
| `fix` | hibajavítás |
| `docs` | dokumentáció |
| `test` | teszt |
| `refactor` | átalakítás viselkedésváltozás nélkül |
| `chore` | környezet, függőség, beállítás |

Példák: `feat(discovery): ping sweep with concurrency`, `fix(alerts): avoid duplicate active alert`, `docs(progress): update week 3 status`.

---

## 8. Kódolási szabályok

1. **Nyelv:** minden azonosító (változó, függvény, osztály) **angol**; a felhasználónak szóló üzenetek és a dokumentáció **magyar**.
2. **Stílus:** PEP 8 szemlélet; 4 szóköz behúzás; max. ~100 karakteres sorok.
3. **Típusjelölések:** minden függvény paramétere és visszatérési értéke típusjelölt (`def ping_host(target: str, count: int = 4) -> PingResult:`).
4. **Docstring:** minden publikus függvényre/osztályra rövid docstring: mit csinál, mit ad vissza, mit dobhat.
5. **Névhasználat:** `snake_case` függvény/változó, `PascalCase` osztály, `UPPER_CASE` konstans.
6. **OOP:** az adatok dataclass objektumok; a repository-k osztályok vagy modulszintű függvények egységes stílusban.
7. **Hibakezelés:** csak konkrét kivételt kapj el (`except (subprocess.TimeoutExpired, OSError)`), soha ne üres `except:`-et. Hibát ne nyelj el csendben: naplózz vagy add tovább.
8. **SQL:** mindig paraméterezett (`cursor.execute("... WHERE ip = ?", (ip,))`), soha ne fűzz be értéket stringbe.
9. **Külső parancs:** `subprocess.run([...], capture_output=True, text=True, timeout=...)` listával, `shell=True` nélkül.
10. **Naplózás:** `logging.getLogger(__name__)`, `print` csak CLI kimenethez.
11. **Ne legyen titok a kódban:** kulcsok, jelszavak helye a konfiguráció (`config.yaml` vagy környezeti változó), ami gitignore-olt.
12. **Függőség:** új külső könyvtár csak indokolással és a `docs/00_FEASIBILITY_AND_TECH_STACK.md` frissítésével.
13. **HTML/JS:** felhasználói adatot mindig `textContent`-tel írj a DOM-ba (`innerHTML` csak saját, statikus sablonhoz).
14. **Kis commitok:** egy commit egy logikai változtatás.

Példa függvény stílusára:

```python
from dataclasses import dataclass


@dataclass
class PingResult:
    """Egy ping mérés eredménye."""
    target: str
    success: bool
    rtt_ms: float | None = None
    packet_loss_pct: float = 100.0
    error: str | None = None


def ping_host(target: str, count: int = 4, timeout_sec: int = 1) -> PingResult:
    """ICMP ping futtatása a rendszer ping parancsával.

    Visszaad: PingResult.
    Hálózati hiba vagy timeout esetén success=False, nem dob kivételt.
    """
    ...
```

---

## 9. Tesztelés futtatása

```bash
pytest -q                                   # minden teszt
pytest tests/unit -q                        # csak unit
pytest tests/unit/test_ping.py -q           # egy fájl
pytest -q -k "alert"                        # név szerinti szűrés
pytest -q -x                                # első hiba után megáll (hibakereséshez)
pytest -q -s                                # print kimenet megjelenítése
```

A tesztterv: `docs/07_TEST_PLAN.md`.

---

## 10. Hibakeresés (debug)

| Tünet | Mit ellenőrizz? |
|---|---|
| `ModuleNotFoundError: nexora` | Aktiváld a venv-et, és futtasd `pip install -e .`-t a projekt gyökeréből. |
| `python: command not found` | Telepítsd a `python` csomagot (`sudo pacman -S python`). |
| `ping` megtagadva / nem működik | `getcap /usr/bin/ping`, `ping -c 1 127.0.0.1`. |
| `ip neigh` üres | Előbb pingeld meg a cél eszközt (a ping tölti fel az ARP táblát). |
| Config hiba induláskor | A hibaüzenet mutatja a fájlt és a kulcsot; ellenőrizd a YAML behúzását (szóköz, nem tab). |
| Port nem nyílik / minden zárt | Rossz IP vagy tűzfal; a `python -m http.server 8000` lokális teszt segít. |
| `pytest` nem találja a csomagot | `pip install -e .` a venv-ben; fusson a projekt gyökeréből. |
| Adatbázis „locked” | A monitor és a web egyszerre ír? A web csak olvas; ellenőrizd, hogy nincs-e két monitor folyamat. |
| `sqlite3` parancs nincs | `sudo pacman -S sqlite` vagy használj `python -c` szkriptet. |
| A dashboard üres | Nyisd meg a böngésző fejlesztői konzolját (F12 → Console, Network); az API válaszát nézd `/api/summary` alatt. |

Hibakeresési ötletek:
- Futtasd a CLI parancsot `--verbose` kapcsolóval (ha elkészül) vagy nézd a `logs/nexora.log` fájlt.
- Használj `breakpoint()`-ot vagy `print`-et ideiglenesen (ne maradjon a commitban).
- Ellenőrizd az adatbázis tartalmát: `sqlite3 data/nexora.db "SELECT * FROM devices;"`.
- A hálózati réteget kézzel is teszteld: `ping`, `ip neigh`, `dig`/`nslookup`.

---

## 11. Hasznos fejlesztői szokások

- Munka előtt: `git pull` (ha több gépen dolgozol), venv aktiválás.
- Munka végén: `pytest -q`, `git status`, commit + push, `docs/10_PROGRESS.md` frissítés.
- Minden munkamenet elején: olvasd el a `docs/10_PROGRESS.md` „Következő munkamenet” részét.
- Ne dolgozz egyszerre két nagy feladaton; fejezd be az aktuális elfogadási kritériumot.
- Biztonsági emlékeztető: csak saját/engedélyezett hálózaton futtass pásztázást és portellenőrzést.
