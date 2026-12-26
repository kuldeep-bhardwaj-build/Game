# German Rider

Status: selected 25 Dec 2026 in the Game dev projects side chat. Notes-only mode: Kuldeep provides his own design ideas, Muse records them in IDEAS.md. No building or finalising until Kuldeep says to finalise what can be produced from the notes.

## Agreed prototype constraints (Muse proposal, 25 Dec)
- Browser-first, free/open-source through prototype
- One core loop, ~3-minute session
- No accounts or backend for v1
- Pass test is costly behaviour (replay, return next day, share), not praise
- Failure case to guard against: flashcards in a delivery costume

## Design intake (Kuldeep to provide, any format)
- Core loop: what the player does moment to moment
- How German is the mechanic, not decoration (A1 → A2 escalation)
- Win/lose/score conditions
- Session length and difficulty ramp
- Look and feel references, if any
- What is explicitly out of scope for v1

## Parked alternatives (Muse proposals, 25 Dec)
- Element Merge — chemistry merge puzzle; stronger business candidate (JEE/NEET revision spend)
- Founder: Buying Intent — decision simulation; later, after framework validation

## Prototype v0.1 (built 25 Dec 2026, at Kuldeep's direction)
- `index.html` — standalone, no external dependencies, phone-first.
- Stylised Potsdam map (Havel, Sanssouci, Griebnitzsee, Babelsberg) with 7 place pins; supermarket open, rest locked in chain.
- Supermarket level: 7-step natural conversation (greet → find milk → find bread → thank → pay by card → bag → goodbye recall). Mix of sentence choice and word-tile sentence building; English help costs stars; 🔊 German text-to-speech; phrasebook recap; clearing unlocks Bus Stand pin (level not yet built).
- Progress/stars saved in browser local storage.
- Verified: JS syntax check, data checks (exactly one correct option per choice step, tile answers match phrasebook), zero external references. Not screenshot-verified (no headless browser on VM) — Kuldeep's playtest is the visual check.
- Next, pending his verdict: Bus Stand level, then remaining places (scope B).

## v0.2 — Bus Stand (25 Dec 2026)
- Kuldeep's verdict on v0.1: "It's a usable prototype." Directed: work on the bus stand.
- Engine generalised to per-level data (mission, scene, steps, clear line); stars now tracked per level, total in HUD; old v0.1 progress migrates.
- Bus Stand level: 7 exchanges — ask if bus goes to Hauptbahnhof → journey duration (tiles) → destination → ticket (tiles) → pay by card → where to get off (tiles) → thank/goodbye recall. Clearing unlocks Train Station pin (level not yet built).
- Verified: JS syntax, both levels' data checks, zero external refs. Visual check again via Kuldeep's playtest.

## v1.0 — all 7 places (25 Dec 2026)
- Kuldeep directed: build all remaining places. Train Station, Doctor, Pharmacy, Park, Restaurant added; full unlock chain Supermarket → Bus Stand → Train Station → Doctor → Pharmacy → Park → Restaurant.
- Each level: 7 exchanges, natural NPC opening, choice → word-tile building → recall; later levels deliberately reuse earlier sentences as recall (spaced repetition: pay-by-card, thank-you, goodbye variants).
- Cumulative phrasebook screen from map (earned sentences grouped by place, deduplicated: 49 exchanges, 43 unique sentences, 🔊 TTS).
- All-cleared map state ("Potsdam conquered"), per-level stars + total.
- Verified: JS syntax, data checks for all 7 levels, zero external refs. Visual check via Kuldeep's playtest.

## Level 2 (25 Dec 2026, Kuldeep's Note 2)
- Same 7 places, conversations lengthened 7 → 12 exchanges each (84 exchanges, 76 unique sentences; tile/recall share higher).
- Complications per place: supermarket sold-out milk + cheaper rice; bus transfer + missed-stop guard; train delay + platform change + seat reservation; doctor follow-up + sick note; pharmacy out-of-stock alternative + side effects + opening hours; park reunion + coffee invitation; restaurant reservation + nut allergy + dessert + tipping ("Stimmt so").
- Level 1/2 toggle on map; a place's Level 2 opens after its Level 1 clear, chain sequential within Level 2; stars/progress separate per tier, phrasebook cumulative across tiers.
- Verified: JS syntax, data checks both tiers, zero external refs.

