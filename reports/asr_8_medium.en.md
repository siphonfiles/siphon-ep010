# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| h5_cue2 | OK 1.00 |  | To fight them, engineers group many fragile physical qubits into one reliable logical qubit. |
| h5_s2 | OK 1.00 |  | To fight them, engineers group many fragile physical qubits into one reliable logical qubit. |
| h5_cue3 | OK 1.00 |  | To fight them, engineers group many fragile physical qubits into one reliable logical qubit. |
| h5_s3 | OK 1.00 |  | To fight them, engineers group many fragile physical qubits into one reliable logical qubit. |
| w6_s2 | BAD 0.90 | twenty twenty six → 2026; twelve hundred → 1200 | How big would it need to be? In March 2026 researchers at Google estimated about 1200 logical qubits, and fewer than half a million physical ones. That's far fewer than earlier estimates. |
| w6_s3 | BAD 0.90 | twenty twenty six → 2026; twelve hundred → 1200 | How big would it need to be? In March 2026, researchers at Google estimated about 1200 logical qubits and fewer than half a million physical ones. That's far fewer than earlier estimates. |
| w6_s4 | BAD 0.85 | twenty twenty six → 2026; twelve hundred → one 200; qubits → cobbits | How big would it need to be? In March 2026, researchers at Google estimated about 1,200 logical cobbits, and fewer than half a million physical ones. That's far fewer than earlier estimates. |
| x5_s2 | OK 1.00 |  | Depending on who's counting, that's six to seven million Bitcoin, roughly a third of all the coins in existence. |
| x5_s3 | CHECK 0.97 | to → ∅ | Depending on who's counting, that's 6-7 million Bitcoin, roughly a third of all the coins in existence. |
| x5_s4 | OK 1.00 |  | Depending on who's counting, that's 6 to 7 million Bitcoin, roughly a third of all the coins in existence. |

4 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| w6_s3 | 1200@6.1s p0.36 |
| x5_s2 | six@2.4s p0.34 |
| x5_s4 | to@2.2s p0.48 |
