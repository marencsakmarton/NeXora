# 12 – Felhasználói kézikönyv (User Manual)

Ez a kézikönyv a NeXora alkalmazás használatát írja le. A program a fejlesztés 8 hete alatt készül el; az itt leírt funkciók a tervezett végleges (v1.0) működést mutatják. Az egyes funkciók a `docs/02_ROADMAP.md` szerinti hetekben válnak elérhetővé.

> **Fontos:** a NeXora csak saját vagy kifejezetten engedélyezett hálózaton használható.

---

## 1. Telepítés (rövid)

Részletes fejlesztői beállítás: `docs/08_DEVELOPMENT_GUIDE.md`.

```bash
git clone https://github.com/<felhasznalonev>/NeXora.git
cd NeXora
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
cp config/config.example.yaml config/config.yaml
```

---

## 2. Alapbeállítás (`config/config.yaml`)

A legfontosabb beállítások:

| Kulcs | Jelentés | Példa |
|---|---|---|
| `network.allowed_cidrs` | A figyelendő hálózat(ok). Csak saját/engedélyezett, legfeljebb /24. | `["192.168.1.0/24"]` |
| `network.allow_public` | Publikus tartomány engedélyezése (alapból `false`). | `false` |
| `network.max_hosts` | Vizsgálható címek maximuma. | `254` |
| `ping.count` | Egy mérésben elküldött ping csomagok száma. | `4` |
| `ping.timeout_sec` | Egy ping várakozási ideje másodpercben. | `1` |
| `ports.allowed_targets` | Azok az IP-k, amelyeken portellenőrzés futhat. | `["192.168.1.1", "192.168.1.42"]` |
| `ports.max_ports` | Egy portvizsgálat maximális portszáma. | `64` |
| `ports.default_range` | Alap porttartomány. | `"1-1024"` |
| `dns.server` | Használt névszerver (`null` = rendszer). | `null` / `"1.1.1.1"` |
| `dns.check_domains` | Rendszeresen ellenőrzött domainek. | `["example.com"]` |
| `monitor.interval_sec` | Monitorozás időköze másodpercben. | `60` |
| `alerts.offline_after_failures` | Ennyi sikertelen mérés után offline riasztás. | `2` |
| `alerts.high_latency_ms` | Magas válaszidő küszöb (ms). | `150` |
| `alerts.long_outage_min` | Hosszú kimaradás küszöb (perc). | `10` |
| `web.host` / `web.port` | A dashboard elérhetősége. Alapból csak helyi: `127.0.0.1:8000`. | `127.0.0.1`, `8000` |

A saját alhálózatot így találod meg:

```bash
ip -4 addr show | grep inet
ip route | grep default
```

---

## 3. A program indítása és a parancsok

Minden parancs a projekt gyökeréből, aktív venv-ben fut:

```bash
python -m nexora --version               # verzió
python -m nexora --help                  # összes parancs
```

| Parancs | Mit csinál |
|---|---|
| `python -m nexora discover` | Eszközök felderítése a konfigurált hálózaton. `--save` az adatbázisba is ment. |
| `python -m nexora ping <cím>` | Ping mérés: online/offline, RTT, packet loss. `--count N`. |
| `python -m nexora dns <domain>` | DNS feloldás, válaszidő, hiba. `--server IP`. |
| `python -m nexora ports <cím> --range 1-1024` | Korlátozott TCP portellenőrzés engedélyezett célon. |
| `python -m nexora db init` | Adatbázis létrehozása / ellenőrzése. |
| `python -m nexora monitor --once` | Egy monitorozási ciklus futtatása. |
| `python -m nexora monitor` | Folyamatos monitorozás (leállítás: `Ctrl+C`). |
| `python -m nexora alerts [--active]` | Riasztások listázása. |
| `python -m nexora report --kind daily` | Napi (vagy `weekly`) riport generálása. |
| `python -m nexora web` | Web szerver és dashboard indítása. |

---

## 4. Funkciók bemutatása

### 4.1. Eszközfelderítés
A `discover` parancs a konfigurált alhálózatot pingeli, majd az ARP táblából MAC-címet és reverse DNS-ből hostnevet gyűjt. Az eredmény az adatbázisba kerül. Az újonnan megjelenő eszköz „ismeretlen” jelölést és riasztást kap; a korábban ismert, de eltűnt eszköz offline állapotba kerül.

Az ismeretlen adatot a program nem találja ki: ha a MAC vagy hostnév nem deríthető ki, `—` vagy „ismeretlen” jelenik meg, az adatbázisban `NULL`.

