# 14 – Git és GitHub útmutató lépésről lépésre

Ez a tananyag feltételezi, hogy **még soha nem használtál Git-et vagy GitHubot**. Minden feladatnál megkapod a 8 kérdést:

1. Mit kell csinálnom?
2. Miért szükséges?
3. Hol kell kattintanom?
4. Milyen menüpontot kell megnyitnom?
5. Mit kell beírnom?
6. Milyen terminálparancsot kell futtatnom?
7. Milyen eredményt kell látnom?
8. Hogyan ellenőrizhetem a sikert?

Ahol lehet, webes alternatívát is adunk.

---

## 0. Alapfogalmak egyszerűen

- **Git:** program a gépeden, amely megjegyzi a fájlok változásait (verziókezelés).
- **GitHub:** weboldal, ahol a Git repódat tárolhatod és megoszthatod (portfólió).
- **Repository (repó):** a projekt mappája + a teljes változástörténet.
- **Commit:** egy „pillanatkép” a fájlokról egy rövid magyarázattal (commit üzenet).
- **Branch (ág):** önálló fejlesztési vonal. Az alapág neve `main`. Egyedül dolgozva elég a `main`, de a fogalmat tanuld meg.
- **Working tree (munkakönyvtár):** a fájlok jelenlegi állapota a gépeden.
- **Staging area (előkészítő terület):** azok a változások, amelyeket a következő commitba beveszel (`git add`).
- **Remote (távoli repó):** a GitHubon lévő másolat, alapból `origin` néven.
- **Push:** a helyi commitok feltöltése a GitHubra.
- **Pull:** a GitHubon lévő (mások által / weben) változások letöltése.
- **Clone:** egy meglévő GitHub repó lemásolása a gépre.
- **.gitignore:** lista azokról a fájlokról/mappákról, amelyeket a Git **nem** követ (pl. `.venv`, adatbázis, napló, titkok).
- **README.md:** a repó főoldalán megjelenő leírás (Markdown formátum).

```mermaid
flowchart LR
    A[Munkakönyvtár\nmódosított fájlok] -->|git add| B[Staging area\nelőkészítve]
    B -->|git commit| C[Helyi repó\ncommit történet]
    C -->|git push| D[GitHub remote\norigin/main]
    D -->|git pull| C
```

---

## 1. Feladat: Git telepítése és alapbeállítása

**1. Mit kell csinálnom?** Telepíteni a Git-et és beállítani a nevedet, e-mail címedet.
**2. Miért kellene?** A commitokhoz tartozik egy szerző (név + e-mail); a GitHub ezt jeleníti meg. Az ág neve legyen `main`, mint a GitHubon.
**3. Hol kattintanom?** Nem kell kattintani, terminálban csinálod.
**4. Menüpont?** Nincs.
**5. Mit kell beírnom?** A saját nevedet és azt az e-mailt, amivel a GitHub-fiókod készült.
**6. Terminálparancsok:**
```bash
sudo pacman -S --needed git
git --version
git config --global user.name "Teljes Neved"
git config --global user.email "sajat.email@example.com"
git config --global init.defaultBranch main
```
**7. Mit kell látnom?** A `git --version` kiírja pl.: `git version 2.47.0`.
**8. Ellenőrzés:**
```bash
git config --global --list
```
Látszik a `user.name`, `user.email`, `init.defaultbranch=main`.

---

## 2. Feladat: GitHub-fiók és repository létrehozása

