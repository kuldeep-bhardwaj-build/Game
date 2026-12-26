#!/usr/bin/env python3
"""Assemble German Rider 40-level overhaul from topic banks + filler frames."""
import json, pathlib, re

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent

PLACE_ICON = {"Supermarket":"🛒","Bus Stand":"🚏","Train Station":"🚉","Doctor":"🩺",
              "Pharmacy":"💊","Park":"🌳","Restaurant":"🍽️"}
LENGTHS = [7,12,18,24]

# Filler frames: (npcDe, npcEn, playerDe, playerEn, task)
# Slots: {thing} accusative phrase, {time}, {Time} capitalised, {price}
TRANSACTIONAL = [
 ("Haben Sie noch Fragen?","Do you have any more questions?",
  "Ja, ich möchte gern wissen, ob ich {thing} auch online bezahlen kann.",
  "Yes, I would like to know whether I can also pay for it online.",
  "Ask whether you can also pay online."),
 ("Natürlich, das geht ganz einfach, und Sie bekommen danach auch eine Bestätigung per E-Mail.",
  "Of course, that's very easy, and afterwards you also get a confirmation by email.",
  "Perfekt, das ist praktisch.","Perfect, that's practical.","Say briefly that that's practical."),
 ("Möchten Sie bar zahlen?","Would you like to pay in cash?",
  "Ich zahle lieber mit Karte, weil ich selten Bargeld dabei habe.",
  "I prefer to pay by card, because I rarely have cash with me.",
  "Say you prefer card because you rarely carry cash."),
 ("Mit Karte ist kein Problem. Wenn die Karte nicht funktioniert, können Sie auch bar zahlen.",
  "By card is no problem. If the card doesn't work, you can also pay in cash.",
  "Gut zu wissen, danke.","Good to know, thanks.","Say briefly: good to know, thanks."),
 ("Brauchen Sie eine Quittung?","Do you need a receipt?",
  "Ja, bitte, weil ich die Quittung für meine Unterlagen brauche.",
  "Yes, please, because I need the receipt for my records.",
  "Say yes, because you need it for your records."),
 ("Hier ist Ihre Quittung. Bewahren Sie sie gut auf, falls es später Fragen gibt.",
  "Here is your receipt. Keep it safe in case there are questions later.",
  "Mache ich, vielen Dank.","I will, thank you very much.","Say briefly that you will."),
 ("Sind Sie Student?","Are you a student?",
  "Ja, ich studiere an der Universität Potsdam und lerne jeden Tag Deutsch.",
  "Yes, I study at the University of Potsdam and learn German every day.",
  "Say yes, you study in Potsdam and learn German daily."),
 ("Als Student bekommen Sie bei uns oft einen Rabatt, wenn Sie Ihren Ausweis zeigen.",
  "As a student you often get a discount with us if you show your ID.",
  "Oh, das wusste ich nicht.","Oh, I didn't know that.","React briefly: you didn't know that."),
 ("Haben Sie Ihren Ausweis dabei?","Do you have your ID with you?",
  "Ja, hier ist mein Studentenausweis, ich habe ihn immer in der Tasche.",
  "Yes, here is my student ID, I always have it in my bag.",
  "Say yes, it's always in your bag."),
 ("Vielen Dank. Damit wird es günstiger für Sie, und der Rabatt steht auf der Quittung.",
  "Thank you very much. That makes it cheaper for you, and the discount is on the receipt.",
  "Das freut mich sehr.","That makes me very happy.","React briefly that you're pleased."),
 ("Wann passt es Ihnen?","When does it suit you?",
  "Mir passt es {time} am besten, weil ich dann keine Vorlesungen habe.",
  "It suits me best at that time, because then I have no lectures.",
  "Say that time suits you best because you have no lectures then."),
 ("Alles klar, ich habe {time} für Sie notiert und schicke Ihnen eine Erinnerung.",
  "All right, I've noted that time for you and will send you a reminder.",
  "{Time}, richtig?","At that time, correct?","Confirm the time briefly."),
 ("Möchten Sie noch etwas?","Would you like anything else?",
  "Nein, danke, das ist alles, was ich heute brauche.",
  "No, thank you, that's everything I need today.",
  "Say no, that's everything you need today."),
 ("Wenn Sie später noch {thing} brauchen, können Sie einfach wiederkommen oder anrufen.",
  "If you need it again later, you can simply come back or call.",
  "Gut, das mache ich.","Good, I'll do that.","Say briefly that you will."),
 ("Verstehen Sie alles?","Do you understand everything?",
  "Fast alles, aber könnten Sie den letzten Satz bitte langsam wiederholen?",
  "Almost everything, but could you please repeat the last sentence slowly?",
  "Say almost everything, but ask for a slow repeat."),
 ("Natürlich, ich spreche gern langsamer, damit Sie alles gut verstehen können.",
  "Of course, I'll gladly speak more slowly so that you can understand everything well.",
  "Vielen Dank, das hilft mir.","Thank you very much, that helps me.","Thank them briefly."),
 ("Ist das Ihr erstes Mal hier?","Is this your first time here?",
  "Ja, ich bin neu in Potsdam und kenne mich hier noch nicht gut aus.",
  "Yes, I'm new in Potsdam and don't know my way around here well yet.",
  "Say yes, you're new in Potsdam."),
 ("Willkommen in Potsdam! Mit der Zeit wird alles leichter, besonders wenn Sie jeden Tag Deutsch üben.",
  "Welcome to Potsdam! With time everything gets easier, especially if you practise German every day.",
  "Das hoffe ich auch.","I hope so too.","Say briefly that you hope so too."),
]
SOCIAL = [
 ("Haben Sie noch Fragen?","Do you have any more questions?",
  "Ja, ich möchte gern wissen, was ich als Nächstes machen soll.",
  "Yes, I would like to know what I should do next.",
  "Ask what you should do next."),
 ("Kein Problem, ich erkläre es Ihnen Schritt für Schritt, damit alles klar ist.",
  "No problem, I'll explain it to you step by step so that everything is clear.",
  "Das wäre sehr nett.","That would be very kind.","Say briefly that would be kind."),
 ("Wie fühlen Sie sich heute?","How are you feeling today?",
  "Heute geht es mir schon etwas besser, danke, und das Wetter ist schön.",
  "Today I'm already feeling a bit better, thank you, and the weather is nice.",
  "Say you're feeling a bit better today."),
 ("Das Wetter ist heute wirklich schön, und viele Leute sind draußen unterwegs.",
  "The weather is really nice today, and many people are out and about.",
  "Ja, ein perfekter Tag.","Yes, a perfect day.","Agree briefly."),
 ("Kommen Sie oft hierher?","Do you come here often?",
  "Ja, ich komme oft hierher, weil es in der Nähe meiner Wohnung ist.",
  "Yes, I come here often, because it's near my flat.",
  "Say yes, because it's near your flat."),
 ("Das ist praktisch. Viele Studenten wohnen in der Nähe und kommen regelmäßig vorbei.",
  "That's practical. Many students live nearby and come by regularly.",
  "Das glaube ich gern.","I can well believe that.","React briefly."),
 ("Lernen Sie Deutsch?","Are you learning German?",
  "Ja, ich lerne jeden Tag Deutsch, damit ich mit den Leuten sprechen kann.",
  "Yes, I learn German every day so that I can talk to people.",
  "Say yes, so you can talk to people."),
 ("Ihr Deutsch ist schon gut! Üben Sie weiter, dann wird es jeden Monat leichter.",
  "Your German is already good! Keep practising, then it gets easier every month.",
  "Vielen Dank für die Motivation!","Thank you very much for the motivation!","Thank them briefly."),
 ("Haben Sie Zeit am Wochenende?","Do you have time at the weekend?",
  "Am Wochenende habe ich Zeit, weil ich dann keine Vorlesungen habe.",
  "At the weekend I have time, because then I have no lectures.",
  "Say yes, because you have no lectures then."),
 ("Dann können wir uns {time} treffen, wenn das Wetter gut bleibt.",
  "Then we can meet at that time if the weather stays good.",
  "{Time} passt mir gut.","That time suits me well.","Confirm briefly that it suits you."),
 ("Soll ich es aufschreiben?","Shall I write it down?",
  "Ja, bitte, weil ich neue Wörter sonst schnell vergesse.",
  "Yes, please, because otherwise I quickly forget new words.",
  "Say yes, because you forget new words quickly."),
 ("Hier, ich habe alles aufgeschrieben, damit Sie es zu Hause in Ruhe lesen können.",
  "Here, I've written everything down so that you can read it at home in peace.",
  "Perfekt, vielen Dank.","Perfect, thank you very much.","Thank them briefly."),
 ("Verstehen Sie alles?","Do you understand everything?",
  "Fast alles, aber könnten Sie den letzten Satz bitte langsam wiederholen?",
  "Almost everything, but could you please repeat the last sentence slowly?",
  "Say almost everything, but ask for a slow repeat."),
 ("Natürlich, ich spreche gern langsamer, damit Sie alles gut verstehen können.",
  "Of course, I'll gladly speak more slowly so that you can understand everything well.",
  "Vielen Dank, das hilft mir.","Thank you very much, that helps me.","Thank them briefly."),
 ("Ist das Ihr erstes Mal hier?","Is this your first time here?",
  "Ja, ich bin neu in Potsdam und kenne mich hier noch nicht gut aus.",
  "Yes, I'm new in Potsdam and don't know my way around here well yet.",
  "Say yes, you're new in Potsdam."),
 ("Willkommen in Potsdam! Mit der Zeit wird alles leichter, besonders wenn Sie jeden Tag Deutsch üben.",
  "Welcome to Potsdam! With time everything gets easier, especially if you practise German every day.",
  "Das hoffe ich auch.","I hope so too.","Say briefly that you hope so too."),
 ("Brauchen Sie noch etwas?","Do you need anything else?",
  "Nein, danke, ich habe alles, was ich für heute brauche.",
  "No, thank you, I have everything I need for today.",
  "Say no, you have everything for today."),
 ("Wenn Sie später noch Fragen haben, können Sie einfach wiederkommen oder anrufen.",
  "If you have questions later, you can simply come back or call.",
  "Gut, das mache ich.","Good, I'll do that.","Say briefly that you will."),
]

