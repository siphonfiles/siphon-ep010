# Ep. 010 — Can Quantum Computers Steal Your Bitcoin? (draft v1, 6 Dec 2026)

Animated explainer, flat 2D cartoon. Narration: Thomas (voice only). Facts: `research/ep010-quantum-facts.md`.
Motif: the spinning coin (opens and closes the video). Our mascot is the viewer's stand-in.

## Cold open
c1. Flip a coin. While it's spinning in the air, is it heads or tails?
c2. Your instinct says it's already one of them. You just don't know which yet.
c3. A quantum computer is built on the idea that, for very small things, that instinct is wrong.
c4. That idea is why some people now worry about their Bitcoin. One day, it could be taken by a machine that never needed a password.
c5. So, can a quantum computer steal your Bitcoin? By the end of this video, you'll know what it can do, what it can't, and how close it really is.
c6. I'm Thomas Archer, the AI narrator of Siphon Files. Everything here is as of December 2026.

## 1. The myth
m1. Let's start with the biggest myth.
m2. You've probably heard that a quantum computer is just a much faster computer, one that tries every answer at the same time.
m3. It isn't. For almost everything you do, your laptop is faster, cheaper and better. Email, games, this video: a quantum computer would be terrible at all of them.
m4. It's not a faster car. It's more like a boat. Useless on a motorway, but there are places only a boat can reach.
m5. To find those places, we first need to see how a normal computer thinks.

## 2. Bits
b1. Inside your laptop there are billions of tiny switches. Each one is either off or on. Zero or one. That's a bit.
b2. Every photo, every message, everything you've ever seen on a screen, is just a very long row of those zeros and ones.
b3. A normal computer is brilliant at flipping them, billions of times a second, one step after another.
b4. Think of each bit as a coin lying flat on a table. Heads or tails. Nothing in between.
b5. Now pick the coin up and spin it.

## 3. Qubits
q1. A qubit is the spinning coin.
q2. While it spins, it isn't heads and it isn't tails. It's a blend of both, with a certain chance of landing either way. Physicists call this superposition.
q3. Here's where it gets interesting. One coin on the table holds one answer. Two spinning coins hold a blend of four. Three hold eight.
q4. Every coin you add doubles it. With three hundred spinning coins, the blend covers more possibilities than there are atoms in the observable universe.
q5. That's where the myth comes from. It sounds as if the machine is checking all of them at once.
q6. But there's a catch.

## 4. Looking at the coin
l1. The moment you look at a spinning coin, it falls.
l2. Measure a qubit and you get a plain zero or a plain one. The blend is gone.
l3. So if you load a quantum computer with every possible answer and simply look, you get one random answer. That's no better than guessing.
l4. Your laptop can show you everything in its memory, as often as you like. A quantum computer gives you one result, and the rest is lost.
l5. So how does it ever find the right answer? It needs two more tricks.

## 5. Entanglement
e1. The first one is entanglement.
e2. Imagine two coins linked in a very strange way. Spin them, carry them apart, and the moment one lands heads, you know how the other one landed.
e3. In your laptop, two switches only affect each other if something connects them. Entangled qubits behave like a single system, even when they're apart.
e4. That lets a quantum computer build huge, connected patterns instead of separate coins. But on its own, it still can't pick out the right answer.

## 6. Interference
i1. The real trick is interference.
i2. Picture waves on a pond. When two crests meet, the wave grows taller. When a crest meets a trough, they cancel out, and the water goes flat.
i3. A quantum algorithm is a carefully designed set of steps. It makes the wrong answers cancel each other out, and the right answer add up.
i4. So when the coins finally fall, they're very likely to land on the answer you wanted.
i5. That's the honest version. It doesn't try everything at once. It arranges the odds so that the right answer wins.
i6. And that only works for problems with a special hidden structure. Which brings us to the scoreboard.

