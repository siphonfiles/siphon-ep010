# HANDOFF — ep. 010 (calculatoarele cuantice și Bitcoin, desen animat)

Predare de la sesiunea anterioară (6 dec 2026, ~15:30 ora României). Continuă de aici, automat, fără să ceri aprobări în plus.

## 0. Primii pași în sesiunea nouă
1. Atașează repo-ul `siphonfiles/siphon-ep010` cu push și clonează-l. Citește `CLAUDE.md` (secțiunea 0 = deciziile episodului) și `PIPELINE-episod-nou.md`.
2. Verifică rulările pornite la ~15:25 (pot sta la coadă):
   `gh api repos/siphonfiles/siphon-ep010/actions/runs?per_page=8 --jq '.workflow_runs[]|[.id,.name,.status,.conclusion]|@tsv'`
   - `render ep010` (scale 1, randare completă) → Release `ep010-render-N`: `siphon_files_ep010_scale1.mp4` (1080p) + `siphon_files_ep010_preview_720p.mp4`. Release-ul se citește cu `gh api repos/siphonfiles/siphon-ep010/releases/tags/<tag>`, nu cu `gh release view`.
   - `asr on final mix` ×2 (large-v3, medium.en) → `renders:reports/ep010_mix_asr_*`
   - `languagetool check` → `reports/ep010_v2_languagetool.md` (pe `main` sau pe `renders`, după workflow)
3. Nu există nicio verificare programată activă: cea a sesiunii vechi a fost ștearsă.

## 1. Ce e decis (proprietarul)
- Subiect: cum funcționează calculatoarele cuantice, pe înțelesul oricui, cu comparații laptop ↔ cuantic, și ce înseamnă pentru Bitcoin. Pe Siphon Files.
- Stil: desen animat 2D plat (referință doar de stil: EverythingProfessor „Every Way To Get Rich In 2025…”).
- **Personajul B** (cap rotund portocaliu, pulover bleumarin, membre negre „de cauciuc”). Descrierea exactă e în `scripts/ep010_scene_jobs.py` (CH).
- **Vocea lui Thomas, fără clipuri video** (nu se folosesc LongCat sau Hugging Face pentru Thomas).
- Exprimare impecabilă: ASR pe două modele, LanguageTool, idei legate perfect.
- Imaginile se pot genera din creditele HF, când e nevoie.

## 2. Stadiul
| Parte | Stadiu | Unde |
|---|---|---|
| Fapte, surse | gata | `research/ep010-quantum-facts.md` |
| Script v1 (76 de replici, c1…z6) | gata, trecut prin LanguageTool | `episodes/010-quantum-bitcoin.md`; JSON scris/vorbit: `sound/ep010/ep010_written.json`, `ep010_lines.json` |
| Vocea | gata: v1 + 3 refaceri (c6←c6_s3, e3←e3_s2, w1←w1_s3), verificate cu ASR pe două modele | `voice-tests:lines/ep010-v1-p1`, `-p2`, `-fix1`; setul final: `sh sound/ep010/build_final_voices.sh <dir>` |
| Sunetul | mix v2, **8:42**, -13,8 LUFS, vârf -1,6 dBFS | plan: `sound/ep010/ep010_mix.py`; audio: `renders:audio/ep010_audio.m4a`; cronologie: `graphics/motion/ep010_full.timeline.json` |
| Ilustrații | 39 de scene (s01–s39), toate folosite o singură dată; s06, s12, s26, s30 refăcute | `illustrations/ep010/img/*.jpg` (job-uri: `scenes_v1.json`, `scenes_v1_redo.json`) |
| Grafica | tema `ep010` în `engine.py` (crem, contur negru, Fredoka); ~30 de scene unice | `graphics/motion/scenes_ep010.py`, `graphics/motion/ep010.py` |
| Montaj | stills verificate de două ori (rundele 1 și 3), randarea completă pornită | `.github/workflows/render-ep010.yml` (scale 1 = 1080p, 2 = 4K; `stills="t1 t2 …"` = doar cadre → `renders:stills/ep010-run-N/`) |

