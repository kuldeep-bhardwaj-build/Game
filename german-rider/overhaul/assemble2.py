#!/usr/bin/env python3
"""Assemble German Rider v3: Journey 72 + Place 450, separate content."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from assemble import TRANSACTIONAL, SOCIAL, fill, chunks  # noqa

LENGTHS = [7, 12, 18, 24]
BUREAUCRATIC = [
 ("Haben Sie alle Unterlagen dabei?","Do you have all the documents with you?",
  "Ja, ich habe alles dabei, weil ich die Liste vorher genau geprüft habe.",
  "Yes, I have everything with me, because I checked the list carefully beforehand.",
  "Say yes, you checked the list beforehand."),
 ("Sehr gut. Wenn ein Dokument fehlt, müssen Sie leider einen neuen Termin machen.",
  "Very good. If a document is missing, unfortunately you must make a new appointment.",
  "Verstanden, danke.","Understood, thank you.","Confirm briefly."),
 ("Können Sie das bitte ausfüllen?","Can you please fill this in?",
  "Natürlich, aber können Sie mir bei zwei Fragen helfen, weil ich sie nicht verstehe?",
  "Of course, but can you help me with two questions, because I don't understand them?",
  "Say yes, but ask for help with two questions."),
 ("Gern. Schreiben Sie bitte langsam und deutlich, damit wir alles gut lesen können.",
  "Gladly. Please write slowly and clearly so that we can read everything well.",
  "Mache ich.","I will.","Say briefly that you will."),
 ("Haben Sie einen Termin?","Do you have an appointment?",
  "Ja, mein Termin ist {time}, und ich habe die Bestätigung auf dem Handy.",
  "Yes, my appointment is at that time, and I have the confirmation on my phone.",
  "Say yes, and you have the confirmation on your phone."),
 ("Perfekt. Nehmen Sie bitte Platz, wir rufen Sie auf, sobald Sie dran sind.",
  "Perfect. Please take a seat, we'll call you as soon as it's your turn.",
  "Vielen Dank.","Thank you very much.","Thank them briefly."),
 ("Brauchen Sie eine Kopie?","Do you need a copy?",
  "Ja, bitte, eine Kopie für meine Unterlagen, damit ich alles zu Hause habe.",
  "Yes, please, a copy for my records, so that I have everything at home.",
  "Say yes, a copy for your records."),
 ("Die Kopie kostet einen Euro, und Sie können sie gleich hier bezahlen.",
  "The copy costs one euro, and you can pay for it right here.",
  "Kein Problem.","No problem.","Say briefly: no problem."),
 ("Ist Ihre Adresse noch aktuell?","Is your address still current?",
  "Ja, ich wohne noch in Potsdam, und meine Adresse hat sich nicht geändert.",
  "Yes, I still live in Potsdam, and my address hasn't changed.",
  "Say yes, your address hasn't changed."),
 ("Gut. Wenn Sie umziehen, melden Sie sich bitte innerhalb von zwei Wochen bei uns.",
  "Good. If you move, please report to us within two weeks.",
  "Das mache ich.","I'll do that.","Say briefly that you will."),
 ("Verstehen Sie den Brief?","Do you understand the letter?",
  "Nicht alles, weil der Brief viele schwierige Wörter hat, die ich nicht kenne.",
  "Not everything, because the letter has many difficult words that I don't know.",
  "Say not everything, the letter has difficult words."),
 ("Ich erkläre es Ihnen gern Schritt für Schritt, damit Sie alles verstehen.",
  "I'll gladly explain it to you step by step so that you understand everything.",
  "Das hilft mir sehr.","That helps me a lot.","Say briefly that helps a lot."),
 ("Haben Sie noch Fragen?","Do you have any more questions?",
  "Ja, ich möchte wissen, bis wann ich die Antwort schicken muss.",
  "Yes, I would like to know by when I must send the answer.",
  "Ask by when you must send the answer."),
 ("Sie haben vier Wochen Zeit, und danach bekommen Sie eine Erinnerung von uns.",
  "You have four weeks, and after that you'll get a reminder from us.",
  "Alles klar, danke.","All clear, thanks.","Confirm briefly."),
 ("Möchten Sie eine Bestätigung?","Would you like a confirmation?",
  "Ja, bitte per E-Mail, damit ich sie nicht verliere und immer finden kann.",
  "Yes, please by email, so that I don't lose it and can always find it.",
  "Say yes, by email so you don't lose it."),
 ("Die Bestätigung kommt heute noch, prüfen Sie bitte auch Ihren Spam-Ordner.",
  "The confirmation will come today, please also check your spam folder.",
  "Mache ich, danke.","I will, thanks.","Say briefly that you will."),
 ("Ist das Ihre Unterschrift?","Is that your signature?",
  "Ja, das ist meine Unterschrift, ich habe gestern alles unterschrieben.",
  "Yes, that's my signature, I signed everything yesterday.",
  "Say yes, you signed yesterday."),
 ("Vielen Dank. Damit ist alles vollständig, und Sie bekommen bald Post von uns.",
  "Thank you very much. That makes everything complete, and you'll get mail from us soon.",
  "Perfekt, auf Wiedersehen!","Perfect, goodbye!","Say goodbye briefly."),
]
# Journey filler: story-flavoured, wording distinct from Place pools (<=10% rule)
JOURNEY_FILLER = [
 ("Und, wie läuft es bei dir?","So, how is it going for you?",
  "Es läuft gut, danke, weil ich jeden Tag ein bisschen mehr Deutsch verstehe.",
  "It's going well, thanks, because I understand a bit more German every day.",
  "Say it's going well because your German improves daily."),
 ("Das hört man! Am Anfang war alles neu, aber jetzt kennst du dich schon aus.",
  "You can hear that! At the beginning everything was new, but now you know your way around.",
  "Ja, langsam wird es leichter.","Yes, slowly it's getting easier.","Agree briefly."),
 ("Hast du am Wochenende Zeit?","Do you have time at the weekend?",
  "Am Wochenende habe ich Zeit, weil ich dann nicht arbeiten muss und frei habe.",
  "At the weekend I have time, because then I don't have to work and I'm free.",
  "Say yes, because you don't work then."),
 ("Dann machen wir etwas zusammen, wenn das Wetter gut ist und alle Zeit haben.",
  "Then we'll do something together if the weather is good and everyone has time.",
  "Gern, ich freue mich!","Gladly, I'm looking forward to it!","Say gladly, briefly."),
 ("Denk an den Termin {time}.","Remember the appointment at that time.",
  "Ich habe ihn im Kalender, damit ich ihn auf keinen Fall vergesse.",
  "I have it in my calendar so that I definitely don't forget it.",
  "Say it's in your calendar so you won't forget."),
 ("Gut. Und bring {thing} mit, das brauchen wir unbedingt für den Termin.",
  "Good. And bring it with you, we absolutely need it for the appointment.",
  "Alles klar, mache ich.","All clear, I will.","Confirm briefly."),
 ("Wie war dein Tag?","How was your day?",
  "Mein Tag war lang, aber gut, weil ich viel gelernt und nette Leute getroffen habe.",
  "My day was long but good, because I learned a lot and met nice people.",
  "Say long but good, you learned a lot."),
 ("Das klingt schön. Erzähl mir später alles in Ruhe bei einem Tee.",
  "That sounds nice. Tell me everything later in peace over a cup of tea.",
  "Gern, bis später!","Gladly, see you later!","Say gladly, briefly."),
 ("Brauchst du Hilfe?","Do you need help?",
  "Ein bisschen Hilfe wäre gut, weil ich das allein noch nicht schaffe.",
  "A bit of help would be good, because I can't manage that alone yet.",
  "Say a bit of help would be good."),
 ("Kein Problem, wir machen das zusammen, dann geht es viel schneller.",
  "No problem, we'll do it together, then it goes much faster.",
  "Vielen Dank dir!","Thank you very much!","Thank them briefly."),
 ("Was machst du heute Abend?","What are you doing tonight?",
  "Heute Abend koche ich zu Hause und rufe meine Familie in Indien an.",
  "Tonight I'm cooking at home and calling my family in India.",
  "Say cooking at home and calling family."),
 ("Grüß deine Familie von mir! Sie sollen bald mal nach Potsdam kommen.",
  "Give my regards to your family! They should come to Potsdam sometime soon.",
  "Das mache ich gern.","I'll gladly do that.","Say briefly you will."),
 ("Hast du schon gegessen?","Have you eaten yet?",
  "Noch nicht, aber ich habe Hunger, weil ich seit dem Morgen nichts gegessen habe.",
  "Not yet, but I'm hungry, because I haven't eaten anything since morning.",
  "Say not yet, you're hungry."),
 ("Dann essen wir zusammen. Ich kenne ein gutes Restaurant in der Nähe.",
  "Then we'll eat together. I know a good restaurant nearby.",
  "Perfekt, gehen wir!","Perfect, let's go!","Agree briefly."),
 ("Pass auf dich auf, ja?","Take care of yourself, okay?",
  "Ja, keine Sorge, ich passe auf und melde mich, wenn ich zu Hause bin.",
  "Yes, don't worry, I'll take care and message when I'm home.",
  "Reassure them briefly."),
 ("Gut. Und wenn etwas ist, ruf mich einfach an, egal wie spät es ist.",
  "Good. And if anything happens, just call me, no matter how late it is.",
  "Danke, das bedeutet mir viel.","Thanks, that means a lot to me.","Thank them briefly."),
 ("Bist du müde?","Are you tired?",
  "Ein bisschen müde bin ich schon, weil die Woche lang und anstrengend war.",
  "I am a bit tired, because the week was long and exhausting.",
  "Say a bit tired, long week."),
 ("Dann ruh dich aus. Morgen ist ein neuer Tag mit neuen Plänen.",
  "Then rest. Tomorrow is a new day with new plans.",
  "Genau, bis morgen!","Exactly, see you tomorrow!","Say goodbye briefly."),
]
BUREAU_PLACES = {"Bürgeramt","Ausländerbehörde","Bank","Krankenkasse","Tax Office (Finanzamt)",
                 "Indian Embassy / Consulate","Customs (Zoll)","University","Library",
                 "Volkshochschule","Police","Hospital","Internet / Utilities Provider"}
SOCIAL_PLACES = {"Park","Doctor","Dentist","Gym","Cinema / Theatre","Museum","Swimming Pool",
                 "Workplace","Landlord / WG","Café","Bookshop"}

def pool_for(conv):
    if conv["mode"] == "journey":
        return JOURNEY_FILLER
    if conv["place"] in BUREAU_PLACES:
        return BUREAUCRATIC
    if conv["place"] in SOCIAL_PLACES:
        return SOCIAL
    return TRANSACTIONAL

def build_steps(meta, content, length, seed, distract_pool):
    pool = pool_for(meta)
    need = length - 6
    start = seed % len(pool)
    filler = []
    for k in range(need):
        npcDe, npcEn, pDe, pEn, task = pool[(start + k) % len(pool)]
        filler.append({"npcDe": fill(npcDe, content), "npcEn": npcEn,
                       "playerDe": fill(pDe, content), "playerEn": pEn, "task": task})
    exchanges = content["core"][:5] + filler + [content["core"][5]]
    steps = []
    for idx, ex in enumerate(exchanges):
        step = {"npc": {"who": content["npc"], "avatar": content["avatar"],
                        "de": ex["npcDe"], "en": ex["npcEn"]},
                "task": ex["task"],
                "learn": {"de": ex["playerDe"], "en": ex["playerEn"]},
                "wrong": "🤔 " + ex["task"]}
        if idx % 2 == 0:
            distract = []
            for off in (11, 23):
                cand = distract_pool[(seed + off) % len(distract_pool)]
                if cand["playerDe"] != ex["playerDe"]:
                    distract.append({"de": cand["playerDe"], "en": cand["playerEn"], "right": False})
            opts = [{"de": ex["playerDe"], "en": ex["playerEn"], "right": True}] + distract[:2]
            rot = (seed + idx) % len(opts)
            step["type"] = "choice"; step["options"] = opts[rot:] + opts[:rot]
        else:
            step["type"] = "tiles"; step["answer"] = chunks(ex["playerDe"])
        steps.append(step)
    return steps

def main():
    manifest = json.loads((HERE / "content" / "manifest.json").read_text())
    content = {}
    for f in sorted((HERE / "content").glob("batch-*.json")):
        if "brief" in f.name or "part" in f.name:
            continue
        for obj in json.loads(f.read_text()):
            content[obj["id"]] = obj
    print("content objects:", len(content))
    journey_meta, place_meta = manifest["journey"], manifest["placeScenarios"]
    missing = [m["id"] for m in journey_meta + place_meta if m["id"] not in content]
    assert not missing, f"missing content: {missing[:10]} ({len(missing)})"

    def distract(mode):
        metas = journey_meta if mode == "journey" else place_meta
        return [content[m["id"]]["core"][i % 6] for i, m in enumerate(metas)]
    dj, dp = distract("journey"), distract("place")

    journey = []
    for m in journey_meta:
        c = content[m["id"]]
        length = LENGTHS[(m["n"] - 1) % 4]
        journey.append({**m, "intro": c.get("intro", ""), "outro": c.get("outro", ""),
                        "steps": build_steps(m, c, length, m["n"] * 7, dj)})
    places = []
    for pi, p in enumerate(manifest["places"]):
        scenarios = []
        metas = [m for m in place_meta if m["place"] == p["name"]]
        for si, m in enumerate(metas):
            c = content[m["id"]]
            length = LENGTHS[(pi + si) % 4]
            scenarios.append({**m, "intro": "", "outro": "",
                              "steps": build_steps(m, c, length, pi * 13 + si * 7, dp)})
        places.append({**p, "scenarios": scenarios})

    data = {"journey": journey, "places": places}
    template = (HERE / "template2.html").read_text()
    old = (ROOT / "german-rider-40-levels.html").read_text()
    svg = re.search(r"<svg.*?</svg>", old, re.S).group(0)
    html = template.replace("__MAP_SVG__", svg).replace(
        "__DATA__", json.dumps(data, ensure_ascii=False, separators=(",",":")))
    (ROOT / "index.html").write_text(html)
    je = sum(len(e["steps"]) for e in journey)
    pe = sum(len(s["steps"]) for p in places for s in p["scenarios"])
    print(f"built index.html {len(html)} bytes; journey {len(journey)} eps/{je} exch; "
          f"place {sum(len(p['scenarios']) for p in places)} scen/{pe} exch")

if __name__ == "__main__":
    main()
