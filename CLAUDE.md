# CLAUDE.md: Reconstituit ep. 003 (Cuba)
Regulile canalului: `reconstituit-core/CLAUDE.md` și `docs/adr/`. Aici: harta episodului.

| Ce | Unde |
|---|---|
| Fapte | `reconstituit-core/research/cuba-fapte.md` |
| Scenariul și textul rostit | `reconstituit-core/plans/cuba-scenariu.md` → `voice/lines.json` |
| Vocea | `renders:voice` |
| Imagini reale, cu autor și licență | `renders:arhiva/`, `episodes/surse-imagini.md` |

Fără relațiile cu România. Ambele versiuni, fără verdict politic. Fără chipuri generate de persoane reale și fără scene care imită filmări reale ale atacului: hărți, grafică, imagini oficiale verificate. Livrare 1080p.

## Stadiu (29 dec, 10:45)
- **Proprietarul (10:18–10:20): da pentru 3D și pentru mai multe clipuri pe Hugging Face, „nu limita, fă cât e nevoie”.** Costul se raportează la final.
- Finalul nu depinde de ONU. Text complet: `voice/lines.json` (82 de replici, 17 noi), vocea e gata în `renders:voice`. „Luminile sunt tot stinse” a fost scos: mare parte din Havana avea curent.
- Surse noi: ABC News 28 dec (oficialii au spus liderilor din Congres că nu era un atac iminent; ruperea relațiilor 14:54 ET), Reuters/AP (protest la ambasadă), NBC (F-35), NPR (Congres nou, 3 ian).
- 3D: `blender/harta3d.py` (relief real + lumini NASA), `blender/bomba3d.py`, workflow `scene3d.yml` → `renders:clips/m_*.mp4` + `renders:m3d/*.json` (etichete în `gfx.py`, planuri de tip `m`).
- În lucru: clipurile 3D, 19 clipuri LTX (ep001 `hf.yml`; dacă pornesc ambele rulări, una se anulează), 12 imagini ChatGPT `y_*` în `~/Downloads/reconstituit-cuba`, transcrierea replicilor noi (`reports/asr2.json`), arhivă `cauta5` (Capitoliu pentru h5).
- Apoi: `voice.json` completat, imaginile `y_*` → `renders:img` + adâncime + clipuri, `mix.py` (id-uri schimbate: impact → m_impact, satelit2 → b_dark), verificare pe cadre, randare 1080p, subtitrare, descriere.
- Dimineața publicării se reverifică știrile (ONU, 29 dec, 17:00).
