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
- Toate imaginile sunt în `renders:img`, în afară de `e_fighters` (se reface pe ChatGPT: fără pământ sub avioane, fiindcă textul spune că nu intră în spațiul aerian; apoi clip nou, 3,8 s).
- Verificare text–imagine făcută pe cadre (115 planuri), corecturi puse. Miniaturi propuse: `thumbnails/ep003_1_dece.jpg` (recomandată), `ep003_2_harta.jpg`.
- În coadă: clipuri HF 52437334675 (d_podium e_window g_mural d_read g_night d_print g_flags x_tourists x_hobby) și 52444499519 (g_crowd y_radio y_briefing y_light), adâncime 52437337508 (`depth`) și 52437339887 (`depth_arh`); apoi adâncime pentru e_ring, y_pen.
- Grafice gata pentru textul nou: `golful`, `aeroporturi`, `congres`.
- După ONU (17:00): cap. 8 + replicile în plus (`plans/cuba-scenariu.md`), voce, ASR, timpi, randare 1080p.
