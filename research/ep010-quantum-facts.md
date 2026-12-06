# Ep. 010 — fișa de fapte: calculatoarele cuantice și Bitcoin (verificată 6 dec 2026)

Regula canalului: tot ce se poate schimba se spune cu „as of December 2026”.

## Stadiul hardware (ce există azi)
- **Google Willow** (9 dec 2024): 105 qubiți; un benchmark (random circuit sampling) în „under five minutes” față de „10 septillion (10^25) years” pe un supercalculator. Google însuși scrie că RCS „has yet to demonstrate practical commercial applications”. Sursa: blog.google/technology/research/google-willow-quantum-chip/
- Cele mai bune mașini din 2026: ~1.000–1.200 de qubiți fizici și cel mult ~100 de qubiți logici (arXiv 2606.14484, „Quantum Horizon”). IBM Condor: 1.121 qubiți fizici (superconductori).
- Recorduri de qubiți logici 2026: QuEra 96 (ian. 2026, leaderboard Quantum Zeitgeist; sursă secundară), Infleqtion 30 logici din 80 fizici (sep. 2026, cu *error detection*, nu corecție completă — postquantum.com).
- IBM Starling, țintă 2029: ~200 de qubiți logici, 100 de milioane de operații (Quantum Computing Report).
- Frigiderul: qubiții superconductori lucrează la ~10 milikelvin; spațiul cosmic ~2,7 K (fizică stabilă).

## Cât ar trebui ca să spargă cheile Bitcoin
- **Google Quantum AI, 31 mar 2026** (Babbush, Gidney, Boneh, Drake et al., arXiv 2603.28846): Shor pe ECDLP-256 (secp256k1) cu ≤1.200 qubiți logici + ≤90 mil. porți Toffoli SAU ≤1.450 logici + ≤70 mil.; **„fewer than 500,000 physical qubits”**, „in a few minutes” pe o mașină superconductoare ipotetică; ~20x mai puțini qubiți fizici decât estimările anterioare. Google își mută propriile sisteme pe criptografie post-cuantică până în **2029**.
- Caltech + Oratomic (31 mar 2026, CoinDesk): ~26.000 de qubiți cu atomi neutri, ~10 zile pentru ECC-256.
- Decalajul: de la ~100 de qubiți logici azi la ~1.200 necesari, și de la ~1.000 de fizici la sute de mii (pentru superconductori).

## Ce bitcoini sunt expuși
- Expus = cheia publică deja vizibilă pe blockchain (adrese vechi P2PK, adrese refolosite, Taproot).
- **Glassnode** (2026): 6,04 mil. BTC (30,2%); 1,92 mil. structural, 4,12 mil. din refolosirea adreselor; exchange-urile 1,63 mil.
- Chaincode Labs (mai 2025): ~6,26 mil. BTC. Bitcoin Magazine (blocul 950.000): 6,90 mil. brut. → „about six to seven million bitcoin, roughly a third of the supply”.
- Monedele care n-au cheia publică expusă sunt ascunse în spatele unui hash; devin vulnerabile doar în momentul cheltuirii (atac „on-spend”, în fereastra până la confirmare).

## Ce se face
- NIST a standardizat primele algoritme post-cuantice în aug. 2024 (FIPS 203/204/205: ML-KEM, ML-DSA, SLH-DSA).
- **BIP-360** (P2MR, adrese bc1z): inclus în repo-ul oficial BIP în feb. 2026; **încă Draft la sfârșitul lui noiembrie 2026**; testnet BTQ. Nu introduce încă semnături post-cuantice (vin în pași următori). Ethan Heilman (coautor): migrarea completă ar dura ~7 ani de la momentul consensului.
- BIP-361: plan de „sunset” pentru semnăturile vechi (propunere).

## De nu încurcat
- Declarația ONCD + NSA + CISA din 2 dec 2026 e despre **descoperiri ale laboratoarelor de AI**, nu despre un calculator cuantic. Nu se amestecă cu subiectul cuantic.
- Grover (căutarea) dă doar un avantaj de tip rădăcină pătrată: nu e o amenințare serioasă pentru minerit/SHA-256. Shor e algoritmul care sparge semnăturile.
- Recordurile de tip „5 minute vs 10^25 ani” sunt pe probleme alese special, fără folos practic (spune chiar Google).
