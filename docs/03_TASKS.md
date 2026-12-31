# 03 – Feladatlista (Tasks)

Státusz jelölések: `[ ]` = Todo, `[~]` = Folyamatban, `[x]` = Kész, `[!]` = Blokkolva.
Prioritás: **P0** = kötelező az alapverzióhoz, **P1** = fontos (alapverzió része), **P2** = opcionális bővítés.
A részletes feladatleírások (11 ponttal) a `docs/02_ROADMAP.md`-ban vannak.

## Összesítő

| Kategória                           | Darab | Kész | Folyamatban | Todo |
| ----------------------------------- | ----- | ---- | ----------- | ---- |
| Előkészítés / dokumentáció          | 18    | 18   | 0           | 0    |
| Fejlesztési feladatok (W1S1 – W8S3) | 24    | 10   | 0           | 14   |

> Frissítés minden munkamenet után! Az aktuális állapot részletesen: `docs/10_PROGRESS.md`.

---

## 0. Előkészítés – Dokumentáció és projektindítás (KÉSZ)

| ID | Feladat | Prioritás | Becsült idő | Elfogadási kritérium | Státusz |
|---|---|---|---|---|---|
| T-00 | Megvalósíthatósági elemzés és technológiai döntések (`00_FEASIBILITY_AND_TECH_STACK.md`) | P0 | 30 perc | Döntések indokolva, kockázatok kezelve | [x] |
| T-01 | Project Charter (`01_PROJECT_CHARTER.md`) | P0 | 30 perc | Cél, hatókör, sikerkritériumok teljesek | [x] |
| T-02 | Fejlesztési ütemterv (`02_ROADMAP.md`) | P0 | 40 perc | 8 hét, munkamenetek, mérföldkövek, függőségek | [x] |
| T-03 | Feladatlista (`03_TASKS.md`) | P0 | 20 perc | Feladatok prioritással, idővel, státusszal | [x] |
| T-04 | Követelmények (`04_REQUIREMENTS.md`) | P0 | 30 perc | FR, NFR, SR, TR, SEC azonosítókkal | [x] |
| T-05 | Architektúra (`05_ARCHITECTURE.md`) | P0 | 30 perc | Modulok, adatáramlás, ábra, döntések | [x] |
| T-06 | Adatbázis-terv (`06_DATABASE.md`) | P0 | 30 perc | Táblák, mezők, kulcsok, példák | [x] |
| T-07 | Tesztterv (`07_TEST_PLAN.md`) | P0 | 30 perc | Tesztstratégia, tesztesetek, elvárt eredmények | [x] |
| T-08 | Fejlesztői útmutató (`08_DEVELOPMENT_GUIDE.md`) | P0 | 30 perc | Arch Linux beállítás lépésről lépésre | [x] |
| T-09 | Változásnapló (`09_CHANGELOG.md`) | P0 | 10 perc | Verzióformátum, kezdeti bejegyzés | [x] |
| T-10 | Haladáskövetés (`10_PROGRESS.md`) | P0 | 10 perc | Aktuális állapot, következő munkamenet | [x] |
| T-11 | Hálózati tesztelési útmutató (`11_NETWORK_TESTING.md`) | P0 | 30 perc | Tesztlab, forgatókönyvek, biztonság | [x] |
| T-12 | Felhasználói kézikönyv (`12_USER_MANUAL.md`) | P0 | 20 perc | Használat, hibák, megoldások | [x] |
| T-13 | Indulási útmutató (`13_START_GUIDE.md`) | P0 | 15 perc | Első hét és első munkamenet lépései | [x] |
| T-14 | Git/GitHub tananyag (`14_GITHUB_GUIDE.md`) | P0 | 30 perc | Minden lépés magyarázattal, ellenőrzéssel | [x] |
| T-15 | Mappastruktúra és `.gitignore`, `README.md` | P0 | 20 perc | Mappák léteznek, `.gitignore` véd | [x] |
| T-16 | `config/config.example.yaml` és `requirements.txt` | P0 | 10 perc | Példakonfig teljes, függőségek listázva | [x] |
| T-17 | `pyproject.toml` váz | P0 | 10 perc | Csomag telepíthető `pip install -e .`-vel | [x] |

