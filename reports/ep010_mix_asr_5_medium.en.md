# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | OK 1.00 |  | Meet Ben. Ben isn't a real person. |
| a2 | OK 1.00 |  | He's built from the stories victims tell investigators, step by step, exactly as they describe it. |
| a3 | OK 1.00 |  | Ben runs a small hardware shop, two grown kids, a dog called Biscuit. Evenings on the sofa, phone in hand. |
| a4 | OK 1.00 |  | The text from the wrong number arrives on a Tuesday. |
| a5 | OK 1.00 |  | Oh, I'm so sorry, comes the reply. My name's Grace. Can I say, you seem really kind. |
| a6 | CHECK 0.96 | harbour → harbor | Grace has a lovely profile picture. She works in wine import. She sends photos of her lunch, her morning run, a sunset over a harbor. |
| a7 | OK 1.00 |  | And here's the strange part, for weeks, Grace never mentions money, not once. |
| a8 | OK 1.00 |  | Instead, she listens. She asks about his day. She laughs at his jokes. And she always replies within a minute. |
| a9 | OK 1.00 |  | She asks about Ben's shop. She remembers Biscuit's name. She says good morning, every single morning. |
| a10 | OK 1.00 |  | Investigators have a name for this stage. They call it fattening the pig. |
| a11 | OK 1.00 |  | Because the people running this scam have a name for their victims, they call them pigs. |
| b1 | OK 1.00 |  | Week 5. Grace mentions, almost in passing, that her uncle is a market analyst. |
| b2 | OK 1.00 |  | He has a little system, short trades, crypto, nothing dramatic, it paid for her new car. |
| b3 | OK 1.00 |  | She doesn't push. She just sends a screenshot of her profits and lets Ben ask the question himself. |
| b4 | OK 1.00 |  | Could I try it? |
| b5 | OK 1.00 |  | Of course, she says, but only with money you're comfortable losing. A scammer who tells you to be careful, that's what makes it feel safe. |
| b6 | OK 1.00 |  | Grace sends a link, not to an app store, to a website that looks exactly like a real trading platform. |
| b7 | CHECK 0.94 | licence → license | charts that move, a support chat, a logo, even a license number at the bottom of the page. |
| b8 | BAD 0.73 | thousand dollars → 000 | Ben starts small. $1,000. |
| b9 | BAD 0.76 | a hundred and forty → 140 | Three days later, the app says he's made 140. |
| b10 | OK 1.00 |  | And this is the move that makes the whole machine work. |
| b11 | OK 1.00 |  | Grace tells him to withdraw it, and the withdrawal goes through. Real money, back in his real bank account. |
| b12 | OK 1.00 |  | Now Ben has proof. The app is real. Grace is real. The system works. |
| c1 | BAD 0.75 | thousand → 000; thirty → 30 | So Ben puts in 10,000, then 30. |
| c2 | OK 1.00 |  | The numbers on the screen keep climbing, and they only ever climb. |
| c3 | OK 1.00 |  | There's a special event, Grace says. Bigger deposits, bigger returns. But only this week. |
| c4 | OK 1.00 |  | Ben moves his savings, then the money he'd put aside for the shop, then he borrows against the house. |
| c5 | CHECK 0.96 | profits → prophets | His daughter asks why he seems distracted. Ben doesn't tell her. Grace has said this is their little secret, until the prophets are big enough to surprise everyone. |
| c6 | CHECK 0.93 | point → ∅; dollars → ∅ | By week 12, the app says his account is worth $1.2 million. |
| c7 | BAD 0.86 | v i p → vip | Customer support sends him a message of congratulations. He's been upgraded to VIP. |
| c8 | OK 1.00 |  | Here's what Ben can't see. None of those numbers were ever real. |
| c9 | OK 1.00 |  | There was no trading, no uncle, no market, just a database, and someone on the other end typing in whatever number would keep Ben depositing. |
| c10 | OK 1.00 |  | Every dollar he sent left his account the moment it arrived, converted to a stablecoin, passed through a chain of wallets, gone. |
| d1 | CHECK 0.93 | thirteen → 13 | Week 13. Ben wants to take some profit out. A real amount this time. |
| d2 | CHECK 0.90 | twenty percent → 20 | The app says no. Withdrawals above a certain size need a 20% tax paid upfront. |
| d3 | BAD 0.83 | point → ∅; two hundred and forty thousand → 240 000 | That makes no sense, but 1.2 million is on the screen, and 240,000 to unlock it starts to feel reasonable. |
| d4 | OK 1.00 |  | He borrows it. He pays. |
| d5 | OK 1.00 |  | Then the account is frozen. Suspicious activity says the support chat. A verification fee will release it. |
| d6 | OK 1.00 |  | And Grace? Grace is worried about him. Grace says she'll help pay part of the fee. |
| d7 | OK 1.00 |  | That's the last thing she ever says. |
| d8 | CHECK 0.93 | fourteen → 14 | Week 14. The app stops loading. The number is disconnected. The profile picture is gone. |
| d9 | OK 1.00 |  | Ben has lost everything he sent and a good part of what he borrowed. |
| d10 | OK 1.00 |  | And then, a few weeks later, a new message arrives. A company that says it can recover stolen crypto, for a fee. |
| d11 | BAD 0.89 | f b i → fbi | The FBI warns about exactly this. Recovery scams are one more way to take whatever is left. |
| e1 | OK 1.00 |  | So who was Grace? |
| e2 | OK 1.00 |  | Here's the part most videos about this scam skip. |
| e3 | OK 1.00 |  | Grace was a script, a character written in a manual with a stolen photo played in shifts. |
| e4 | OK 1.00 |  | and the person typing her messages to Ben may have answered a job ad. Customer service. Good salary. Flights paid. |
| e5 | OK 1.00 |  | They landed in Cambodia or Myanmar or Laos and were driven to a compound, high walls, barbed wire, guards. |
| e6 | OK 1.00 |  | Their passport was taken, their debt for the flight kept growing, and every day, they had a target to hit. |
| e7 | CHECK 0.97 | thirty → 30 | On their desk there's a manual, day one say this, day 10, mention the uncle, day 30, the special event. Ben's whole story was written before he ever replied. |
| e8 | OK 1.00 |  | The United Nations Human Rights Office says hundreds of thousands of people have been trafficked into these compounds. |
| e9 | OK 1.00 |  | Nearly three-quarters of the survivors it interviewed had never heard of these places before. They were inside one. |
| e10 | OK 1.00 |  | Ben was robbed by someone who was also a prisoner. |
| f1 | BAD 0.82 | twenty twenty five → 2025; jee → ji | In October 2025, prosecutors in New York unsealed an indictment against a man named Chen Ji. |
| f2 | CHECK 0.95 | an → and | chairman of the Prince Group, banks, real estate and airline, philanthropy, one of the biggest business names in Cambodia. |
| f3 | CHECK 0.94 | labour → labor | Prosecutors allege that behind the towers, Prince Group ran at least 10 forced labor scam compounds. |
| f4 | BAD 0.86 | twelve hundred and fifty → one 250 | The indictment includes a photo of a phone farm, racks of around 1,250 phones, each one a fake person. |
| f5 | CHECK 0.90 | thirty → 30; dollars → ∅ | According to prosecutors, Chen once boasted that the operation was making $30 million a day. |
| f6 | BAD 0.53 | one hundred and twenty seven thousand two hundred and seventy one → 127 271; fifteen → 15; dollars → ∅ | and the government moved to forfeit 127,271 Bitcoin, about $15 billion. |
| f7 | OK 1.00 |  | the largest forfeiture action in the history of the U.S. Justice Department. |
| f8 | BAD 0.77 | twenty twenty six → 2026; jee → ji | In January 2026, Cambodia arrested Chen Ji and sent him to China. |
| f9 | BAD 0.88 | nom pen → phnom penh | Prince Bank, the group's own bank in Phnom Penh, is being liquidated by Cambodia's central bank. |
| f10 | CHECK 0.96 | jee → ji | Prince Group denies any wrongdoing. As of the date this video was made, the American charges against Chen Ji are still only allegations. |
| g1 | OK 1.00 |  | Ben is one story. Now multiply it. |
| g2 | BAD 0.72 | twenty twenty five → 2025; sixty one thousand → 61 000; point → ∅; dollars → ∅ | In 2025, Americans filed more than 61,000 complaints about crypto investment scams. $7.2 billion. Gone. |
| g3 | OK 1.00 |  | And that's only the people who reported it in one country. |
| g4 | BAD 0.84 | eighty eight → 88; a hundred and fourteen → 114; dollars → ∅ | The United Nations estimates scams cost victims across East and Southeast Asia, Australia and New Zealand between $88 and $114 billion in a single year. |
| g5 | OK 1.00 |  | And the money doesn't sit still. It moves through stablecoins, through chains of fresh wallets, through bank accounts rented from people who never ask questions, until it looks clean. |
| g6 | BAD 0.75 | f b i → fbi; thousand seven hundred and eighty → 780 | The FBI now calls victims before the scam finishes. Last year, it reached 3,780 of them. |
| g7 | BAD 0.86 | seventy eight percent → 78 | and 78% didn't know they were being scammed. They thought they were investing. |
| h1 | BAD 0.89 | fourteen → 14 | So how do you spot Grace before week 14? |
| h2 | OK 1.00 |  | a stranger who keeps the chat going after a wrong number and is unusually warm about it. |
| h3 | OK 1.00 |  | Someone who never ever does a live video call. |
| h4 | OK 1.00 |  | an investment app that isn't in an official store, or a website you were sent a link to. |
| h5 | OK 1.00 |  | Profits that only go up. Real markets don't do that. |
| h6 | OK 1.00 |  | and above all any fee or tax you must pay before you're allowed to take out your own money. |
| h7 | OK 1.00 |  | A real platform takes its fees from your balance. Only a scam asks you to send more. |
| h8 | BAD 0.88 | f b i → fbi; i c three dot → ic3 | And if you've already sent money, don't pay a single fee to get it back. Stop, keep every message, and report it to the police, or in America, to the FBI at IC3.gov. |
| k1 | OK 1.00 |  | Somewhere right now, in a room with no windows, a phone is buzzing. |
| k2 | OK 1.00 |  | Someone who didn't choose to be there is typing the same message to the next number on the list. |
| k3 | OK 1.00 |  | Hi David, are we still on for golf on Saturday? |
| k4 | OK 1.00 |  | If that text ever reaches you, you already know who's on the other end. |
| k5 | OK 1.00 |  | You don't have to be polite, just don't reply. |
| k6 | OK 1.00 |  | This is siphon files. |
| t1 | OK 1.00 |  | It starts with a text from a number you don't know. |
| t2 | OK 1.00 |  | Hi David. Are we still on for golf on Saturday? |
| t3 | OK 1.00 |  | You're not David, so you do the polite thing, you tell them they've got the wrong number. |
| t4 | OK 1.00 |  | and that one polite reply is how one of the most profitable scams in the world finds you. |
| t5 | BAD 0.80 | f b i → fbi; point → ∅; dollars → ∅ | Last year, Americans told the FBI they lost $7.2 billion to it. |
| t6 | OK 1.00 |  | and the person who sent that text, they might not be free to leave the room they're sitting in. |

30 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a5 | Oh,@0.0s p0.12 |
| a6 | wine@2.9s p0.45 |
| a11 | pigs.@4.0s p0.57 |
| b5 | Of@0.0s p0.54 |
| b8 | Ben@0.0s p0.31, starts@0.4s p0.20 |
| d3 | starts@6.1s p0.46 |
| d5 | Then@0.0s p0.54, says@2.8s p0.60 |
| e3 | with@2.9s p0.55 |
| e7 | day@1.9s p0.50, 10,@3.4s p0.49 |
| f2 | chairman@0.0s p0.21 |
| f4 | 1@4.0s p0.53 |
| f7 | U@2.4s p0.58 |
| g4 | estimates@1.0s p0.52 |
| h3 | Someone@0.0s p0.58 |
| k1 | Somewhere@0.0s p0.48 |
| k2 | is@1.7s p0.58 |
| t4 | and@0.0s p0.49, one@1.9s p0.15 |