### 4.2. Elérhetőség és teljesítmény (ping)
A `ping` mérés megadja, hogy az eszköz online-e, mekkora a válaszidő (min/avg/max, ms) és a csomagvesztés (%). A monitorozás ezt időközönként megismétli, és az eredményeket tárolja.

### 4.3. Portellenőrzés
Csak azokon a címeken, amelyek a `ports.allowed_targets` listán szerepelnek, és legfeljebb `max_ports` porton. Az ismert portokhoz szolgáltatásnevet rendel: 22 = ssh, 53 = dns, 80 = http, 443 = https, 445 = smb, 3389 = rdp stb.

Példa:

```bash
python -m nexora ports 192.168.1.10 --range 1-1024
```

### 4.4. DNS diagnosztika
Domain feloldás, válaszidő ms-ban, a használt névszerver. Sikertelen lekérdezés esetén a hiba kódja (pl. `NXDOMAIN`, `TIMEOUT`) és üzenete is megjelenik, és a monitorozás `dns_error` riasztást hoz létre.

### 4.5. Monitorozás
A `monitor` folyamat a beállított időközönként felderít és mér, ment az adatbázisba, állapotváltozást rögzít és riasztásokat értékel. A webes felülettől függetlenül fut; háttérben (pl. másik terminálban vagy systemd szolgáltatásként) hagyható.

### 4.6. Riasztások
A riasztásokat a `config.yaml` küszöbértékei szabályozzák:

| Riasztás | Mikor jön létre | Súlyosság |
|---|---|---|
| Eszköz offline | `offline_after_failures` egymás utáni sikertelen mérés | critical |
| Magas válaszidő | RTT > `high_latency_ms` | warning |
| Ismeretlen eszköz | Új eszköz jelenik meg | warning |
| DNS hiba | DNS lekérdezés sikertelen | warning |
| Hosszú kimaradás | Offline legalább `long_outage_min` percig | critical |

A küszöb módosítása a configban (majd a monitor újraindítása) vagy az API-n keresztül történik. Egy aktív riasztásból nem jön létre újabb ugyanarra az eszközre és típusra; a feltétel megszűnésekor a riasztás „megoldott” lesz.

### 4.7. Topológia
A dashboard topológia nézete csomópontokként mutatja az eszközöket (router, switch, kliens, szerver, egyéb). A kapcsolatok kétfélék:
- **Ismert (bizonyított):** pl. a fejlesztői gép és a router közötti közvetlen szomszédság, amelyet az ARP tábla igazol. Folytonos vonal.
- **Feltételezett:** nem bizonyított, csak valószínűsített kapcsolat. Szaggatott vonal, „feltételezett” jelöléssel és magyarázattal.

A program nem rajzol kapcsolatot két eszköz között pusztán azért, mert az IP-címük hasonló vagy azonos alhálózatban vannak.

### 4.8. Riportok
Napi és heti riport készíthető a dashboardról vagy a CLI-ből. A riport tartalmazza:
- eszközök állapotának összesítését,
- a kimaradások listáját,
- az átlagos válaszidőt eszközönként,
- a riasztások összesítését típus és súlyosság szerint.

Formátumok: **CSV** (Excelben nyitható) és **PDF** (táblázatokkal és grafikonnal). A generált fájlok a `reports/` mappába kerülnek.

---

## 5. A dashboard kezelése

Indítás után nyisd meg a böngészőt: **http://127.0.0.1:8000/**

A dashboard részei:

1. **Összesítő kártyák:** aktív eszközök, offline eszközök, aktív riasztások, átlagos válaszidő.
2. **Eszközlista:** IP-cím, MAC-cím (ha ismert), hostnév, állapot (online/offline), utolsó válaszidő, utolsó mérés ideje.
3. **Riasztások:** aktív riasztások súlyosság szerinti színezéssel, üzenettel és időponttal; visszaigazolás/megoldás lehetősége.
4. **Latency grafikon:** a kiválasztott eszköz válaszidejének alakulása (utolsó 24 óra).
5. **Topológia:** hálózati térkép az eszközökkel és a kapcsolatokkal.
6. **Riportok:** napi/heti riport készítése és letöltése (CSV/PDF).

A felület 30 másodpercenként frissül. Mobilon és széles kijelzőn is használható (reszponzív).

Tippek:
- Kattints egy eszközre a részleteiért és a grafikonjáért.
- Ha valami nem jelenik meg, ellenőrizd, hogy fut-e a monitor (van-e friss mérés) és a web szerver.
- A böngésző fejlesztői konzolja (F12) segít a hibakeresésben.