---

## 1. hét – Projektindítás és fejlesztői környezet

| ID   | Feladat                                                      | Prio | Idő     | Elfogadási kritérium                                         | Státusz |
| ---- | ------------------------------------------------------------ | ---- | ------- | ------------------------------------------------------------ | ------- |
| W1S1 | Arch Linux környezet, venv, Git beállítás, repo és első push | P0   | 60 perc | `git push` sikeres; venv aktív; nincs tiltott fájl a repóban | [x]     |
| W1S2 | Config betöltés, csomagváz, `python -m nexora` CLI           | P0   | 45 perc | Program betölti a configot; hibás config érthető hiba        | [x]     |
| W1S3 | Ping prototípus (`diagnostics/ping.py`)                      | P0   | 45 perc | Elérhető és elérhetetlen címre helyes eredmény               | [x]     |

**M1:** Repo + környezet + ping prototípus. Státusz: [x]

---

## 2. hét – Eszközfelderítés

| ID   | Feladat                                        | Prio | Idő     | Elfogadási kritérium                                   | Státusz |
| ---- | ---------------------------------------------- | ---- | ------- | ------------------------------------------------------ | ------- |
| W2S1 | CIDR validáció, vizsgálandó címek, méretkorlát | P0   | 45 perc | Csak privát, max /24 tartomány engedélyezett           | [x]     |
| W2S2 | Ping sweep párhuzamos felderítés               | P0   | 60 perc | /24 alatt 10–30 s, élő IP-k listázva                   | [x]     |
| W2S3 | ARP, hostnév, `Device` modell, JSON lista      | P0   | 60 perc | MAC/hostnév kitöltött vagy `null`, nincs kitalált adat | [x]     |

**M2:** Működő eszközfelderítés. Státusz: [x]

---

## 3. hét – Hálózati diagnosztika

| ID   | Feladat                                              | Prio | Idő     | Elfogadási kritérium                                  | Státusz |
| ---- | ---------------------------------------------------- | ---- | ------- | ----------------------------------------------------- | ------- |
| W3S1 | Ping véglegesítése: loss %, RTT statisztika, timeout | P0   | 45 perc | 0% és 100% loss eset helyes, nincs kezeletlen kivétel | [x]     |
| W3S2 | DNS diagnosztika dnspythonnal                        | P0   | 45 perc | Érvényes domain IP+ms; hiba kód és üzenet             | [x]     |
| W3S3 | Portellenőrzés, szolgáltatásnevek, egységes CLI      | P0   | 60 perc | Engedély és portszám-korlát érvényesül                | [x]     |

**M3:** Diagnosztika CLI-ból. Státusz: [x]

---

## 4. hét – Monitorozás és adatbázis

| ID   | Feladat                                  | Prio | Idő     | Elfogadási kritérium                                    | Státusz |
| ---- | ---------------------------------------- | ---- | ------- | ------------------------------------------------------- | ------- |
| W4S1 | SQLite séma, init, `schema_version`      | P0   | 60 perc | Táblák a terv szerint; init idempotens                  | [x]     |
| W4S2 | Repository-k és első pytest tesztek      | P0   | 60 perc | ≥ 6–8 zöld teszt; minden SQL paraméterezett             | [ ]     |
| W4S3 | Monitor folyamat, eseménynapló, naplózás | P0   | 60 perc | `--once` után mérés + event mentve; Ctrl+C szép leállás | [ ]     |

**M4:** Folyamatos monitorozás SQLite-ba. Státusz: [ ]

---

## 5. hét – Riasztási rendszer

