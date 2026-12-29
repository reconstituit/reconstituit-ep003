# CLAUDE.md: Reconstituit ep. 003 (Cuba)
Regulile canalului: `reconstituit-core/CLAUDE.md` și `docs/adr/`. Aici: harta episodului.

| Ce | Unde |
|---|---|
| Fapte | `reconstituit-core/research/cuba-fapte.md` |
| Scenariul și textul rostit | `reconstituit-core/plans/cuba-scenariu.md` → `voice/lines.json` |
| Vocea | `renders:voice` |
| Imagini reale, cu autor și licență | `renders:arhiva/`, `episodes/surse-imagini.md` |

Fără relațiile cu România. Ambele versiuni, fără verdict politic. Fără chipuri generate de persoane reale și fără scene care imită filmări reale ale atacului: hărți, grafică, imagini oficiale verificate. Livrare 1080p.

## Stadiu (29 dec, 04:15)
- Gata: vocea cap. 1–7, `video/tl.py` (115 planuri, 6:41), grafica, `video/mix.py` (muzică, ambianțe sintetizate, −14 LUFS; efectele din ep. 002), 31 de clipuri LTX verificate, portretele oficiale Trump, Rubio, Díaz-Canel, Raúl Castro, fotografiile militare (`renders:arhiva`).
- Clipul `f_gate` nu se folosește: poarta se deschide, iar textul spune că nimeni nu a intrat (planul e imagine fixă).
- În lucru: lotul 4 ChatGPT (20 de imagini: d_print d_read d_podium e_ring e_window f_table f_fog f_chain g_ware g_empty g_night g_mural g_crowd g_scale g_flags + x_airport x_tourists x_hobby x_secret x_senate pentru replicile în plus).
- Clipurile se generează din `reconstituit-ep001/ep003/` → `renders:ep003_clips`. Rămân: d_podium, e_window, g_mural, g_crowd + cele din textul nou.
- După ONU (17:00): cap. 8 + replicile în plus (`plans/cuba-scenariu.md`), voce, ASR, timpi, grafică pentru Golful Porcilor (hartă), randare 1080p.
