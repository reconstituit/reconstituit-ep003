# CLAUDE.md: Reconstituit ep. 003 (Cuba)
Regulile canalului: `reconstituit-core/CLAUDE.md` și `docs/adr/`. Aici: harta episodului.

| Ce | Unde |
|---|---|
| Fapte | `reconstituit-core/research/cuba-fapte.md` |
| Scenariul și textul rostit | `reconstituit-core/plans/cuba-scenariu.md` → `voice/lines.json` |
| Vocea | `renders:voice` |
| Imagini reale, cu autor și licență | `renders:arhiva/`, `episodes/surse-imagini.md` |

Fără relațiile cu România. Ambele versiuni, fără verdict politic. Fără chipuri generate de persoane reale și fără scene care imită filmări reale ale atacului: hărți, grafică, imagini oficiale verificate. Livrare 1080p.

## Stadiu (29 dec, noaptea)
- Vocea cap. 1–7 verificată prin transcriere; `video/tl.py` (114 planuri, 6:41 fără cap. 8), `video/gfx.py` (hărți Natural Earth, 27 de grafice), imagini reale în `renders:arhiva` (surse: `episodes/surse-imagini.md`), 16 imagini ChatGPT în `images/gpt`.
- Clipurile se generează din `reconstituit-ep001/ep003/` (acolo e cheia HF) → `renders:ep003_clips`.
- Lipsesc: lotul 2 (cerut) și lotul 3 de imagini ChatGPT (id-urile din `tl.py` care nu există), `rcastro`, `kc135`; cap. 8 după Consiliul de Securitate, plus text în capitolele existente până peste 8 minute.
