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
- Toate imaginile sunt în `renders:img`. Clipuri verificate: 43. Se refac două (HF, cerute 06:57): `e_fighters` (fără pământ sub avioane) și `e_window` (în primul clip familia de 4 devenea de 3); dacă nici al doilea e_window nu ține patru oameni, planul devine imagine fixă.
- Verificare text–imagine făcută pe cadre (115 planuri), corecturi puse. Miniaturi propuse: `thumbnails/ep003_1_dece.jpg` (recomandată), `ep003_2_harta.jpg`.
- Adâncime: `depth` gata, în lucru e_ring/y_pen/e_window; `depth_arh` 52437339887 în coadă.
- Grafice gata pentru textul nou: `golful`, `aeroporturi`, `congres`.
- După ONU (17:00): cap. 8 + replicile în plus (`plans/cuba-scenariu.md`), voce, ASR, timpi, randare 1080p.
