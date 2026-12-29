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
- Lotul 4 verificat și pus în `renders:img`. Mai vin 6 imagini ChatGPT: g_crowd (refăcută: miting american), e_ring (refăcută: noapte), y_pen y_light y_radio y_briefing (cap. 8).
- Rulează: clipuri HF 52437334675 (d_podium e_window g_mural d_read g_night d_print g_flags x_tourists x_hobby), adâncime 52437337508 (`depth`) și 52437339887 (`depth_arh`). După imaginile noi: adâncime doar pentru ele + clip g_crowd.
- Grafice gata pentru textul nou: `golful`, `aeroporturi`, `congres`.
- După ONU (17:00): cap. 8 + replicile în plus (`plans/cuba-scenariu.md`), voce, ASR, timpi, randare 1080p.
