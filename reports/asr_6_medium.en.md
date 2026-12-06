# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| c6_s2 | BAD 0.82 | siphon → cifen; twenty twenty six → 2026 | I'm Thomas Archer, the AI narrator of Cifen Files. Everything here is as of December 2026. |
| c6_s3 | BAD 0.88 | twenty twenty six → 2026 | I'm Thomas Archer, the AI narrator of Siphon Files. Everything here is as of December 2026. |
| c6_s4 | BAD 0.82 | siphon → cifen; twenty twenty six → 2026 | I'm Thomas Archer, the AI narrator of Cifen Files, everything here is as of December 2026. |
| c6_s5 | BAD 0.82 | siphon → cifen; twenty twenty six → 2026 | I'm Thomas Archer, the AI narrator of Cifen Files. Everything here is as of December 2026. |
| e3_cue1 | OK 1.00 |  | In your laptop two switches only affect each other if something connects them. Entangled qubits behave like a single system, even when they're apart. |
| e3_cue2 | OK 1.00 |  | In your laptop, two switches only affect each other if something connects them. Entangled qubits behave like a single system, even when they're apart. |
| e3_s2 | OK 1.00 |  | In your laptop, two switches only affect each other if something connects them. Entangled qubits behave like a single system, even when they're apart. |
| e3_s3 | OK 1.00 |  | In your laptop two switches only affect each other if something connects them. Entangled qubits behave like a single system, even when they're apart. |
| w1_dot | OK 1.00 |  | Now, Bitcoin. |
| w1_s2 | BAD 0.44 | ∅ → this is to said war | Now, Bitcoin. This is to said, war. |
| w1_s3 | OK 1.00 |  | Now, Bitcoin. |
| w1_s4 | OK 1.00 |  | Now, Bitcoin. |

5 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| w1_s2 | to@2.2s p0.34, war.@3.3s p0.24 |