| ID | Feladat | Prio | Idő | Elfogadási kritérium | Státusz |
|---|---|---|---|---|---|
| W5S1 | Riasztási szabályok: offline, magas latency | P0 | 60 perc | Küszöb configból módosítható; nincs duplikált aktív riasztás | [ ] |
| W5S2 | new_device, dns_error, long_outage riasztás | P0 | 60 perc | Minden típus létrejön tesztben; határesetek lefedve | [ ] |
| W5S3 | Riasztáskezelés (ack/resolve), eseménynapló bővítés | P0 | 45 perc | Életciklus helyes; érvénytelen átmenet hibát ad | [ ] |

**M5:** Riasztási motor tesztelve. Státusz: [ ]

---

## 6. hét – Webes dashboard

| ID | Feladat | Prio | Idő | Elfogadási kritérium | Státusz |
|---|---|---|---|---|---|
| W6S1 | FastAPI app, REST végpontok, Pydantic sémák | P0 | 60 perc | `/api/devices` valós adatot ad; 404 kezelt; localhost bind | [ ] |
| W6S2 | Dashboard HTML/CSS + stat kártyák | P0 | 60 perc | Adatok egyeznek az API-val; reszponzív | [ ] |
| W6S3 | Eszközlista, riasztások, Chart.js grafikon, auto-refresh | P0 | 60 perc | Minden adat API-ból; felhasználói adat `textContent`-tel | [ ] |

**M6:** Dashboard működik. Státusz: [ ]

---

## 7. hét – Topológia és riportok

| ID | Feladat | Prio | Idő | Elfogadási kritérium | Státusz |
|---|---|---|---|---|---|
| W7S1 | Topológia modell + SVG rajz | P0 | 60 perc | Ismert/feltételezett él jelölt; nincs IP-alapú hamis él | [ ] |
| W7S2 | Riport számítások + CSV export + API | P0 | 60 perc | Riport minden adatot tartalmaz; CSV nyitható | [ ] |
| W7S3 | PDF riport (reportlab + matplotlib) + letöltés | P0 | 60 perc | PDF tartalmaz minden szekciót, ékezetek jók | [ ] |

**M7:** Topológia és riportok. Státusz: [ ]

---

## 8. hét – Tesztelés és véglegesítés

| ID | Feladat | Prio | Idő | Elfogadási kritérium | Státusz |
|---|---|---|---|---|---|
| W8S1 | Unit + integrációs tesztek bővítése | P0 | 60 perc | ≥ 25–35 zöld teszt; 0 failing | [ ] |
| W8S2 | Hibajavítás + biztonsági ellenőrzés (SEC-01–10) | P0 | 60 perc | 0 ismert kritikus hiba; `git ls-files` tiszta | [ ] |
| W8S3 | Dokumentáció, képernyőképek, v1.0.0 release | P0 | 60 perc | Publikus, rendezett repó, v1.0.0 tag és release | [ ] |

**M8:** v1.0.0 kiadva. Státusz: [ ]

---

## Opcionális bővítések (a 8 hét után, P2)

| ID | Feladat | Becsült idő | Státusz |
|---|---|---|---|
| EXT-1 | SNMP alapú eszközinformáció gyűjtése | 3–4 óra | [ ] |
| EXT-2 | E-mail / webhook értesítés riasztáskor | 2–3 óra | [ ] |
| EXT-3 | Több alhálózat párhuzamos monitorozása | 2–3 óra | [ ] |
| EXT-4 | Scapy-alapú fejlettebb felderítés (opcionális, root-tal) | 3 óra | [ ] |
| EXT-5 | Hosszú távú trendgrafikonok, adatmegőrzési (retention) politika | 2–3 óra | [ ] |
| EXT-6 | Egyszerű bejelentkezés a dashboardra | 3 óra | [ ] |

---

## Hibák és blokkolók nyilvántartása

| ID | Leírás | Feladat | Megoldás | Státusz |
|---|---|---|---|---|
| – | (Még nincs bejegyzés.) | – | – | – |
