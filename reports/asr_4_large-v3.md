# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| h1 | OK 1.00 |  | So how big are these machines today? |
| h2 | OK 1.00 |  | Your laptop holds billions of transistors and it sits happily on your desk at room temperature. |
| h3 | OK 1.00 |  | A quantum computer looks like a golden chandelier hanging inside a giant fridge. The chip is cooled to about a hundredth of a degree above absolute zero. That's colder than outer space. |
| h4 | OK 1.00 |  | Even then, a tiny vibration or a stray bit of heat can knock the coins over mid-spin. Errors are the biggest problem in the whole field. |
| h5 | CHECK 0.93 | qubits → cubits | To fight them, engineers group many fragile physical cubits into one reliable logical qubit. |
| h6 | CHECK 0.91 | twenty twenty six → 2026 | As of December 2026, the best machines have around a thousand physical qubits, and at most about a hundred logical ones. |
| h7 | OK 1.00 |  | You may have seen the headline, 5 minutes for a quantum chip, 10 septillion years for a supercomputer. That was Google's willow chip, and the result is real. |
| h8 | OK 1.00 |  | But the task was a benchmark chosen to be hard for normal computers. Google itself says it has no practical use yet. |
| r1 | OK 1.00 |  | So is anyone fixing this? |
| r2 | BAD 0.88 | twenty twenty four → 2024 | In 2024, America's standards agency, NIST, published the first encryption standards designed to resist quantum computers. |
| r3 | BAD 0.83 | twenty twenty nine → 2029 | Google says it will move its own systems over by 2029. |
| r4 | BAD 0.82 | b i p three sixty → bip360; twenty twenty six → 2026; twenty twenty six → 2026 | For Bitcoin, a proposal called BIP360 would add a new kind of address built for this. It was accepted into Bitcoin's official list of proposals in February 2026. As of December 2026, it's still a draft. |
| r5 | OK 1.00 |  | One of its authors estimates that moving every coin over could take about seven years, once people agree. |
| r6 | OK 1.00 |  | That's the real race. Not a machine that appears overnight, but whether the upgrade finishes before the machine is ready. |
| s2 | OK 1.00 |  | Browsing spreadsheets, video games, your laptop wins, and it isn't close. |
| s3 | OK 1.00 |  | Searching a huge, unsorted list, the quantum computer is faster, but only a little. If your laptop needs a million steps, the quantum computer needs about a thousand. Useful, not magic. |
| s4 | OK 1.00 |  | simulating molecules to design new medicines and batteries. This is where quantum computers could genuinely win, because molecules follow the same quantum rules. |
| s5 | OK 1.00 |  | and breaking certain kinds of encryption. In theory, a large quantum computer wins by a mile. |
| s6 | OK 1.00 |  | That last one is why Bitcoin holders are nervous. |
| w1 | BAD 0.67 | ∅ → and coin | now bitcoin and coin |
| w2 | OK 1.00 |  | Your coins are protected by a pair of keys, a private key that only you know, and a public key that can be shown to the world. |
| w3 | OK 1.00 |  | going from the private key to the public key is easy. Going backwards would take every normal computer on earth longer than the age of the universe. |
| w4 | OK 1.00 |  | That one-way street is the wall around your coins. |
| w5 | CHECK 0.97 | shor's → shaw's | A quantum computer running something called Shaw's algorithm could, in principle, drive the wrong way down that street. Give it a public key, and it works out the private key. |
| w6 | BAD 0.88 | twenty twenty six → 2026; twelve hundred → one 200 | How big would it need to be? In March 2026, researchers at Google estimated about 1,200 logical qubits, and fewer than half a million physical ones. That's far fewer than earlier estimates. |
| w7 | OK 1.00 |  | Compare that with today, about a hundred logical qubits and around a thousand physical ones. The gap is still huge, but it's shrinking and the estimates keep falling. |
| x1 | OK 1.00 |  | Here's the part most people miss. Not every Bitcoin is equally exposed. |
| x2 | OK 1.00 |  | If your public key has never appeared on the blockchain, a quantum computer has nothing to attack. Your key is hidden behind a kind of fingerprint called a hash, and quantum computers can't reverse that in any useful way. |
| x3 | OK 1.00 |  | Your public key only shows up when you spend. |
| x4 | OK 1.00 |  | But some coins already show theirs. Very old addresses from Bitcoin's early years, including coins attributed to Satoshi Nakamoto, and addresses that people have used more than once. |
| x5 | CHECK 0.93 | thirty percent → 30 | The analytics firm Glassnode counts about 6 million Bitcoin in that situation, roughly 30% of all the coins in existence. |
| x6 | OK 1.00 |  | Those are the coins a future quantum computer would go after first. |
| z1 | OK 1.00 |  | So, can a quantum computer steal your Bitcoin? |
| z2 | OK 1.00 |  | Today, no. No machine on Earth is anywhere near big enough. |
| z3 | OK 1.00 |  | One day, possibly, but only the coins whose public keys are already out in the open, and only if Bitcoin doesn't upgrade in time. |
| z4 | OK 1.00 |  | Remember the spinning coin. It isn't heads or tails until it falls. |
| z5 | OK 1.00 |  | Right now, Bitcoin's quantum future is still spinning. |
| z6 | OK 1.00 |  | I'm Thomas Archer, and this was Siphon Files. |

9 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| w1 | bitcoin@0.6s p0.39 |
| w3 | going@0.0s p0.44, earth@6.5s p0.47 |
| w7 | a@2.0s p0.43 |