Az API közvetlenül is lekérdezhető és tesztelhető: **http://127.0.0.1:8000/docs** (FastAPI automatikus dokumentáció).

---

## 6. Beállítások módosítása

1. Nyisd meg a `config/config.yaml` fájlt.
2. Módosítsd a kívánt értéket (pl. `alerts.high_latency_ms: 100`).
3. Indítsd újra a monitort (a config induláskor olvasódik be).
4. Ellenőrizd a viselkedést (pl. a következő riasztás az új küszöb szerint keletkezik).

Ha a dashboardot másik gépről is el akarod érni a saját LAN-odon belül: `web.host: "0.0.0.0"` – csak megbízható hálózaton, és tudd, hogy a felületnek nincs bejelentkezése.

---

## 7. Riportok kezelése

- **Dashboardról:** „Riport készítése” → válaszd a napi vagy heti időszakot → töltsd le CSV vagy PDF formátumban.
- **CLI-ből:**
  ```bash
  python -m nexora report --kind daily
  python -m nexora report --kind weekly
  ```
- A fájlok a `reports/nexora_daily_ÉÉÉÉ-HH-NN.csv` / `.pdf` és `reports/nexora_weekly_ÉÉÉÉ-Www.csv` / `.pdf` formában keletkeznek.
- A `reports` tábla nyilvántartja a generált riportokat; az API-n keresztül is letölthetők.

---

## 8. Gyakori hibák és megoldások

| Hiba / tünet | Ok | Megoldás |
|---|---|---|
| `ModuleNotFoundError: nexora` | A venv nincs aktiválva, vagy a csomag nincs telepítve. | `source .venv/bin/activate`, majd `pip install -e .` |
| `python: command not found` | Nincs telepítve a Python. | `sudo pacman -S python` |
| A ping mindig offline | Rossz cél, tűzfal, vagy a `ping` parancs nem működik. | `ping -c 1 127.0.0.1` kézzel; ellenőrizd a célt és az `iputils` csomagot. |
| A felderítés nem talál eszközt | Rossz alhálózat a configban. | `ip -4 addr show`, `ip route`; írd be a helyes `/24`-et. |
| „A hálózat nem engedélyezett” hiba | Publikus vagy túl nagy tartomány. | Csak privát, legfeljebb /24 tartományt adj meg. |
| A portvizsgálat megtagadva | A cél nincs az `allowed_targets`-ban. | Add hozzá a tesztelni kívánt saját IP-t. |
| Minden port zárt | Nincs nyitott szolgáltatás vagy tűzfal. | Tesztelj `python -m http.server 8000`-rel; nézd meg a 8000-es portot. |
| A dashboard üres / nem tölt be | A web szerver nem fut, vagy az API hibát ad. | Indítsd a `python -m nexora web` parancsot; F12 → Network/Console. |
| Nincs új adat a dashboardon | A monitor nem fut. | Indítsd a `python -m nexora monitor` folyamatot (vagy `--once` teszt). |
| DNS NXDOMAIN | A domain nem létezik. | Ellenőrizd a helyesírást; tesztelj `example.com`-mal. |
| DNS timeout | A megadott névszerver nem elérhető. | Hagyd `dns.server: null` értéken, vagy adj meg elérhető szervert. |
| „database is locked” | Két író folyamat egyszerre. | Csak egy monitor fusson; a web csak olvas. |
| Config hiba induláskor | Rossz YAML behúzás vagy hiányzó fájl. | Ellenőrizd a fájl nevét és a behúzást (szóköz, nem tab). |
| A PDF-ben hiányosak az ékezetek | Betűtípus-probléma. | Használj DejaVu Sans betűtípust (a fejlesztés során beállítva). |
| `sqlite3: command not found` | Nincs sqlite CLI. | `sudo pacman -S sqlite` |
| Nem tudom feltölteni a kódot (`git push`) | Rossz remote vagy jogosultság. | `docs/14_GITHUB_GUIDE.md` hibakeresés fejezet. |

---

## 9. Adatkezelés és biztonság a használat során

- Az adatbázis (`data/nexora.db`) csak a saját gépeden van; biztonsági mentéshez másold le a fájlt (a monitor állása mellett).
- A naplófájl (`logs/nexora.log`) a hibakeresést segíti; tartalmazhat IP-címeket – ne oszd meg nyilvánosan.
- A riportok és a naplók nem kerülnek a Git repóba.
- A dashboard alapból csak a saját gépről (`127.0.0.1`) érhető el.
- Csak saját vagy engedélyezett hálózaton használd a felderítést és a portellenőrzést.
