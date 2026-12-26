# German Rider — Redesign: All Places, 135 Levels
(Proposed 26 Dec 2026 at Kuldeep's direction: include all places from all three tiers,
at least 5 levels per place, keeping the 40-level game's principles/rules.)

## Rules carried over (unchanged)
- Conversation lengths cycle **7 → 12 → 18 → 24** exchanges.
- **Different topic every level** (135 unique topics).
- **Mix of short and long sentences for both player and NPC** in every conversation.
- Potsdam map, places unlock as previous levels are cleared.
- Player: new international student, little German, conversing naturally at essential
  places to get work done / purchases / help / information.
- Choice + phrase-chunk tiles alternate; English help costs a star; 🔊 German TTS;
  stars per level; cumulative phrasebook.

## Scale
- Places: 7 original + 6 Tier 1 + 8 Tier 2 + 6 Tier 3 = **27 places**
- Levels: 27 × 5 visits = **135 levels**, ~2,050 exchanges, 405 stars
- Length assignment: the 7/12/18/24 cycle rotates with a different starting point
  per place, so **every place experiences all four lengths** across its 5 visits
  (one length repeats on the 5th visit). A strict global cycle would give Tier 2
  places (8 in chapter) the same length every visit — this avoids that.

## Structure: 4 chapters, 5 rounds each
Levels are played in rounds: Round 1 visits every place in the chapter once,
then Round 2, etc. Sequential unlock across the whole game (Level N opens after
N−1), chapters in order. Revisiting a place is spaced by the other places in
between — built-in spaced repetition.

Visit progression at every place (context deepens, whatever the length):
1. **First time** — basics, guided
2. **Routine** — everyday version
3. **Complication** — something goes wrong
4. **Complex** — detailed / bureaucratic / negotiation
5. **Mastery / social** — confident, small talk, helping others

### Chapter 1 — Daily Essentials (original 7 places, 35 levels)
- 🛒 Supermarket: weekly shopping list · returning spoiled milk · cooking for six friends · home delivery · Pfand & loyalty card
- 🚏 Bus Stand: first ticket to Hauptbahnhof · monthly ticket renewal · lost umbrella · night bus after late shift · ticket inspection & diversion
- 🚉 Train Station: weekend trip to Berlin · missed connection · bike + group ticket · Hamburg trip, occupied seat · delay refund & lockers
- 🩺 Doctor: cold and fever · allergy test · blood results & vitamin D · sleep & university stress · vaccination for India trip
- 💊 Pharmacy: prescription pickup · travel medicine kit · blood pressure & generic medicine · expired prescription · emergency pharmacy (Notdienst)
- 🌳 Park: picnic with friends · joining a running group · community garden · palace tour & student discount · rain shelter & coffee invitation
- 🍽️ Restaurant: table reservation · dinner with nut allergy · catering for university event · birthday dinner, splitting the bill · wrong dish served

### Chapter 2 — Settling In (Tier 1, 30 levels)
- 🏛️ Bürgeramt: Anmeldung (first registration) · booking an appointment · missing document · change of address · registration certificate copy
- 🛂 Ausländerbehörde: residence permit application · blocked account proof · permit extension · work permission (20h/week) · travelling & absence rules
- 🎓 University: enrolment · exam registration · professor's office hours · semester ticket & Mensa card · changing a course
- 🏦 Bank: opening a student account · blocked card · transfer to India · app / TAN problem · account fees question
- 🏠 Landlord / WG: flat viewing · contract & deposit · heating broken · flatmate chores & quiet hours · moving-out inspection
- 🪪 Krankenkasse: signing up (student tariff) · lost insurance card · reimbursement claim · coverage when travelling · certificate for university

### Chapter 3 — Daily Life (Tier 2, 40 levels)
- 🥖 Bakery: morning rolls · sliced bread & pretzels · birthday cake order · ingredients & allergy · Sunday pre-order
- ☕ Café: ordering coffee · wifi & laptop working · paying separately · regular's small talk · cake recommendation
- 🧺 Weekly Market: vegetables & quantities · fruit tasting · eggs & honey · seasonal produce · flowers as a gift
- 📦 Post / Paketshop: parcel to India · missed delivery pickup · returning an online order · letter & stamps · wrong address label
- 💇 Hairdresser: booking an appointment · describing the cut · wash & styling · price & tip · too short — complaint
- 🚲 Bike Repair: flat tyre · brakes not working · price estimate & time · lock & helmet · annual check-up
- 📱 Mobile Shop: SIM card & prepaid · student contract · broken screen · keeping my number · roaming in India
- 📚 Library: library card · borrowing & extending · printing & scanning · quiet room reservation · lost book fee

### Chapter 4 — Life in Potsdam (Tier 3, 30 levels)
- 🏋️ Gym: trial training · membership contract · class schedule · pausing contract for travel · training partner
- 💼 Workplace: first shift introduction · swapping a shift · calling in sick · payslip question · customer complaint
- 🏥 Hospital: emergency — describing pain · admission & insurance · visiting a friend · discharge instructions · follow-up appointment
- 👮 Police: lost passport · stolen bike report · handing in a found wallet · noise in the building · picking up documents
- 🗣️ Volkshochschule: German course registration · placement test · changing course level · exam registration · course certificate
- 🎬 Cinema / Theatre: student tickets · choosing seats · film recommendation · sold out — alternative · group booking

Finale idea: after Level 135, a bonus farewell/celebration dinner level at the
Restaurant (reusing the current Level 40 topic) as the game's closing scene.

## Map & home screen redesign
- 27 pins won't fit one map legibly → **chapter maps**: same Potsdam map, pins
  shown per chapter (6–8 pins), each pin shows progress (●●●○○ = 3/5 visits).
- Home: chapter cards with progress, "Next level" card, place cards with 5 dots
  and stars; phrasebook grouped by place with search.
- Place badge 🏅 when all 5 visits cleared; chapter badge on chapter completion.

## Location selection (added 26 Dec 2026, Kuldeep's direction)
In the original Levels 1–10 game the player could select a particular location
and have a conversation of that type; the 40-level game lost this (strict level
chain only). The new version restores it as a core feature:

- **Tap a place, get its conversations.** Every map pin and every place card is
  tappable and opens that place's page: its 5 conversations listed with topic,
  context stage (First time → Mastery), conversation length (7/12/18/24),
  stars earned, and lock state. Tap any unlocked conversation to play it
  directly — e.g. "I have a doctor's appointment tomorrow" → Doctor page →
  the exact conversation you want to rehearse.
- **Two ways to play, same progress:**
  1. *Journey mode* — the guided path: "Next level" card follows the
     chapter/round order, sequential unlocking as before.
  2. *Place mode* — free selection: choose any unlocked place and any unlocked
     conversation at that place, in any order, replay for stars or practice.
- **Unlocking reconciles both:** a place unlocks when the journey reaches it
  (its first visit in round order); its later visits unlock as the journey
  reaches them OR when the previous visit at that same place is cleared in
  Place mode — so focusing on one place is never blocked by other places.
  Chapters still open in order, so new place types arrive progressively.
- **Filters on the place list:** by chapter, by conversation length
  (quick 7 / long 24), and "needs practice" (cleared with <3 stars).
- Place page also shows that place's phrasebook sentences, so selecting a
  location doubles as reviewing its German before a real visit.

## Two modes, separate content (see STORYLINE-AND-MODES.md)
Journey mode (72-episode storyline "One Year in Potsdam") and Place mode
(135 conversations) use separate content pools: 0 shared topics/characters,
≤10% shared sentences (audited at build), separate stars/badges/phrasebook.

## Content production
- Per level: 6 hand-written core exchanges for the topic + contextual filler to
  reach 7/12/18/24 (same system as the 40-level build, filler pools extended
  per chapter type: transactional / bureaucratic / social).
- Existing 40 topics are reused inside Chapter 1 (and farewell as finale), so
  ~95 new topics to write. Build chapter by chapter, each playable on delivery,
  or all 135 in one build — Kuldeep's choice.