**1. Mit kell csinálnom?** GitHub-fiók (ha még nincs) és új, nyilvános (public) repo `NeXora` néven.
**2. Miért szükséges?** Itt lesz a projekted online, ez lesz a portfólió link az önéletrajzban.
**3. Hol kattintanom?**
   - Fiók: https://github.com → jobb felső **Sign up**.
   - Repo: bejelentkezés után bal felső **+** ikon (Create new…) → **New repository**. (Vagy közvetlenül: https://github.com/new)
**4. Milyen menüpont?** `+` → `New repository`.
**5. Mit kell beírnom?**
   - **Repository name:** `NeXora`
   - **Description:** `Network Monitoring and Diagnostics System – Python, FastAPI, SQLite`
   - **Public** (nyilvános) kiválasztása (fontos a portfólióhoz).
   - **NE pipáld be** az „Add a README file”, „Add .gitignore”, „Choose a license” opciókat – ezeket már megcsináltuk helyben (a README és .gitignore létezik). Ha bepipálnád, ütközne a feltöltéskor.
   - **Create repository** gomb.
**6. Terminálparancs:** ehhez a lépéshez nem kell.
**7. Mit kell látnom?** A repo oldala, rajta a „Quick setup” útmutató két URL-lel (HTTPS és SSH) és olyan parancsokkal, mint `git remote add origin ...`. **Ne** futtasd még az oldalon lévő parancsokat – a 4. feladatban jönnek.
**8. Ellenőrzés:** a böngésző címe: `https://github.com/<felhasznalonev>/NeXora` – az oldal létezik, üres repót mutat. Jegyezd fel a repo URL-t (`https://github.com/<felhasznalonev>/NeXora.git`).

**Webes alternativa:** a GitHub webes felületén a **Add file → Create new file** gombbal fájlokat hozhatsz létre közvetlenül a böngészőben. Ez hasznos kisebb javításokhoz, de a fejlesztés a gépen, Git paranccsal történik.

---

## 3. Feladat: Git repó inicializálása a helyi mappában

**1. Mit kell csinálnom?** A meglévő NeXora mappát Git repóvá alakítani.
**2. Miért szükséges?** Ettől kezdve a Git követi a fájlok változásait.
**3. Hol kattintanom?** Nem kell kattintani.
**4. Menüpont?** Nincs.
**5. Mit kell beírnom?** Semmit, csak a parancsokat a projekt mappájában.
**6. Terminálparancsok:**
```bash
cd /útvonal/a/NeXora/mappához
git init
git status
```
**7. Mit kell látnom?** `Initialized empty Git repository in .../NeXora/.git/`. A `git status` felsorolja a követetlen fájlokat (Untracked files), de **nem** látod a `.venv/`, `config/config.yaml`, `data/nexora.db`, `logs/*.log` fájlokat – ezeket a `.gitignore` kizárja.
**8. Ellenőrzés:** `git status` → a `.gitignore` működik, ha a fenti fájlok hiányoznak a listából. Ha a `.venv` mégis ott van, nyisd meg a `.gitignore` fájlt, és ellenőrizd, hogy szerepel benne a `.venv/` sor.

> **Mi az a `.git` mappa?** A repó belső adatai (történet). Ne töröld és ne módosítsd kézzel.

---

## 4. Feladat: Dokumentumok feltöltése a GitHubra (első commit és push)

**1. Mit kell csinálnom?** Hozzáadni a fájlokat a Githez, commitolni, összekapcsolni a GitHub repóval és feltölteni.
**2. Miért szükséges?** Így kerül fel a dokumentáció a GitHubra, és lesz mentés/portfólió.
**3. Hol kattintanom?** A GitHubon csak ellenőrzéskor (F5 frissítés).
**4. Menüpont?** Nincs.
**5. Mit kell beírnom?** A commit üzenetet és a saját GitHub repo URL-t (a `<felhasznalonev>` helyére a saját felhasználónevedet!).
**6. Terminálparancsok:**
```bash
git add .
git status                       # ellenőrizd a listát: nincs .venv, .db, .log, config.yaml!
git commit -m "docs: initial NeXora project documentation"
git remote add origin https://github.com/<felhasznalonev>/NeXora.git
git push -u origin main
```
Mit csinálnak a parancsok?
- `git add .` – az összes (nem ignore-olt) változást az előkészítő területre teszi.
- `git commit -m "..."` – elmenti a pillanatképet az üzenettel.
- `git remote add origin <url>` – beállítja a GitHub repót `origin` néven.
- `git push -u origin main` – feltölti a `main` ágat, és beállítja, hogy a későbbi `git push` már elég legyen.

**Első push-nál hitelesítés:** a GitHub jelszót nem fogad el. Két lehetőség:
- **HTTPS + Personal Access Token:** GitHub → jobb felül profil kép → **Settings** → bal oldalon **Developer settings** → **Personal access tokens** → **Tokens (classic)** → **Generate new token (classic)** → scope: `repo` → token létrehozás → a jelszó helyett ezt a tokent írd be (nem látszik gépelés közben). A tokent biztonságos helyen tárold, ne írd fájlba/repóba.
- **SSH kulcs (ajánlott hosszú távon):** `ssh-keygen -t ed25519 -C "sajat.email@example.com"` → Enter, Enter, Enter → `cat ~/.ssh/id_ed25519.pub` → a kimenetet bemásolod GitHub → Settings → **SSH and GPG keys** → **New SSH key** → majd a remote-ot SSH címre állítod: `git remote set-url origin git@github.com:<felhasznalonev>/NeXora.git`.
**7. Mit kell látnom?**
   - `git commit` → pl. `[main (root-commit) a1b2c3d] docs: initial NeXora project documentation` és fájlszám.
   - `git push` → sorok arról, hogy mi került fel, pl. `* [new branch] main -> main`, `branch 'main' set up to track 'origin/main'`.
**8. Ellenőrzés:**
```bash
git status          # "On branch main / nothing to commit, working tree clean"
git log --oneline   # látod a commitot: a1b2c3d docs: initial ...
git remote -v       # origin  https://github.com/<felhasznalonev>/NeXora.git (fetch/push)
```
A GitHub oldal frissítése után: ott a README szövege, a `docs/` mappa a dokumentumokkal, nincs `.venv`/`.db`/`.log`.

---

## 5. Feladat: Fájlok szerkesztése a webes felületen

**1. Mit kell csinálnom?** Egy fájl tartalmának módosítása közvetlenül a GitHubon (pl. elírás javítása a README-ben).
**2. Miért szükséges?** Gyors, kis javításokhoz nem kell gépre letöltés; meg fogod érteni, hogy a webes szerkesztés is egy commit.
**3. Hol kattintanom?** A fájl nevére a GitHubon → jobb felső ceruza ikon (**Edit this file**).
**4. Menüpont?** Fájl nézet → ceruza ikon; a kész változtatásnál **Commit changes…**.
**5. Mit kell beírnom?** A javítást, majd a commit üzenetet (pl. `docs: fix typo in README`) és a **Commit directly to the main branch** választása → **Commit changes**.
**6. Terminálparancs:** a gép `git pull` parancsa, hogy a helyi másolat is megkapja a webes változtatást:
```bash
git pull
```
**7. Mit kell látnom?** A GitHubon a fájl friss tartalma és az új commit a History-ban; helyben a `git pull` után a módosított fájl.
**8. Ellenőrzés:** `git log --oneline -3` – látod a webes commitot is (ugyanabban a történetben).

**Minta új fájl létrehozására weben:** `Add file` → `Create new file` → név és tartalom → `Commit changes…`.

> **Fontos szabály:** ha a GitHubon szerkesztesz, utána helyben előbb `git pull`, különben a `git push` elutasításra kerül („rejected / non-fast-forward”).

---

## 6. Feladat: Mindennapi munkafolyamat (`status`, `add`, `commit`, `push`)

**1. Mit kell csinálnom?** Fejlesztés után a változtatások mentése és feltöltése.
**2. Miért szükséges?** Minden kész állapot mentve legyen; vissza tudj lépni; legyen online másolat.
**3. Hol kattintanom?** Általában sehol; a végén a GitHubon ellenőrzöd.
**4. Menüpont?** Nincs.
**5. Mit kell beírnom?** Rövid, leíró commit üzenetet.
**6. Terminálparancsok (a projekt mappájában, venv aktív):**
```bash
git status                          # mi változott?
git diff                            # pontosan mi a változás? (q-val kilépsz)
git add <fájl>                      # egy fájl hozzáadása
git add .                           # minden változás hozzáadása (ellenőrizd a listát!)
git commit -m "feat(ping): add RTT parsing"
git push
```
**7. Mit kell látnom?** `git status` → zöld/piros fájllista; `git commit` → `[main 9f2c1ab] feat(ping): add RTT parsing`; `git push` → `To https://... main -> main`.
**8. Ellenőrzés:** `git status` → `nothing to commit, working tree clean`; GitHubon a **Commits** nézetben látod az új commitot.

**Commit üzenet szabályok:**
- Rövid (max. kb. 50–72 karakter az első sor), jelen idejű, mi történt: „add”, „fix”, „update” (nem „added”).
- Forma: `típus(részleg): leírás`. Típusok: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`.
- Példa rosszra: `valtoztatas` (nem mond semmit).
- Példa jóra: `fix(alerts): prevent duplicate active alert`.

---

## 7. Feladat: `.gitignore` és mit NE tölts fel

**1. Mit kell csinálnom?** Megérteni, mi van kizárva, és ellenőrizni feltöltés előtt.
**2. Miért szükséges?** Titkok (token, jelszó), a saját konfigurációd, adatbázis (belső hálózati adatok), naplók, riportok ne kerüljenek nyilvános repóba.
**3. Hol kattintanom?** GitHubon a `.gitignore` fájlra kattintva láthatod a tartalmát.
**4. Menüpont?** Nincs.
**5. Mit kell beírnom?** Ha új tiltandó fájl van, egy új sort a `.gitignore`-ba (pl. `data/*.db`). Listázás:
```bash
git ls-files                       # mi van követve a repóban?
```
**6. Terminálparancsok:**
```bash
git status --ignored               # mutatja az ignore-olt fájlokat is (!! jellel)
git ls-files | grep -E "\.db$|\.log$|\.env$|config/config\.yaml"   # üresnek kell lennie!
```
**7. Mit kell látnom?** A második parancs **nincs kimenet** (nincs ilyen fájl a repóban).
**8. Ellenőrzés:** a GitHubon nincs `.venv`, `data/*.db`, `logs/*.log`, `config/config.yaml`, `reports/*.pdf`, `.env`.

Mi **van** kizárva a mi `.gitignore`-unkban: `.venv/`, `__pycache__/`, `.pytest_cache/`, `.env`, `config/config.yaml`, `data/*.db`, `logs/*.log`, `reports/*.csv|pdf|png|html`, szerkesztő mappák.
Mi **van** benne a repóban: forráskód, `docs/`, `README.md`, `config/config.example.yaml`, `requirements.txt`, `pyproject.toml`, tesztek, `.gitignore`.

> Ha véletlenül már bekerült egy titok a repóba: a légjobb megoldás a kulcs/token **azonnali cseréje** (érvénytelenítése), mert a Git történetből nehéz eltávolítani. Ebben a projektben nincs és nem is lesz ilyen.

---

## 8. Feladat: Branch (ág) fogalma és használata

**1. Mit kell csinálnom?** Megérteni, mi az ág, és kipróbálni egy fejlesztői ágat.
**2. Miért szükséges?** Ágakon kísérletezhetsz anélkül, hogy a működő `main` elromlana. A munkahelyeken így dolgoznak.
**3. Hol kattintanom?** GitHubon a **branches** legördülő (a kód fül felett, `main` felirat) → a branch neve → **Create branch** (opcionális webes út).
**4. Menüpont?** Terminálban `git switch -c <név>`.
**5. Mit kell beírnom?** Az ág nevét, pl. `feature/ping-module` (kisbetű, kötőjel).
**6. Terminálparancsok:**
```bash
git switch -c feature/ping-module    # új ág létrehozása és váltás rá
git branch                            # ágak listája (* jelöli az aktívat)
# ... munka, add, commit ...
git push -u origin feature/ping-module
```
Ha kész, a GitHubon a **Pull requests → New pull request** gombbal kérhetsz összefűzést (merge) a `main`-be, vagy helyben:
```bash
git switch main
git merge feature/ping-module
git push
git branch -d feature/ping-module
```
**7. Mit kell látnom?** `git branch` → `main` és `* feature/ping-module`. Push után a GitHubon megjelenik a branch és a **Compare & pull request** sáv.
**8. Ellenőrzés:** a főág tartalma nem változott, amíg nem mergeltél; a PR oldalon látod a változtatásokat.

> Az alapverzióban egyedül dolgozva elég a `main` ág. Az ágakat akkor használd, ha egy nagyobb funkciót kísérletezve fejlesztesz.

---

## 9. Feladat: Változtatások visszakeresése

**1. Mit kell csinálnom?** Megnézni a történetet, és visszatekinteni egy fájl korábbi állapotára.
**2. Miért szükséges?** Hibakeresésnél tudni akarod, mi és mikor változott.
**3. Hol kattintanom?** GitHubon a repo főoldalán a **Commits** (óra ikon / „N commits” link).
**4. Menüpont?** GitHub: **Code** fül → **Commits**.
**5. Mit kell beírnom?** Fájl nevét vagy a commit azonosítót (`git log`-ból).
**6. Terminálparancsok:**
```bash
git log --oneline                      # commitok listája
git log --oneline -- <fájl>            # egy fájl története
git show <commit-azonosító>            # egy commit részletei
git diff <commit1>..<commit2>          # két állapot különbsége
git show <commit>:<fájl>               # egy fájl tartalma egy adott commitban
```
**7. Mit kell látnom?** A commitok rövid azonosítóval és üzenettel időrendben; a `show` / `diff` mutatja a változást (piros = törölt, zöld = új sorok).
**8. Ellenőrzés:** a `git log --oneline` és a GitHub **Commits** oldal ugyanazokat a commitokat mutatja.

**Veszélyes műveletek (csak ha tudod, mit teszel):** `git reset --hard` (eldobja a nem commitolt változásokat) és `git push --force` (felülírja a történetet). Ezeket egyedül kezdőként kerüld.

---

## 10. Feladat: Release és tag (a projekt kiadása)

**1. Mit kell csinálnom?** A kész 1.0 verzió megjelölése.
**2. Miért szükséges?** Mutatja, hogy a projekt kiadott, stabil állapotban van; a portfólióban is jól mutat.
**3. Hol kattintanom?** GitHubon a repo főoldalán jobb oldalt **Releases → Create a new release** (vagy **Tags**).
**4. Menüpont?** **Releases → Draft a new release**.
**5. Mit kell beírnom?**
   - Tag: `v1.0.0`
   - Title: `NeXora v1.0.0`
   - Leírás: főbb funkciók, link a dokumentációhoz.
**6. Terminálparancsok (a 8. hét végén):**
```bash
git tag -a v1.0.0 -m "NeXora v1.0.0"
git push --tags
```
**7. Mit kell látnom?** GitHubon a Releases oldalon a `v1.0.0` kiadás; helyben `git tag` kiírja: `v1.0.0`.
**8. Ellenőrzés:** a repo főoldalán a jobb oldali **Releases** alatt látszik a v1.0.0.

---

## 11. Feladat: GitHub-projekt rendszerezése (portfólió minőség)

**1. Mit kell csinálnom?** A repó legyen átlátható egy külső látogatónak.
**2. Miért szükséges?** Az állásinterjún a HR és a technikai interjúztató ezt látja először.
**3. Hol kattintanom?** GitHub repo → jobb oldalt fogaskerék (Settings / About szerkesztése), **Topics**.
**4. Menüpont?** About (jobb oldali panel) → ceruza ikon; **Projects** fül; fájlok szerkesztése weben.
**5. Mit kell beírnom?**
   - **Description:** rövid, egy mondatos leírás.
   - **Website:** ha lesz demó, ide kerül.
   - **Topics:** `python`, `network-monitoring`, `fastapi`, `sqlite`, `network-diagnostics`, `linux`, `home-lab`.
   - A README elején egyértelmű összefoglaló, funkciólista, képernyőkép, telepítés, használat, architektúra, tesztek, jövőbeli tervek.
**6. Terminálparancs:** nincs kötelező; a README-t helyben szerkeszd és pushold.
**7. Mit kell látnom?** A repo oldala rendezett: rövid leírás felül, látható README, dokumentumok linkje szedett listában, topic címkék.
**8. Ellenőrzés:** nyisd meg a repót inkognitó böngészőablakban (kijelentkezve) – az első 30 másodpercben megérthető, mit tud a projekt, és hogyan lehet telepíteni.

Tippek a rendezett repóhoz:
- Ne legyen szemét: ideiglenes fájlok, `TODO`-k, ki kommentelt kódok, jelszavak.
- A README angol, a fejlesztési dokumentáció lehet magyar (ez így van beállítva).
- Készíts **screenshots** mappát a képernyőképekhez (a 8. héten).
- Használj **GitHub Issues**-t a feladatokra, ha szeretnéd: repo → **Issues** fül → **New issue**. Még akkor is jó, ha egyedül dolgozol – mutatja a projektmenedzsmentet.
- A **Projects** fülön táblás nézetet (Kanban: Todo / In progress / Done) is készíthetsz.

---

## 12. Gyakori hibák és megoldásuk

| Hibaüzenet / tünet | Jelentése | Megoldás |
|---|---|---|
| `fatal: not a git repository` | Nem a repó mappájában állsz. | `cd` a NeXora mappába, ahol a `.git` van. |
| `Author identity unknown` | Nincs beállítva a név/e-mail. | `git config --global user.name "..."` és `user.email "..."`. |
| `remote origin already exists` | Már be van állítva a remote. | `git remote -v` megmutatja; módosítás: `git remote set-url origin <új-url>`. |
| `support for password authentication was removed` | Jelszóval próbálsz belépni. | Personal Access Token vagy SSH kulcs (4. feladat). |
| `Updates were rejected because the remote contains work...` | A GitHubon van olyan változás, ami helyben nincs meg. | `git pull --rebase` majd `git push`. |
| `error: failed to push some refs` / `non-fast-forward` | Ugyanaz, mint fent. | `git pull` → esetleges ütközés javítása → `add`, `commit`, `push`. |
| `CONFLICT (content): Merge conflict in <fájl>` | Ugyanazt a sort két helyen módosítottad. | Nyisd meg a fájlt, válaszd ki a helyes részt, töröld a `<<<<<<<`, `=======`, `>>>>>>>` jelölőket, majd `git add <fájl>` és `git commit`. |
| `Permission denied (publickey)` (SSH) | Az SSH kulcs nincs feltöltve vagy rossz a remote. | Kulcs feltöltése a GitHubra, `ssh -T git@github.com` teszt („Hi <user>! You've successfully authenticated”). |
| `Please tell me who you are` | Nincs user.email beállítva. | `git config --global user.email "..."`. |
| `warning: LF will be replaced by CRLF` | Windows/Linux sortörés különbség. | Ártalmatlan; hagyd figyelmen kívül. |
| `.venv` felkerült a GitHubra | A `.gitignore` hiányzott/rossz volt az első `add` előtt. | `git rm -r --cached .venv`, ellenőrizd a `.gitignore`-t, commit, push. A `.venv`-et ne kövesd. |
| `git push` azt kéri: `set upstream` | Az ág még nincs összekötve. | `git push -u origin main` (első alkalommal). |
| `fatal: pathspec did not match` | Rossz fájlnevet adtál a `git add`-ban. | Ellenőrizd a nevet (`git status`). |
| `error: Your local changes would be overwritten by merge` | `git pull` előtt nem commitoltad a helyi változást. | `git add .` + `git commit`, vagy `git stash`, majd `git pull`, végül `git stash pop`. |

---

## 13. Git parancsok gyorstalpaló

| Parancs | Mit csinál? |
|---|---|
| `git init` | Új repó a mappában |
| `git status` | Mi változott, mi van előkészítve |
| `git add <fájl>` / `git add .` | Változás előkészítése commitra |
| `git commit -m "üzenet"` | Pillanatkép mentése |
| `git log --oneline` | Történet röviden |
| `git diff` | Nem commitolt változások |
| `git show <id>` | Egy commit részletei |
| `git branch` | Ágak listája |
| `git switch -c <név>` | Új ág létrehozása és rá váltás |
| `git switch main` | Váltás a main ágra |
| `git merge <ág>` | Másik ág összefűzése |
| `git remote -v` | Távoli repók megjelenítése |
| `git remote add origin <url>` | GitHub repó összekapcsolása |
| `git remote set-url origin <url>` | Távoli repó címének módosítása |
| `git push` | Feltöltés a GitHubra |
| `git push -u origin main` | Első feltöltés és összekötés |
| `git pull` | Letöltés a GitHubról |
| `git tag -a v1.0.0 -m "..."` | Kiadás megjelölése |
| `git push --tags` | Tagok feltöltése |
| `git ls-files` | Követett fájlok listája |
| `git status --ignored` | Ignore-olt fájlok is |

**A tanulási cél:** a munkamenetek végén a `git status` → `git add` → `git commit` → `git push` rutin legyen automatikus neked. Ha ezt magabiztosan tudod, a GitHub-kezelés már nem lesz akadály az álláskeresésben.
