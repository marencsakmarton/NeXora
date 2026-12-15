# 11 – Hálózati tesztelési útmutató (Network Testing)

> **Biztonsági és jogi figyelmeztetés:** a NeXora csak olyan hálózaton használható, amely a tiéd, vagy amelyre kifejezett engedélyed van. Iskolai vagy nyilvános hálózaton (Wi-Fi) tilos más eszközök felderítése és portellenőrzése, kivéve ha az iskola írásban engedélyezte és a saját tesztlaborodról van szó. Otthoni hálózaton a saját router és a saját eszközeid a cél.

---

## 1. Tesztelési hálózat kialakítása

### 1.1. Ajánlott tesztlabor (otthoni, minimális)

| Eszköz | Szerep | Hogyan biztosítod |
|---|---|---|
| Fejlesztői gép (Arch Linux) | NeXora futtatása | Ez a fő gép |
| Otthoni router | Gateway, DHCP | A meglévő router (nem kell beállítani) |
| Második gép / laptop / telefon | Kliens eszközök | Csatlakozik a Wi-Fi-re |
| Opcionális: virtuális gép vagy régi gép | Szerver tesztcél | SSH/HTTP teszt szolgáltatással |

A tesztlabor a saját otthoni LAN. A fejlesztéshez elég a fejlesztői gép + router; a többi eszköz a felderítés valósághűbb tesztelését segíti.

### 1.2. A saját hálózat azonosítása

```bash
ip -4 addr show | grep inet       # pl. inet 192.168.1.42/24
ip route | grep default           # pl. default via 192.168.1.1
```

Ebből:
- a saját IP: `192.168.1.42`
- az alhálózat (CIDR): `192.168.1.0/24`
- a gateway (router): `192.168.1.1`

Ezeket írd be a `config/config.yaml`-ba:
```yaml
network:
  allowed_cidrs: ["192.168.1.0/24"]
ports:
  allowed_targets: ["192.168.1.42", "192.168.1.1"]   # csak amit tesztelhetsz!
```

### 1.3. Elkülönített labor (opcionális, iskolai/otthoni haladó)

Ha nem akarod a saját hálózatod használni, készíthetsz izolált labort:
- egy régi router külön SSID-vel vagy kábeles kis switch-csel,
- benne a fejlesztői gép és 1–2 teszteszköz,
- a labor alhálózata pl. `192.168.50.0/24` (a router DHCP-je adja).

Így minden pásztázás csak a laboron belül történik.

---

## 2. Tesztelhető eszközök

| Eszköz | Mire használható tesztben | Megjegyzés |
|---|---|---|
| Saját gép (`127.0.0.1` és saját LAN IP) | ping, portellenőrzés, DNS | Mindig engedélyezett |
| Router (gateway IP) | ping, latency, topológia (gateway), portellenőrzés csak ha engedélyezett | MAC az ARP-ból |
| Második saját gép / laptop | ping, latency, hostnév, portellenőrzés (saját szolgáltatással) | Pl. `python -m http.server 8000` |
| Telefon (saját) | ping, online/offline, új eszköz teszt | Lehet, hogy nem válaszol pingre (Wi-Fi power saving) – ez normális, offline-nak látszhat |
| Nem létező cím (`192.0.2.1`, `192.0.2.50`) | offline / packet loss teszt | Dokumentációs (RFC 5737) cím, nem valódi eszköz |
| Nem létező domain (`nonexistent.invalid`) | DNS hiba teszt | `.invalid` soha nem létezik |

**Ne tesztelj** idegen eszközt, szomszéd routerét, nyilvános Wi-Fi-t, iskolai hálózatot engedély nélkül.

---

## 3. Tesztelési forgatókönyvek

Minden forgatókönyvnél írd le a `docs/10_PROGRESS.md` munkamenet-naplójába az eredményt.

### TS-01 – Konfiguráció és validáció
- **Cél:** a rossz config elutasítása.
- **Lépések:**
  1. `allowed_cidrs: ["8.8.8.0/24"]` (publikus) → futtasd a `discover`-t → **elvárt:** elutasítás.
  2. `allowed_cidrs: ["10.0.0.0/8"]` → **elvárt:** elutasítás méretkorlát miatt.
  3. `allowed_cidrs: ["192.168.1.0/33"]` → **elvárt:** validációs hiba.
  4. Visszaállítod a saját `/24`-et → **elvárt:** elfogadva.