Muzica: piesa nouă `curious_pluck` (în `sound/heist_tracks.py`) sub explicații, la -17 dB. `spy_wire` merge la partea Bitcoin, `memory_piano` la final.

## 3. Ce urmează (în ordine)
1. **Verifică randarea:**
   - foi de contact pe tot video-ul (cadre la ~3–4 s);
   - sunet sincron;
   - fără flash-uri, repetări, texte tăiate, glife lipsă sau linii rătăcite.
   - Repară în cod și re-randează.
2. **Citește rapoartele ASR pe mixul final și LanguageTool.**
   - Repară doar problemele reale (ambele modele aud greșit, sau un nume e greșit).
   - Omofonele nu se repară: qubit/cubit, plain/plane, Shor/Shaw sună la fel în engleza britanică.
3. **Trimite proprietarului linkul 720p** din Release (pentru telefon).
4. **Durata (8:42):** regula canalului e ~10:30. Întreabă proprietarul dacă lungim scriptul sau rămâne așa pentru formatul ăsta de explicație. Nu prelungi fără răspuns.
5. Titlu (cu „Bitcoin” / „Quantum”), 2–3 thumbnail-uri.
   - Thumbnail-urile se fac din cod din ilustrații (vezi `thumbnails/make_ep007_options.py`).
   - Cel final se salvează ca `thumbnails/ep010/ep010_thumbnail_FINAL.jpg`, pentru că workflow-ul 4K îl atașează la Release.
6. Descrierea, cu capitole și surse:
   - Google Willow (dec 2024);
   - arXiv 2603.28846 (Google, mar 2026);
   - arXiv 2606.14484;
   - Glassnode;
   - NIST FIPS 203/204/205 (aug 2024);
   - BIP-360 (draft);
   - estimarea lui J. Heilman (~7 ani).
   Adaugă declarația AI și formularea „as of December 2026”.
7. Subtitrarea EN din cronologie (după modelul `scripts/make_captions_ep007.py`), apoi 14 limbi și titlurile traduse.
8. 4K (`scale=2`) doar cu acordul proprietarului. Upload-ul și programarea în Studio se fac cu „AI use = Yes”.
9. Ține `CLAUDE.md` secțiunea 0 la zi; commit + push după fiecare pas.

## 4. Capcane descoperite
- **Fără pycairo local** (nici pip): scenele nu se pot randa în sesiune.
  - Testul structural se face cu un modul fals: `PYTHONPATH=/tmp/fake python3 -c "import ep010; ep010.build(...)"`. Modulul fals e un `cairo.py` cu constante.
  - Imaginea reală se verifică doar prin `render-ep010.yml` cu `stills`.
- **Fredoka nu are:** ≈ ≤ → — ₿ și cifre superscript. Folosește „~”, „UP TO”, „vs”, „·”, „B” și helper-ul `power()` pentru exponenți.
- Fredoka se descarcă doar în runner (curl de pe github raw); în sesiune e blocat. Local se poate folosi Archivo Black.
- **Linii rătăcite:** textul lasă un „current point”, iar `arc()` trage o linie din el. Acum `ptext` face `new_path()`, iar engine-ul face `ctx.new_path()` înainte de fiecare scenă. Orice desen nou cu arc trebuie să pornească tot cu `new_path()`.
- Workflow-ul de stills șterge `stills/` înainte de a trece pe `renders`. Fără asta, a doua rulare cade.
- `ep010.py → check()` oprește randarea la scene sub 1 s, suprapuneri, goluri și ilustrații sau design-uri repetate.
- ZONOS: „Siphon” iese des „Cifen”, iar „qubits” uneori „core bits”. Soluția a fost seed-uri noi; „cue-bits” merge și el ca formă scrisă.
- Fișierul de fapte: nu amesteca declarația ONCD/NSA/CISA din 2 dec 2026 (despre AI) cu subiectul cuantic. Algoritmul lui Grover dă doar un câștig de tip rădăcină pătrată.