## Level 3 (26 Dec 2026, Kuldeep's Note 3)
- Same 7 places, conversations lengthened again 12 → 18 exchanges each (126 exchanges, 113 unique sentences; cumulative phrasebook across L1–L3: 165 unique).
- Deep multi-part tasks: supermarket cooking-for-friends + Pfand deposit + failed card; bus lost umbrella + Fundbüro + Monatskarte; train missed train + connection + luggage lockers; doctor blood results + referral + vaccination + rescheduling; pharmacy expired prescription + ordering + Notdienst; park picnic + palace tour + student discount + rain shelter; restaurant window table + wrong dish + booking next week.
- Tier engine generalised (1/2/3 toggle; each tier opens per place after previous tier clear; stars/progress per tier; phrasebook cumulative).
- Verified: JS syntax, data checks all tiers (7/12/18 steps), zero external refs.

## Level 4 (26 Dec 2026, Kuldeep: "It's good. Let's build level 4 with even longer conversations")
- Same 7 places, conversations lengthened again 18 → 24 exchanges each (168 exchanges, 143 unique sentences; cumulative L1–L4: 427 exchanges, 232 unique phrasebook sentences).
- Full story arcs: supermarket dinner party + spoiled-milk refund; bus ticket inspection (app won't load) + diversion; train Hamburg trip + occupied seat + delay refund; doctor full check-up + lifestyle/stress + India travel vaccination; pharmacy travel medicine kit; park running group + university invitation; restaurant birthday dinner + cold food + split bill.
- Four-way tier toggle; each tier opens per place after previous tier clear; stars/progress per tier; phrasebook cumulative.
- Verified: JS syntax, data checks all tiers (7/12/18/24 steps), zero external refs.

## Level 5 (26 Dec 2026, Kuldeep's Note 5)
- Direction change: back to shorter conversations (7 exchanges per place, 49 total) but longer sentences with more context/words per sentence.
- Measured: Level 5 player sentences average 12.0 words vs ~4.9–5.1 in Levels 1–4. Subordinate clauses throughout (weil/dass/ob/wenn/damit/obwohl/bis/um…zu); tiles are phrase chunks instead of single words so long sentences stay buildable.
- Cumulative L1–L5: 476 exchanges, 281 unique phrasebook sentences. Tier opens per place after Level 4 clear.
- Verified: JS syntax, data checks all tiers (7/12/18/24/7 steps), zero external refs.

## Level 6 (26 Dec 2026, Kuldeep's Note 6)
- Everything same as Level 5 (7 exchanges, long player sentences avg 12.1 words), but the other person's sentences are now long too: NPC lines average 17.1 words vs 5.8 in Level 5 (and ~5 in Levels 1–4), with subordinate clauses, conditions and details the player must parse.
- Cumulative L1–L6: 525 exchanges, 292 unique phrasebook sentences. Tier opens per place after Level 5 clear. Tier toggle wraps 3 per row.
- Verified: JS syntax, data checks all tiers (7/12/18/24/7/7 steps), zero external refs.

## Level 7 (26 Dec 2026, Kuldeep's Note 7)
- Player sentences literally identical to Level 6 (verified programmatically); NPC lines replaced with a natural mix: 28 short (≤7 words) + 21 long (≥12 words), NPC average 9.8 words (vs 17.1 all-long in L6, 5.8 all-short in L5).
- Cumulative L1–L7: 574 exchanges; phrasebook stays 292 unique (same player sentences by design). Tier opens per place after Level 6 clear.
- Verified: JS syntax, data checks all tiers (7/12/18/24/7/7/7 steps), zero external refs.

## Level 8 (26 Dec 2026, Kuldeep's Note 8)
- New conversation topic at each place, everything else same as Level 7 (7 exchanges, long player sentences avg 10.7 words, NPC mix 28 short + 21 long, avg 9.5 words).
- Topics: supermarket home delivery + loyalty card; bus night buses after late shifts; train bike ticket + group ticket; doctor hay fever + allergy test; pharmacy blood-pressure check + generic medicine; park community garden; restaurant catering for a university event.
- Cumulative L1–L8: 623 exchanges, 341 unique phrasebook sentences. Tier opens per place after Level 7 clear.
- Verified: JS syntax, data checks, zero external refs.

## Level 9 (26 Dec 2026, Kuldeep's Note 9)
- Everything same as Level 8 (same topics, long player sentences, NPC short/long mix) but conversation length 7 → 12 exchanges per place (84 total). Five new exchanges inserted before each closing, continuing the topic (delivery time slots/coupons, night-bus button/app, bike reservation/lift, eye drops/pollen, home BP device/diary, watering rota/harvest, drinks/leftovers).
- NPC mix ratio preserved exactly: 49 short + 35 long (7+5 per place), NPC avg 9.1 words, player avg 10.3.
- Cumulative L1–L9: 707 exchanges, 376 unique phrasebook sentences. Tier opens per place after Level 8 clear.
- Verified: JS syntax, data checks all tiers, zero external refs.
- Level 9 revision (26 Dec, Kuldeep): player's sentences also mix short and long according to conversation requirements — short for greetings/confirmations/simple answers (37 short ≤7 words), long where context must be explained (43 long ≥9 words), player avg 8.1 words. NPC mix unchanged (49 short + 35 long). Cumulative phrasebook now 396 unique.

## Level 10 (26 Dec 2026, Kuldeep's Note 10)
- Same as revised Level 9 (topics, both sides mix short/long), conversation length 12 → 18 exchanges per place (126 total; number chosen following earlier 12→18 ladder, Kuldeep did not name one). Six new exchanges inserted before each closing.
- Mix preserved: player 58 short + 62 long (avg 8.0 words), NPC 70 short + 55 long (avg 9.0).
- Cumulative L1–L10: 833 exchanges, 438 unique phrasebook sentences. Tier opens per place after Level 9 clear.
- Verified: JS syntax, data checks all tiers, zero external refs.

## Overhaul — 40 levels (26 Dec 2026, Kuldeep's Note 11)
- Complete overhaul per new rules: 40 levels, conversation lengths cycle 7 → 12 → 18 → 24 (10 cycles), each level a different topic at one of the 7 Potsdam places, both player and NPC mix short and long sentences.
- Structure per level: 6 hand-written core exchanges for the topic (opening, simple Q&A, complication, explanation, detailed info, closing) + contextual filler exchanges to reach the level length. Choice/tiles alternate; English help costs a star; sequential unlock; stars per level; cumulative phrasebook from cleared levels; Potsdam map retained.
- Measured: 610 exchanges; player 305 short + 305 long; NPC 300 short + 288 long; 271 unique player sentences (filler frames repeat across levels by design, phrasebook dedupes).
- Previous Levels 1–10 version archived as german-rider-levels1-10.html. New progress stored separately (germanRider40).
- Source: overhaul/topics-1..4.json + overhaul/assemble.py + overhaul/template.html. Verified: JS syntax, all lengths/topics/mix checks, zero external refs.

## V3 — Journey + Place Mode, everything built (26 Dec 2026, Kuldeep's Notes 11–15)
- Journey Mode "One Year in Potsdam": 72 episodes, 5 acts + finale, arrival at Hauptbahnhof → welcoming a new student + celebration dinner; recurring characters; story intro/outro cards; sequential unlock; lengths cycle 7/12/18/24; 1,098 exchanges.
- Place Mode: 45 places × 10 scenarios = 450 (5 Core + 3 Niche + 2 Wild/Edge per place), location selection via place list/search/filters/random; Core open, Niche after 3 Core, Wild after 5 Core; mastery badge per place; 6,851 exchanges.
- Separate content verified: 0 shared topics, shared player sentences 26 = 5.92% of Journey pool / 0.92% of Place pool (≤10% rule); separate stars/badges/phrasebooks per mode.
- Both sides mix short/long in every conversation (checked); choice/tiles alternate; English help costs a star; TTS; standalone single file.
- Sources: overhaul/content/batch-*.json (522 conversations), manifest.json, assemble2.py, template2.html. Archives: german-rider-40-levels.html, german-rider-levels1-10.html.

## V3.1 — Mobile size + laptop layout (27 Dec 2026)
index.html packed from 5.47 MB to 464 KB (compact core+filler data, gzip+base64, steps generated in browser; content identical, verified). Responsive ≥900px/≥1280px layouts for laptop; mobile unchanged. Build: overhaul/assemble3.py + template3.html.