### TS-02 – Eszközfelderítés
- **Cél:** a labor eszközeinek megtalálása.
- **Lépések:** `python -m nexora discover --json`
- **Elvárt:** a saját gép, a router és a bekapcsolt saját eszközök megjelennek; MAC az ARP-ból, ahol elérhető; ismeretlen adat `null`.
- **Ellenőrzés:** `ip neigh` összevetése; `sqlite3 data/nexora.db "SELECT ip, mac, hostname FROM devices;"`.

### TS-03 – Ping és latency
- **Lépések:**
  1. `python -m nexora ping 127.0.0.1` → **elvárt:** online, 0% loss, RTT < 1 ms.
  2. `python -m nexora ping <router-ip>` → **elvárt:** online, RTT néhány ms.
  3. `python -m nexora ping 192.0.2.1` → **elvárt:** offline, 100% loss, timeout, nincs összeomlás.

### TS-04 – Packet loss szimulálása
- **Cél:** részleges veszteség kezelése.
- **Lépések:** ping sok csomaggal egy gyenge Wi-Fi-s saját eszközre (`--count 20`), vagy állítsd a timeoutot nagyon rövidre (`timeout_sec: 0.2`, `ping -W` érték) → **elvárt:** 0 és 100 közötti loss % helyes megjelenítése. (Valódi részleges veszteséget nehéz garantálni; elfogadható, ha a teszteset 0% és 100% esetet fedi, a részlegeset unit teszt mockolja.)

### TS-05 – DNS diagnosztika
- **Lépések:**
  1. `python -m nexora dns example.com` → **elvárt:** IP-cím(ek), válaszidő ms.
  2. `python -m nexora dns nonexistent.invalid` → **elvárt:** NXDOMAIN hiba, naplózva.
  3. `python -m nexora dns example.com --server 192.0.2.1` → **elvárt:** timeout, hibaüzenet, nem összeomlás.

### TS-06 – Portellenőrzés
- **Lépések:**
  1. Indíts lokális szolgáltatást: `python -m http.server 8000` (másik terminálban).
  2. `python -m nexora ports 127.0.0.1 --range 7980-8020` (ha a 127.0.0.1 engedélyezett cél) → **elvárt:** 8000 open, `http` service.
  3. `python -m nexora ports <nem-engedelyezett-ip>` → **elvárt:** megtagadva, magyarázó üzenet.
  4. `python -m nexora ports 127.0.0.1 --range 1-65535` → **elvárt:** legfeljebb a konfigurált `max_ports` (pl. 64) port vizsgálva.

### TS-07 – Monitorozás és állapotváltozás
- **Lépések:**
  1. `python -m nexora monitor --once` → mérés az adatbázisban.
  2. Egy ismert eszközt kikapcsolsz (vagy nem létező címet veszel fel), majd 2× `--once` → **elvárt:** `offline` állapot, `status_changes` bejegyzés, esemény.
  3. Visszakapcsolod → `--once` → **elvárt:** `online`, újabb állapotváltozás.

### TS-08 – Riasztások
- **Lépések:**
  1. Offline eszköz 2 sikertelen mérés után → **elvárt:** `offline` riasztás (critical).
  2. `alerts.high_latency_ms: 1` beállítása a configban → `--once` → **elvárt:** `high_latency` riasztás a normálisan válaszoló eszközre is (majd állítsd vissza az értéket).
  3. Új eszköz (pl. egy új telefon csatlakozik) felderítése → **elvárt:** `new_device` riasztás.
  4. Nem létező domain a `dns.check_domains` listában → **elvárt:** `dns_error` riasztás.
  5. `alerts.long_outage_min: 1` és offline eszköz 1 percnél tovább → **elvárt:** `long_outage` riasztás.
  6. Ismételt `--once` futás → **elvárt:** nincs duplikált aktív riasztás.

### TS-09 – Dashboard
- **Lépések:** `python -m nexora web`, böngésző: `http://127.0.0.1:8000/`
- **Elvárt:** aktív/offline szám, eszközlista IP/MAC/hostnév/státusz/latency, riasztáslista, grafikon, topológia; 360 px és 1400 px szélességen is használható; 30 mp-enként frissül.
- **Hibaág:** állítsd le a szervert/API-t → a felület hibaüzenetet mutat, nem fagy.