def fill(text, topic):
    return (text.replace("{thing}", topic["thing"])
                .replace("{Time}", topic["time"][0].upper() + topic["time"][1:])
                .replace("{time}", topic["time"])
                .replace("{price}", topic["price"]))

def chunks(sentence):
    words = sentence.split()
    if len(words) <= 7:
        return words
    # split at commas first, then group into 3-4 word chunks
    parts, cur = [], []
    for w in words:
        cur.append(w)
        if w.endswith(",") or len(cur) >= 4:
            parts.append(" ".join(cur)); cur = []
    if cur:
        if parts and len(cur) == 1:
            parts[-1] += " " + cur[0]
        else:
            parts.append(" ".join(cur))
    assert " ".join(parts) == sentence, (parts, sentence)
    return parts

def main():
    topics = []
    for i in range(1, 5):
        topics += json.loads((HERE / f"topics-{i}.json").read_text())
    topics.sort(key=lambda t: t["n"])
    assert [t["n"] for t in topics] == list(range(1, 41)), "topics 1-40"
    assert len({t["topic"] for t in topics}) == 40, "unique topics"

    levels = []
    for t in topics:
        n = t["n"]; length = LENGTHS[(n - 1) % 4]
        pool = SOCIAL if t["place"] in ("Doctor", "Park") else TRANSACTIONAL
        need = length - 6
        start = (n * 3) % len(pool)
        filler = []
        for k in range(need):
            npcDe, npcEn, pDe, pEn, task = pool[(start + k) % len(pool)]
            filler.append({"npcDe": fill(npcDe, t), "npcEn": npcEn,
                           "playerDe": fill(pDe, t), "playerEn": pEn, "task": task})
        exchanges = t["core"][:5] + filler + [t["core"][5]]
        assert len(exchanges) == length
        steps = []
        for idx, ex in enumerate(exchanges):
            step = {"npc": {"who": t["npc"], "avatar": t["avatar"],
                            "de": ex["npcDe"], "en": ex["npcEn"]},
                    "task": ex["task"],
                    "learn": {"de": ex["playerDe"], "en": ex["playerEn"]},
                    "wrong": "🤔 " + ex["task"]}
            if idx % 2 == 0:  # choice; distractors from other topics' core
                distract = []
                for off in (7, 13):
                    other = topics[(n - 1 + off) % 40]
                    cand = other["core"][idx % 6]
                    if cand["playerDe"] != ex["playerDe"]:
                        distract.append({"de": cand["playerDe"], "en": cand["playerEn"], "right": False})
                opts = [{"de": ex["playerDe"], "en": ex["playerEn"], "right": True}] + distract[:2]
                rot = (n + idx) % len(opts)
                step["type"] = "choice"; step["options"] = opts[rot:] + opts[:rot]
            else:
                step["type"] = "tiles"; step["answer"] = chunks(ex["playerDe"])
            steps.append(step)
        levels.append({"n": n, "place": t["place"], "placeIcon": PLACE_ICON[t["place"]],
                       "topic": t["topic"], "steps": steps})

    template = (HERE / "template.html").read_text()
    old = (ROOT / "german-rider-levels1-10.html").read_text()
    svg = re.search(r"<svg.*?</svg>", old, re.S).group(0)
    html = template.replace("__MAP_SVG__", svg).replace(
        "__DATA__", json.dumps(levels, ensure_ascii=False))
    (ROOT / "index.html").write_text(html)
    print("built index.html", len(html), "bytes;", len(levels), "levels,",
          sum(len(l["steps"]) for l in levels), "exchanges")

if __name__ == "__main__":
    main()
