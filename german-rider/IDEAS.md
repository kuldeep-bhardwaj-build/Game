# German Rider — idea notes

Mode (25 Dec 2026, Kuldeep's direction): notes only. Record Kuldeep's ideas as he gives them, in his words where possible. No building, no finalising, no design invention by Muse until Kuldeep says to finalise what can be produced from the notes.

## Notes

<!-- Append dated entries below as Kuldeep provides them. -->

### Note 1 — basic idea (25 Dec 2026, 23:19 CET, Kuldeep's words)

> We can have a map of Potsdam in the game that's roughly similar to the actual map. Some of the places will be available for access and access to more places will open on clearing a previous level. Consider it's my first time in Germany as an international student and I don't know much German. I'll have to go to the essential places like supermarket, bus stand, train station, doctor, pharmacy, park, restaurant, and other places. There I'll have to converse with a person to get my work done, purchase, help, information. It starts like how naturally conversation happens in such places. We'll have to learn German sentences that are appropriate for the particular place. This is the basic idea.

Key elements as stated:
- Map of Potsdam, roughly similar to the actual map
- Some places accessible from the start; more places unlock on clearing a previous level
- Player persona: first time in Germany as an international student, doesn't know much German
- Essential places: supermarket, bus stand, train station, doctor, pharmacy, park, restaurant, and others
- At each place, converse with a person to get work done — purchase, help, information
- Conversations start as they naturally happen in such places
- Player learns German sentences appropriate to the particular place

## Muse proposal based on Note 1 alone (25 Dec 2026, not Kuldeep's design, not finalised)

Recommended build: browser prototype — stylised Potsdam map hub with place pins (locked/unlocked), one full level first (supermarket), then expand place by place.
- Level flow: mission (e.g. buy milk and bread) → natural NPC conversation → player picks/builds the appropriate German sentence → wrong choice = NPC confusion + hint cost, right choice advances → task completed → phrasebook recap of sentences learned → next place unlocks.
- Anti-guessing: word-tile sentence building and a recall round without options; English help available but costs stars.
- Tech: single-page HTML/JS, phone-friendly, no backend/accounts, progress in local storage, browser text-to-speech for German pronunciation.
- Explicitly not yet: real GPS map, 3D/walkable world, free-form AI NPC chat, speech-recognition scoring, multiplayer.
- Failure case: multiple-choice quiz in costume — player guesses, learns nothing. Hallucination case: pretty map + dialogue quiz that merely looks like a game. Boundary: too easy at A2+, too hard at zero German without fading English scaffolding.
- Scopes: A = map + supermarket only (smallest playable); B = all 7 named places, ~5-8 sentences each; C = walkable map/voice/city packs later only if A/B earn replay.

### Note 2 — Level 2 direction (25 Dec 2026, 23:39 CET, Kuldeep's words)

> For now for level 2, we will keep the places same but increase the length of the conversation

Interpretation implemented: same 7 places, Level 2 conversations longer (12 exchanges vs 7), with complications (sold out, delays, platform change, side effects, allergy) and heavier word-tile/recall share.

### Note 3 — Level 3 direction (26 Dec 2026, 00:12 CET, Kuldeep's words)

> For level 3 Keep the places same but increase the length of the conversation

Interpretation implemented: same 7 places, Level 3 conversations lengthened again (18 exchanges vs 12 in Level 2, 7 in Level 1), deeper complications and multi-part tasks.

### Note 4 — Level 4 direction (26 Dec 2026, 20:39 CET, Kuldeep's words)

> It's good. Let's build level 4 with even longer conversations.

Interpretation implemented: same 7 places, Level 4 conversations lengthened again (24 exchanges vs 18/12/7), two-part story arcs per place.

### Note 5 — Level 5 direction (26 Dec 2026, 20:55 CET, Kuldeep's words)

> I think for level 5 we'll go back to shorter conversations (for starters we can take 7) but have longer sentences (I.e., more context/word per sentence).

Interpretation implemented: same 7 places, Level 5 conversations back to 7 exchanges, but each player sentence is long and context-rich (subordinate clauses: weil/dass/ob/wenn/damit), built from phrase-chunk tiles.

### Note 6 — Level 6 direction (26 Dec 2026, 21:04 CET, Kuldeep's words)

> For level 6, keep everything same but increase the length of the sentence for the other person who I am conversating with.

Interpretation implemented: same as Level 5 (7 exchanges, long player sentences), but the NPC's sentences are now long and context-rich too — listening/reading comprehension load shifts to the other person.

### Note 7 — Level 7 direction (26 Dec 2026, 21:19 CET, Kuldeep's words)

> For level 7, keep a the sentences same but have mix of short and long sentences from the other person (not just long sentences)

Interpretation implemented: player sentences literally the same as Level 6; NPC lines replaced with a natural mix of short and long sentences.
Clarification same evening: "Keep the number of sentences same" — confirmed Level 7 kept at 7 exchanges per place (49 total), same as Levels 5–6; no change needed.

### Note 8 — Level 8 direction (26 Dec 2026, 21:23 CET, Kuldeep's words)

> For level 8 change the topic of conversation but keep other things same

Interpretation implemented: new conversation topic at each place; everything else same as Level 7 (7 exchanges, long player sentences, NPC short/long mix 28/21).

### Note 9 — Level 9 direction (26 Dec 2026, 21:33 CET, Kuldeep's words)

> For level 9 keep everything same but increase the conversation length to 12

Interpretation implemented: same topics/format as Level 8, conversations extended 7 → 12 exchanges (5 new exchanges inserted before each closing), NPC short/long mix kept in proportion.
Level 9 revision same evening (Kuldeep): "also make my sentences a mix of short and long according to the conversation requirements" — player sentences in Level 9 now mix short (greetings, confirmations, simple answers) and long (explanations with context), 5 short + 7 long per place.

### Note 10 — Level 10 direction (26 Dec 2026, 21:49 CET, Kuldeep's words)

> For level 10 keep everything same as revised level 9 but increase the length of conversation

Interpretation implemented: same as revised Level 9 (topics, both sides mix short/long), conversation length 12 → 18 exchanges (following the earlier 12→18 ladder; Kuldeep did not name a number).

### Note 11 — Complete overhaul (26 Dec 2026, 22:15 CET, Kuldeep's words)

> Now let's do some complete overhauling. Now let's keep 4 conversation lengths, 7, 12, 18, 24 and then the cycle repeats for next levels (from 7 to 24). For each level there's a different topic of conversation. The conversation will contain a mix of short and long sentences for both the player of the game as well as the other person in game. Use what we built earlier for inspiration and build with these new rules. Build 40 levels

Interpretation implemented: 40 levels, lengths cycle 7/12/18/24 (10 cycles), each level a different topic at one of the 7 Potsdam places, both sides mix short/long sentences. Previous Levels 1–10 version archived as german-rider-levels1-10.html.

### Note 12 — Location selection (26 Dec 2026, 22:51 CET, Kuldeep's words)

> Just one thing I missed from the original 10 levels we designed initially, is that in the 40 level game I could not select a particular location to have a conversation of that type. I want to have that feature in the new version of the game. Include it in your redesign

Included in overhaul/REDESIGN-135.md: tappable map pins/place cards open a place page listing its 5 conversations (topic, context stage, length, stars, lock); Journey mode (guided sequential path) + Place mode (free selection of any unlocked place/conversation); place visits also unlock by clearing previous visit at same place.

### Note 13 — Separate mode content + storyline (26 Dec 2026, 22:56 CET, Kuldeep's words)

> One more suggestion, if we're having two game modes, then keep the content for both modes separate i.e., the conversation in one mode should not be carry forward in other mode for more than 10% contextually. Also create a complete storyline for journey mode that goes starts from one point, covers all the locations as part of the story (when and as needed) and ends at another point. For the place mode you can describe some ideas as to how we can build it in contrast with the journey mode

Design in overhaul/STORYLINE-AND-MODES.md: ≤10% sentence overlap, 0 topic/character overlap, separate progress; Journey "One Year in Potsdam" 72 episodes, arrival at Hauptbahnhof → welcoming a new student + celebration dinner, all 27 places as plot needs; Place mode = practice sandbox, 135 conversations, rehearsal/length picker/complication toggle/needs-practice/daily challenge/mastery badges.

### Note 14 — Place mode expansion (26 Dec 2026, 23:03 CET, Kuldeep's words)

> This is good, I got an idea from your design for the place mode. We can include many different scenarios to practice on for each of the place. In place mode include even more places such as police station, airport, an electronic repair shop, a garage, and more such places that someone (in my position) may encounter in their daily life throughout two years. Include even more scenarios in place mode. The scenarios could be as wild as you can imagine, they could be general scenarios, they could be specific scenarios, they could be very niche scenarios. Include many edge cases in here.

Design in overhaul/PLACE-MODE-CATALOGUE.md: 45 places (27+18 new incl. airport, electronics repair, garage; police already in), 10 scenarios/place = 450 (5 Core + 3 Specific/Niche + 2 Wild/Edge), tagged/filterable, wild unlocks after core, build packs A/B/C.

### Note 15 — Build everything (26 Dec 2026, 23:05 CET, Kuldeep's words)

> Build everything (Journey + all Place packs)

Build started: Journey 72 episodes + Place 450 scenarios (45 places × 10), separate content ≤10% overlap, lengths cycle 7/12/18/24, short/long mix both sides, location selection. 40-level version archived german-rider-40-levels.html.

### Note 16 — Prototype accepted, use period, push to GitHub (27 Dec 2026, 00:30 CET, Kuldeep's words)

> This is a good enough prototype. I'll use it few times, maybe for a few days. Then I'll share my further suggestions about it. For now you can push this to GitHub.

Local git repo initialised, initial commit db8345d, 77 files, clean tree. GitHub repo german-rider does not exist; token cannot create repos (403 verified). Awaiting Kuldeep's choice: create private repo + token scope, or push into existing public Game repo.

Pushed 27 Dec 2026 at Kuldeep's direction as sub-repo german-rider/ inside public kuldeep-bhardwaj-build/Game (commit bed5e39, 77 files, read-back verified, Snake files untouched). Keep local and remote in sync.

### Note 17 — Mobile size + laptop layout fix (27 Dec 2026, 00:35 CET, Kuldeep's words)

> A problem I noticed with it is, due to its larger size, it's not opening in the mobile. See if something can be done to help that. It ran pretty well in the laptop. But there's an issue with that, the game was not designed for laptop's screen size in mind. See if there's something that can help with that too.

Fix V3.1: data packed compactly (core exchanges + shared filler pools, steps generated in browser, gzip+base64) — index.html 5.47 MB → 464 KB, content identical (verified: 72/450, 7,949 exchanges, overlap 5.92%/0.92%). Responsive layout: ≥900px two-column home/episode/place grids, conversation column capped 780px; ≥1280px three-column places. Mobile layout unchanged.