### TS-10 – Topológia
- **Elvárt:** eszközök csomópontként, kategória-jelöléssel; az ismert (bizonyított) kapcsolat folytonos, a feltételezett szaggatott és feliratozott; nincs két azonos alhálózatú, de kapcsolat nélküli eszköz közötti hamis él.

### TS-11 – Riportok
- **Lépések:**
  1. Néhány napnyi (vagy mesterségesen beszúrt) adattal: `python -m nexora report --kind daily` és `--kind weekly`.
  2. Letöltés a dashboardról (CSV és PDF).
- **Elvárt:** minden előírt szekció (eszközállapot, kimaradások, átlag RTT, riasztások) benne van; a CSV Excelben nyílik; a PDF olvasható, ékezetek helyesek.

---

## 4. Szimulált hálózati hibák

| Hiba | Hogyan szimulálod | Mit kell látni |
|---|---|---|
| Eszköz offline | Kikapcsolod a saját eszközt / repülőgép mód | offline állapot, riasztás, `status_changes` |
| Hosszú kimaradás | Egy nem létező címet (`192.0.2.50`) felveszel ismert eszközként, vársz `long_outage_min` percet | `long_outage` riasztás |
| Magas latency | `high_latency_ms` nagyon alacsonyra állítása (1 ms) | `high_latency` riasztás |
| Részleges packet loss | Rövid timeout + gyenge kapcsolat, vagy unit teszt mock | loss % megjelenítése |
| DNS hiba | `dns.check_domains`-be `nonexistent.invalid` | `dns_error` riasztás, esemény |
| DNS szerver elérhetetlen | `dns.server: 192.0.2.1` | DNS timeout hiba, naplózás |
| Új eszköz | Új telefon/laptop csatlakozik a saját Wi-Fi-re (vagy unit/integrációs teszt mock) | `new_device` riasztás |
| Adatbázis hiányzik | `data/nexora.db` törlése (másolat után) | `db init` újra létrehozza, a program nem omlik össze |
| Web API leáll | Szerver leállítása | dashboard hibaüzenet, nem összeomlás |

---

## 5. Biztonságos tesztelési környezet

- Csak **saját** vagy **írásban engedélyezett** hálózat. Kétség esetén ne futtass pásztázást.
- A célhálózat a configban **explicit** legyen; a program alapból elutasítja a publikus tartományt és a túl nagy tartományt.
- Portellenőrzés csak a `ports.allowed_targets` listán szereplő címekre.
- Kezdd kis terheléssel: rövid ping sweep, kis porttartomány, ne futtass párhuzamosan sok scan-t.
- A web szerver alapból `127.0.0.1`-re figyel; ne nyisd meg a nyilvános internet felé.
- Naplózd a hálózati műveleteket (`logs/nexora.log`); ez a hibakeresést és az elszámoltathatóságot is segíti.
- A tesztlabor adatait (IP, MAC, hostnév) ne tedd nyilvános GitHub repóba: a képernyőképeken takard ki vagy tesztlab adatokat használj.
- Ne tárolj érzékeny adatot (jelszó, tartalom) az adatbázisban.
- Ha idegen hálózaton végeznél bármilyen mérést, előbb kérj engedélyt – a jogosulatlan hálózatfelderítés sok országban (így Magyarországon is) jogi következményekkel járhat.

---

## 6. Tesztelési parancsok gyűjteménye

```bash
# Hálózati alapok
ip -4 addr show
ip route
ip neigh
ping -c 4 <cél>

# NeXora parancsok
python -m nexora discover --json
python -m nexora ping 127.0.0.1
python -m nexora ping 192.0.2.1
python -m nexora dns example.com
python -m nexora dns nonexistent.invalid
python -m nexora ports 127.0.0.1 --range 7980-8020
python -m nexora db init
python -m nexora monitor --once
python -m nexora report --kind daily
python -m nexora web

# Lokális teszt HTTP szerver (portellenőrzéshez)
python -m http.server 8000

# Adatbázis ellenőrzés
sqlite3 data/nexora.db ".tables"
sqlite3 data/nexora.db "SELECT ip, mac, hostname, status FROM devices;"
sqlite3 data/nexora.db "SELECT type, severity, status, created_at FROM alerts ORDER BY id DESC LIMIT 10;"
sqlite3 data/nexora.db "SELECT COUNT(*) FROM measurements;"

# Tesztek
pytest -q

# Napló
tail -f logs/nexora.log
```
