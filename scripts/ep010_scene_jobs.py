"""Scene illustrations for ep. 010 (Z-Image, flat cartoon). Character B in every scene that has him."""
import json
CH = ("the mascot: a cartoon man with a perfectly round head, warm orange skin, big oval white eyes with black pupils, "
      "thick black eyebrows, a wide expressive mouth, no hair, a navy blue crew-neck sweater, thin black rubber-hose arms "
      "and legs, round black shoes")
STYLE = (" Flat 2D cartoon illustration for an animated YouTube explainer, thick clean black outlines of even width, bold flat "
         "solid colours with no gradients and no texture, simple rounded shapes, big expressive cartoon faces, clean vector look, "
         "16:9 wide composition with the subject centred, no text, no letters, no numbers, no logos, no watermark.")
S = [
 ("s01_coin_flip", "{ch} flipping a shiny gold coin high into the air with his thumb, the coin spinning above his head with motion lines, he looks up curious, plain warm yellow background"),
 ("s02_magnifier_atoms", "{ch} peering through a giant magnifying glass at tiny glowing blue and pink spheres floating in the air, amazed face, plain soft teal background"),
 ("s03_claw_coin", "{ch} hugging a big gold coin to his chest, terrified, while a huge dark mechanical claw with glowing blue lights reaches down toward the coin from the top of the frame, dark purple background"),
 ("s04_quantum_machine", "{ch} standing small in front of an enormous golden quantum computer that looks like a tiered chandelier of gold plates and coiled tubes, mouth open in wonder, deep navy background"),
 ("s05_rocket_myth", "{ch} daydreaming in a thought bubble: a grey office computer tower strapped to a rocket blasting off, he smiles naively, plain light blue background"),
 ("s06_sofa_laptop", "{ch} relaxing happily on a red sofa playing a video game on a laptop, while a giant golden quantum computer stands confused in the corner of the living room with a sad face drawn on it, cosy flat room"),
 ("s07_boat_motorway", "{ch} sitting in a small wooden rowing boat stuck in the middle of a busy motorway full of cartoon cars, cars beeping around him, embarrassed face, sunny day"),
 ("s08_boat_island", "{ch} rowing a small wooden boat towards a tiny tropical island with a glowing treasure, while a cartoon car is stuck on the beach behind him, calm turquoise sea"),
 ("s09_tiny_switches", "{ch} shrunk to tiny size, standing on a green circuit board inside a laptop surrounded by endless rows of tiny light switches, flipping one switch with both hands, glowing lights"),
 ("s10_coin_on_table", "{ch} leaning on a wooden table and pointing at a single gold coin lying flat on the table, explaining face, plain mustard background"),
 ("s11_space_coins", "{ch} floating in deep space surrounded by hundreds of spinning gold coins and swirling galaxies, mind blown, stars everywhere"),
 ("s12_many_arms_doors", "a cartoon machine with a hundred long robotic arms opening every door at once along a very long corridor of colourful doors, {ch} watching with a big hopeful grin"),
 ("s13_peek_coin", "close-up of {ch} peeking over the edge of a table at a gold coin that has just fallen flat, one eye wide, plain coral background"),
 ("s14_lottery_drum", "{ch} turning the handle of a giant lottery drum full of thousands of coloured balls and pulling out a single ball, shrugging with a disappointed face, plain lilac background"),
 ("s15_linked_coins_hills", "{ch} standing on a green hilltop holding one glowing gold coin, while far away on a distant mountain another identical glowing coin floats, a thin glowing golden thread connecting the two coins across the valley, sunset sky"),
 ("s16_coin_web_city", "a huge glowing web of connected gold coins stretched over a cartoon city skyline at night, {ch} on a rooftop looking up in awe"),
 ("s17_pond_ripples", "{ch} standing on a small wooden jetty dropping two pebbles into a calm pond, two sets of circular ripples spreading and overlapping, plain flat green landscape"),
 ("s18_coins_land", "dozens of gold coins landing on a long table and almost all of them showing the same side, {ch} cheering with both arms up, confetti, plain orange background"),
 ("s19_gamer_trophy", "{ch} holding a big gold trophy next to a laptop showing a colourful game, while a giant golden quantum computer sits sadly beside him with a small participation ribbon, plain blue background"),
 ("s20_filing_cabinets", "{ch} lost inside an endless maze of tall grey filing cabinets, pulling open a drawer with a torch, overwhelmed face"),
 ("s21_molecules_lab", "{ch} in a white lab coat holding a big colourful ball-and-stick molecule model, beside a giant medicine bottle and a giant battery, bright laboratory"),
 ("s22_padlock_crack", "a giant shiny steel padlock with a long crack running across it, small pieces falling off, {ch} watching from the side with hands on his cheeks in shock, dark red background"),
 ("s23_fridge_chandelier", "{ch} wearing a woolly hat and scarf, shivering with ice on his eyebrows, looking into a giant open fridge where a golden quantum computer chandelier hangs inside, frost and cold mist"),
 ("s24_truck_rumble", "{ch} tiptoeing nervously past a table covered with spinning coins while a big delivery truck rumbles past the window outside, some coins wobbling, cosy room"),
 ("s25_coins_holding_hands", "a group of small wobbly gold coins with tiny arms holding hands and standing on each other's shoulders to form one big strong coin, {ch} giving a thumbs up, plain mint background"),
 ("s26_cobweb_supercomputer", "a huge old supercomputer covered in cobwebs, dust and a long grey beard, next to a tall pile of calendars, while a small golden quantum chip beside it holds a stopwatch, {ch} laughing"),
 ("s27_two_keys", "{ch} holding a tiny golden key hidden behind his back with one hand while proudly showing a big silver key on a display stand with the other hand, plain teal background"),
 ("s28_one_way_street", "a long one-way street with huge white arrows painted on the road all pointing forward, {ch} trying to walk backwards against the arrows looking exhausted, city buildings"),
 ("s29_wall_coins", "a giant brick wall forming a circle around a big pile of gold coins, {ch} sitting relaxed on top of the wall, sunny sky"),
 ("s30_wrong_way_machine", "a futuristic golden machine on wheels driving the wrong way down a one-way street against huge white arrows, {ch} jumping aside in shock"),
 ("s31_coin_envelope", "a gold coin sealed inside a thick envelope with a big red wax seal shaped like a fingerprint, {ch} holding the envelope proudly, plain peach background"),
 ("s32_shop_counter", "{ch} at a shop counter opening a sealed envelope and handing over a gold coin to a smiling cartoon shopkeeper, the envelope now open"),
 ("s33_attic_chest", "an old dusty treasure chest full of gold coins standing open in a dark attic with cobwebs, a beam of light from a small window, {ch} peeking in from the attic stairs"),
 ("s34_searchlight_chests", "a dark field at night dotted with open treasure chests full of coins, a big searchlight sweeping across them from a shadowy golden machine on a hill, {ch} hiding behind a bush"),
 ("s35_crystal_padlock", "{ch} holding up a new transparent crystal padlock that glows blue next to an old rusty padlock, proud smile, plain light grey background"),
 ("s36_builders_vault", "{ch} wearing a yellow hard hat with a team of cartoon builders assembling a giant new round vault door on a construction site, cranes, sunny"),
 ("s37_race_track", "a race track: on one lane {ch} and cartoon builders carrying a giant vault door and running, on the other lane a half-built golden machine rolling forward slowly, a finish line ahead, stadium crowd"),
 ("s38_empty_lab_small", "a big empty laboratory with a small golden quantum computer in the middle that is far too small, {ch} holding a tape measure next to a chalk outline on the floor showing a much bigger machine, plain light blue"),
 ("s39_sunset_coin", "{ch} sitting on a wooden table at sunset watching a single gold coin still spinning on the table beside him, calm thoughtful face, warm orange and purple sky through a window"),
]
jobs = {"style": STYLE, "resolution": "2048x1152 ( 16:9 )",
        "images": [{"id": i, "seed": 2000 + n, "prompt": p.format(ch=CH)} for n, (i, p) in enumerate(S)]}
json.dump(jobs, open("illustrations/ep010/scenes_v1.json", "w"), indent=1)
print(len(S), "scenes")
