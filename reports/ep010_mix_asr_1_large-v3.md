# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| b1 | OK 1.00 |  | Inside your laptop there are billions of tiny switches, each one is either off or on, zero or one, that's a bit. |
| b2 | OK 1.00 |  | Every photo, every message, everything you've ever seen on a screen is just a very long row of those zeros and ones. |
| b3 | OK 1.00 |  | A normal computer is brilliant at flipping them billions of times a second, one step after another. |
| b4 | OK 1.00 |  | Think of each bit as a coin lying flat on a table. Heads or tails, nothing in between. |
| b5 | OK 1.00 |  | Now pick the coin up and spin it. |
| c1 | OK 1.00 |  | Flip a coin, while it's spinning in the air, is it heads or tails? |
| c2 | OK 1.00 |  | Your instinct says it's already one of them. You just don't know which yet. |
| c3 | OK 1.00 |  | A quantum computer is built on the idea that for very small things, that instinct is wrong. |
| c4 | OK 1.00 |  | That idea is why some people now worry about their Bitcoin. One day it could be taken by a machine that never needed a password. |
| c5 | OK 1.00 |  | So, can a quantum computer steal your Bitcoin? By the end of this video, you'll know what it can do, what it can't, and how close it really is. |
| c6 | BAD 0.82 | siphon → syphon; twenty twenty six → 2026 | I'm Thomas Archer, the AI narrator of Syphon Files. Everything here is as of December 2026. |
| e1 | OK 1.00 |  | The first one is entanglement. |
| e2 | OK 1.00 |  | Imagine two coins linked in a very strange way. Spin them, carry them apart, and the moment one lands heads, you know how the other one landed. |
| e3 | OK 1.00 |  | In your laptop, two switches only affect each other if something connects them. Entangled qubits behave like a single system, even when they're apart. |
| e4 | OK 1.00 |  | That lets a quantum computer build huge connected patterns instead of separate coins, but on its own, it still can't pick out the right answer. |
| h1 | OK 1.00 |  | So how big are these machines today? |
| h2 | OK 1.00 |  | Your laptop holds billions of transistors, and it sits happily on your desk at room temperature. |
| h3 | OK 1.00 |  | A quantum computer looks like a golden chandelier hanging inside a giant fridge. The chip is cooled to about a hundredth of a degree above absolute zero. That's colder than outer space. |
| h4 | OK 1.00 |  | Even then, a tiny vibration or a stray bit of heat can knock the coins over mid-spin. Errors are the biggest problem in the whole field. |
| h5 | CHECK 0.93 | qubits → cubits | To fight them, engineers group many fragile physical cubits into one reliable logical qubit. |
| h6 | CHECK 0.91 | twenty twenty six → 2026 | As of December 2026, the best machines have around a thousand physical qubits, and at most about a hundred logical ones. |
| h7 | OK 1.00 |  | You may have seen the headline, 5 minutes for a quantum chip, 10 septillion years for a supercomputer. That was Google's willow chip, and the result is real. |
| h8 | OK 1.00 |  | But the task was a benchmark chosen to be hard for normal computers. Google itself says it has no practical use yet. |
| i1 | OK 1.00 |  | The real trick is interference. |
| i2 | OK 1.00 |  | Picture waves on a pond. When two crests meet, the wave grows taller. When a crest meets a trough, they cancel out, and the water goes flat. |
| i3 | OK 1.00 |  | A quantum algorithm is a carefully designed set of steps. It makes the wrong answers cancel each other out, and the right answer add up. |
| i4 | OK 1.00 |  | So when the coins finally fall, they're very likely to land on the answer you wanted. |
| i5 | OK 1.00 |  | That's the honest version. It doesn't try everything at once. It arranges the odds so that the right answer wins. |
| i6 | OK 1.00 |  | And that only works for problems with a special hidden structure. Which brings us to the scoreboard. |
| l1 | OK 1.00 |  | The moment you look at a spinning coin, it falls. |
| l2 | OK 1.00 |  | Measure a qubit and you get a plain zero or a plain one. The blend is gone. |
| l3 | OK 1.00 |  | So if you load a quantum computer with every possible answer, and simply look, you get one random answer. That's no better than guessing. |
| l4 | OK 1.00 |  | Your laptop can show you everything in its memory, as often as you like. A quantum computer gives you one result, and the rest is lost. |
| l5 | OK 1.00 |  | So how does it ever find the right answer? It needs two more tricks. |
| m1 | OK 1.00 |  | Let's start with the biggest myth. |
| m2 | OK 1.00 |  | You've probably heard that a quantum computer is just a much faster computer, one that tries every answer at the same time. |
| m3 | OK 1.00 |  | It isn't. For almost everything you do your laptop is faster, cheaper, and better. Email games this video. A quantum computer would be terrible at all of them. |
| m4 | OK 1.00 |  | It's not a faster car, it's more like a boat. Useless on a motorway. But there are places only a boat can reach. |
| m5 | OK 1.00 |  | To find those places, we first need to see how a normal computer thinks. |
| q1 | OK 1.00 |  | A qubit is the spinning coin. |
| q2 | OK 1.00 |  | While it spins, it isn't heads and it isn't tails. It's a blend of both, with a certain chance of landing either way. Physicists call this superposition. |
| q3 | OK 1.00 |  | Here's where it gets interesting. One coin on the table, holds one answer. Two spinning coins hold a blend of four. Three hold eight. |
| q4 | CHECK 0.94 | three hundred → 300 | Every coin you add doubles it. With 300 spinning coins, the blend covers more possibilities than there are atoms in the observable universe. |
| q5 | OK 1.00 |  | That's where the myth comes from. It sounds as if the machine is checking all of them at once. |
| q6 | OK 1.00 |  | But there's a catch. |
| r1 | OK 1.00 |  | So is anyone fixing this? |
| r2 | BAD 0.88 | twenty twenty four → 2024 | In 2024, America's standards agency, NIST, published the first encryption standards designed to resist quantum computers. |
| r3 | BAD 0.83 | twenty twenty nine → 2029 | Google says it will move its own systems over by 2029. |
| r4 | BAD 0.82 | b i p three sixty → bip360; twenty twenty six → 2026; twenty twenty six → 2026 | For Bitcoin, a proposal called BIP360 would add a new kind of address built for this. It was accepted into Bitcoin's official list of proposals in February 2026. As of December 2026, it's still a draft. |
| r5 | OK 1.00 |  | One of its authors estimates that moving every coin over could take about seven years. Once people agree, |
| r6 | OK 1.00 |  | That's the real race. Not a machine that appears overnight, but whether the upgrade finishes before the machine is ready. |
| s1 | OK 1.00 |  | Let's put the two machines side by side. |
| s2 | OK 1.00 |  | Browsing spreadsheets, video games, your laptop wins, and it isn't close. |
| s3 | OK 1.00 |  | Searching a huge, unsorted list, the quantum computer is faster, but only a little. If your laptop needs a million steps, the quantum computer needs about a thousand. Useful, not magic. |
| s4 | OK 1.00 |  | simulating molecules to design new medicines and batteries. This is where quantum computers could genuinely win, because molecules follow the same quantum rules. |
| s5 | OK 1.00 |  | and breaking certain kinds of encryption. In theory a large quantum computer wins by a mile. |
| s6 | OK 1.00 |  | That last one is why Bitcoin holders are nervous. |
| w1 | OK 1.00 |  | Now, Bitcoin. |
| w2 | OK 1.00 |  | Your coins are protected by a pair of keys, a private key that only you know, and a public key that can be shown to the world. |
| w3 | OK 1.00 |  | going from the private key to the public key is easy. going backwards would take every normal computer on earth longer than the age of the universe. |
| w4 | OK 1.00 |  | That one-way street is the wall around your coins. |
| w5 | OK 1.00 |  | A quantum computer running something called Shor's algorithm could in principle drive the wrong way down that street. Give it a public key, and it works out the private key. |
| w6 | BAD 0.87 | twenty twenty six → 2026; twelve hundred → one 200; ∅ → earlier | How big would it need to be? In March 2026, researchers at Google estimated about 1,200 logical qubits, and fewer than half a million physical ones. That's far fewer than earlier earlier estimates. |
| w7 | OK 1.00 |  | Compare that with today, about a hundred logical qubits and around a thousand physical ones. The gap is still huge, but it's shrinking and the estimates keep falling. |
| x1 | OK 1.00 |  | Here's the part most people miss. Not every Bitcoin is equally exposed. |
| x2 | OK 1.00 |  | If your public key has never appeared on the blockchain, a quantum computer has nothing to attack. Your key is hidden behind a kind of fingerprint called a hash, and quantum computers can't reverse that in any useful way. |
| x3 | OK 1.00 |  | your public key only shows up when you spend. |
| x4 | OK 1.00 |  | But some coins already show theirs. Very old addresses from Bitcoin's early years, including coins attributed to Satoshi Nakamoto, and addresses that people have used more than once. |
| x5 | CHECK 0.93 | thirty percent → 30 | The analytics firm Glassnode counts about 6 million Bitcoin in that situation. Roughly 30% of all the coins in existence. |
| x6 | OK 1.00 |  | Those are the coins a future quantum computer would go after first. |
| z1 | OK 1.00 |  | So, can a quantum computer steal your Bitcoin? |
| z2 | OK 1.00 |  | Today, no. No machine on earth is anywhere near big enough. |
| z3 | OK 1.00 |  | One day, possibly, but only the coins whose public keys are already out in the open, and only if Bitcoin doesn't upgrade in time. |
| z4 | OK 1.00 |  | Remember the spinning coin. It isn't heads or tails until it falls. |
| z5 | OK 1.00 |  | Right now, Bitcoin's quantum future is still spinning. |
| z6 | OK 1.00 |  | I'm Thomas Archer, and this was Siphon Files. |

9 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| b1 | zero@4.5s p0.57 |
| b3 | billions@2.3s p0.44 |
| b5 | Now@0.0s p0.58 |
| c2 | Your@0.0s p0.48 |
| c4 | Bitcoin.@2.5s p0.55 |
| h5 | group@1.4s p0.47 |
| h7 | 5@1.3s p0.26 |
| i6 | And@0.0s p0.45 |
| m3 | Email@4.7s p0.46, games@5.1s p0.38 |
| s6 | Bitcoin@1.2s p0.40 |
| w1 | Now,@0.0s p0.47 |
| w3 | going@0.0s p0.53, going@2.8s p0.50 |
| w6 | 1@5.3s p0.44, earlier@11.6s p0.51 |
| w7 | and@3.0s p0.49 |
| x1 | Bitcoin@2.3s p0.52 |
| x3 | your@0.0s p0.58 |
| x5 | Bitcoin@2.7s p0.55 |
| z1 | Bitcoin?@2.1s p0.51 |
| z2 | earth@2.1s p0.52 |