## 7. The scoreboard
s1. Let's put the two machines side by side.
s2. Browsing, spreadsheets, video, games: your laptop wins, and it isn't close.
s3. Searching a huge, unsorted list: the quantum computer is faster, but only a little. If your laptop needs a million steps, the quantum computer needs about a thousand. Useful, not magic.
s4. Simulating molecules, to design new medicines and batteries: this is where quantum computers could genuinely win, because molecules follow the same quantum rules.
s5. And breaking certain kinds of encryption: in theory, a large quantum computer wins by a mile.
s6. That last one is why Bitcoin holders are nervous.

## 8. How big are they today?
h1. So how big are these machines today?
h2. Your laptop holds billions of transistors, and it sits happily on your desk at room temperature.
h3. A quantum computer looks like a golden chandelier hanging inside a giant fridge. The chip is cooled to about a hundredth of a degree above absolute zero. That's colder than outer space.
h4. Even then, a tiny vibration or a stray bit of heat can knock the coins over mid-spin. Errors are the biggest problem in the whole field.
h5. To fight them, engineers group many fragile physical qubits into one reliable logical qubit.
h6. As of December 2026, the best machines have around a thousand physical qubits, and at most about a hundred logical ones.
h7. You may have seen the headline: five minutes for a quantum chip, ten septillion years for a supercomputer. That was Google's Willow chip, and the result is real.
h8. But the task was a benchmark chosen to be hard for normal computers. Google itself says it has no practical use yet.

## 9. Bitcoin's wall
w1. Now, Bitcoin.
w2. Your coins are protected by a pair of keys: a private key that only you know, and a public key that can be shown to the world.
w3. Going from the private key to the public key is easy. Going backwards would take every normal computer on Earth longer than the age of the universe.
w4. That one-way street is the wall around your coins.
w5. A quantum computer running something called Shor's algorithm could, in principle, drive the wrong way down that street. Give it a public key, and it works out the private key.
w6. How big would it need to be? In March 2026, researchers at Google estimated about twelve hundred logical qubits, and fewer than half a million physical ones. That's far fewer than earlier estimates.
w7. Compare that with today: about a hundred logical qubits, and around a thousand physical ones. The gap is still huge. But it's shrinking, and the estimates keep falling.

## 10. Which coins are exposed
x1. Here's the part most people miss. Not every bitcoin is equally exposed.
x2. If your public key has never appeared on the blockchain, a quantum computer has nothing to attack. Your key is hidden behind a kind of fingerprint, called a hash, and quantum computers can't reverse that in any useful way.
x3. Your public key only shows up when you spend.
x4. But some coins already show theirs: very old addresses from Bitcoin's early years, including coins attributed to Satoshi Nakamoto, and addresses that people have used more than once.
x5. The analytics firm Glassnode counts about six million bitcoin in that situation. Roughly thirty percent of all the coins in existence.
x6. Those are the coins a future quantum computer would go after first.

## 11. The race
r1. So is anyone fixing this?
r2. In 2024, America's standards agency, NIST, published the first encryption standards designed to resist quantum computers.
r3. Google says it will move its own systems over by 2029.
r4. For Bitcoin, a proposal called BIP 360 would add a new kind of address built for this. It was accepted into Bitcoin's official list of proposals in February 2026. As of December 2026, it's still a draft.
r5. One of its authors estimates that moving all of Bitcoin across could take about seven years, once people agree.
r6. That's the real race. Not a machine that appears overnight, but whether the upgrade finishes before the machine is ready.

## Ending
z1. So, can a quantum computer steal your Bitcoin?
z2. Today, no. No machine on Earth is anywhere near big enough.
z3. One day, possibly. But only the coins whose public keys are already out in the open, and only if Bitcoin doesn't upgrade in time.
z4. Remember the spinning coin. It isn't heads or tails until it falls.
z5. Right now, Bitcoin's quantum future is still spinning.
z6. I'm Thomas Archer, and this was Siphon Files.
