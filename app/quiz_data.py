"""Quiz content and attribute meanings.

Everything the quiz "knows" lives here as data, transcribed from
`the_wand_quiz.md`. Wording, scoring, routing, and the authored meanings can
all be edited here without touching the scoring engine or the app.

The six scoring categories are:
    F = Flex, R = Rigid, I = Intense, P = Peace, A = Ambition, E = Empathy
"""
from __future__ import annotations

CATEGORIES = ["F", "R", "I", "P", "A", "E"]

CATEGORY_NAMES = {
    "F": "Flex",
    "R": "Rigid",
    "I": "Intense",
    "P": "Peace",
    "A": "Ambition",
    "E": "Empathy",
}

# ---------------------------------------------------------------------------
# Opening story copy (landing / intro), from the quiz's "Beginning" section.
# ---------------------------------------------------------------------------
INTRO_PARAGRAPHS = [
    "Every wand has a story, a personality, and a bit of magic all its own. The "
    "greatest wandmakers know that no two wands are exactly alike, and neither are "
    "the witches and wizards destined to wield them. The finest matches are never "
    "chosen by chance \u2014 they are discovered.",
    "Since we are unable to welcome you into our workshop for a proper wand fitting, "
    "our enchanted Wand Selection Quiz will serve as your guide. Answer each question "
    "honestly, for magic has a curious way of revealing one's true nature.",
    "Once your answers arrive at Whispering Wands, our wandmakers will carefully "
    "search through our collection to find the wand that seems destined to become "
    "yours. When the perfect match is found, it will begin its journey to you by the "
    "most reliable of all non-magical methods: the ordinary postal service.",
]

STORE = {
    "name": "Whispering Wands",
    "tagline": "Crafted by Hand, Chosen by Magic.",
    "location": "2nd Floor on the Right",
    "phone": "1-800-WHISPER",
}

# ---------------------------------------------------------------------------
# Core questions Q1-Q6 (scored) and Q7 (length).
# Each answer's `scores` maps to the categories it awards a point to.
# NOTE: Faithful to the chart in the_wand_quiz.md. See KNOWN_SOURCE_NOTES.
# ---------------------------------------------------------------------------
CORE_QUESTIONS = [
    {
        "id": "q1",
        "chapter": "The Knot",
        "text": "You are trying to untie a very tight, complicated knot. What do you do?",
        "answers": [
            {"key": "A", "text": "Pick at it patiently for hours until it comes undone.", "scores": ["F"]},
            {"key": "B", "text": "Cut it with scissors and move on.", "scores": ["R"]},
            {"key": "C", "text": "Look up a tutorial or ask someone who knows knots better.", "scores": ["F"]},
            {"key": "D", "text": "Pull hard on one end to force it loose.", "scores": ["R"]},
        ],
    },
    {
        "id": "q2",
        "chapter": "The Painting",
        "text": "What is your reaction when you look at an abstract painting?",
        "answers": [
            {"key": "A", "text": "You try to find a hidden, logical pattern or story.", "scores": ["R"]},
            {"key": "B", "text": "You simply enjoy the mood, colors, and feelings it brings up.", "scores": ["F"]},
            {"key": "C", "text": "You try to guess what the artist was thinking when they made it.", "scores": ["E"]},
            {"key": "D", "text": "You lose interest quickly if it doesn't represent something real.", "scores": ["R"]},
        ],
    },
    {
        "id": "q3",
        "chapter": "The Notebook",
        "text": "If you were given a blank, beautiful notebook, what would you put in it?",
        "answers": [
            {"key": "A", "text": "Practical daily to-do lists, goals, and schedules.", "scores": ["R"]},
            {"key": "B", "text": "Sketches, poems, or random, fleeting thoughts.", "scores": ["F"]},
            {"key": "C", "text": "A deeply personal, private diary no one else will ever read.", "scores": ["P"]},
            {"key": "D", "text": "Detailed plans for a major project or a business idea.", "scores": ["A"]},
        ],
    },
    {
        "id": "q4",
        "chapter": "The Place",
        "text": "Which environment makes you feel the most alive?",
        "answers": [
            {"key": "A", "text": "A crowded playground or bustling city square during a festival.", "scores": ["A"]},
            {"key": "B", "text": "A quiet, sunny room filled with plants and books.", "scores": ["P"]},
            {"key": "C", "text": "A high mountain peak during a windy storm.", "scores": ["I"]},
            {"key": "D", "text": "A small cozy dinner table with three friends.", "scores": ["E"]},
        ],
    },
    {
        "id": "q5",
        "chapter": "The Stranger",
        "text": "You accidentally witness a stranger drop a hundred dollar bill, but they don't notice. What happens in your head first?",
        "answers": [
            {"key": "A", "text": "A split-second urge to keep it, followed by a wave of guilt.", "scores": ["I"]},
            {"key": "B", "text": "Immediate focus on calling out to them to hand it back.", "scores": ["E"]},
            {"key": "C", "text": "Checking to see if anyone else noticed the drop before deciding.", "scores": ["P"]},
            {"key": "D", "text": "Wondering how someone could be so careless with their belongings.", "scores": ["A"]},
        ],
    },
    {
        "id": "q6",
        "chapter": "The Crash",
        "text": "A sudden, loud crash happens in the next room. What is your immediate reaction?",
        "answers": [
            {"key": "A", "text": "Stepping forward to investigate or confront the source.", "scores": ["I"]},
            {"key": "B", "text": "Stepping back or looking for an exit route.", "scores": ["P"]},
            {"key": "C", "text": "Freezing perfectly still to listen closer.", "scores": ["R"]},
            {"key": "D", "text": "Immediately looking to protect the person next to you.", "scores": ["E"]},
        ],
    },
    {
        "id": "q7",
        "chapter": "The Room",
        "text": "How do you act in a crowded room?",
        # Q7 sets wand LENGTH rather than a category score.
        "length": True,
        "answers": [
            {"key": "A", "text": "I am loud, talkative, and the life of the party.", "length": "11-12 inches"},
            {"key": "B", "text": "I quietly observe and only speak up when it matters.", "length": "10-11 inches"},
            {"key": "C", "text": "I prefer to blend completely into the background and stay unnoticed.", "length": "9-10 inches"},
        ],
    },
]

# ---------------------------------------------------------------------------
# Final questions Q8-Q13. The chosen answer maps directly to a WOOD type.
# ---------------------------------------------------------------------------
FINAL_QUESTIONS = {
    "q8": {
        "id": "q8",
        "chapter": "The Triumph",
        "text": "You win an amazing award or tournament at your Wizarding School. What is your first reaction?",
        "answers": [
            {"key": "A", "text": "Show it to everyone, especially people who didn't believe in me.", "wood": "Acacia"},
            {"key": "B", "text": "Demand to face the next person who is really good immediately.", "wood": "Elder"},
            {"key": "C", "text": "See and think about other people's plans or strategies, and figure out a way to win.", "wood": "Walnut"},
            {"key": "D", "text": "Don't make a big deal about it to others; it only matters what you think.", "wood": "Black Walnut"},
            {"key": "E", "text": "Plan a celebration party and enjoy the congratulations.", "wood": "Cherry"},
            {"key": "F", "text": "Lock the trophy away safely and get back to training and working hard.", "wood": "Hornbeam"},
            {"key": "G", "text": "Silently see others' mistakes and remember them so you know for later.", "wood": "Yew"},
        ],
    },
    "q9": {
        "id": "q9",
        "chapter": "The Creature",
        "text": "You find a small, rare magical creature lost and trembling in the rain. What do you do?",
        "answers": [
            {"key": "A", "text": "Sit down on the wet grass and wait quietly until it feels safe.", "wood": "Willow"},
            {"key": "B", "text": "Wrap it in your cloak and carry it directly to a private shelter.", "wood": "Cedar"},
            {"key": "C", "text": "Check the school guidebook to ensure you feed it the right diet.", "wood": "Apple"},
            {"key": "D", "text": "Stand guard over it fiercely while calling a professor for help.", "wood": "Holly"},
            {"key": "E", "text": "Use a lighthearted charm to make colorful sparks to distract it.", "wood": "Dogwood"},
            {"key": "F", "text": "Feel a wave of sadness that matches its distress, keeping close.", "wood": "Hazel"},
            {"key": "G", "text": "Observe its unique behavior to see its role in the ecosystem.", "wood": "Vine"},
        ],
    },
    "q10": {
        "id": "q10",
        "chapter": "The Gate",
        "text": "A massive iron gate blocks your path, and you have 1 minute to get through. How do you bypass it?",
        "answers": [
            {"key": "A", "text": "Cast a brutal, unyielding blasting curse directly at the lock.", "wood": "Ebony"},
            {"key": "B", "text": "Throw your shoulder against it, trusting your physical strength.", "wood": "English Oak"},
            {"key": "C", "text": "Fire a rapid sequence of precise cutting hexes at the hinges.", "wood": "Red Oak"},
            {"key": "D", "text": "Scale the spiked top immediately, ignoring the cuts to get over.", "wood": "Blackthorn"},
            {"key": "E", "text": "Look for a hidden bypass lever, accepting a slower method.", "wood": "Cypress"},
            {"key": "F", "text": "Check the frame for ancient runes that reveal the password.", "wood": "Beech"},
            {"key": "G", "text": "Brace yourself calmly and wait for the gate's timed cycle to open.", "wood": "Fir"},
        ],
    },
    "q11": {
        "id": "q11",
        "chapter": "The Desk",
        "text": "You are preparing your personal desk for a long night of studying. What is most important?",
        "answers": [
            {"key": "A", "text": "Bringing a variety of spare tools to easily adapt to any subject.", "wood": "Chestnut"},
            {"key": "B", "text": "Setting up defensive charms so no one can sneak up on me.", "wood": "Rowan"},
            {"key": "C", "text": "Leaving an extra chair open in case a classmate needs help.", "wood": "Alder"},
            {"key": "D", "text": "Laying out all quills and parchment in perfectly straight lines.", "wood": "Poplar"},
            {"key": "E", "text": "Lighting a warm candle and putting out snacks to share.", "wood": "Pear"},
            {"key": "F", "text": "Ensuring I only use verified texts with no experimental theories.", "wood": "Ash"},
            {"key": "G", "text": "Keeping a refreshing energy potion nearby to handle any fatigue.", "wood": "Hawthorn"},
            {"key": "H", "text": "Choosing the quietest corner of the library far from any drama.", "wood": "Elm"},
            {"key": "I", "text": "Placing a star-map or focusing crystal nearby to watch the sky.", "wood": "Silver Lime"},
        ],
    },
    "q12": {
        "id": "q12",
        "chapter": "The Stairwell",
        "text": "You discover a hidden tapestry that conceals an undocumented stairwell. Where do you go?",
        "answers": [
            {"key": "A", "text": "Jog straight down it, trusting my luck to keep me safe.", "wood": "Redwood"},
            {"key": "B", "text": "Follow it eagerly to see if it leads outside the castle grounds.", "wood": "Maple"},
            {"key": "C", "text": "Explore it to look for rare artifacts that will help me excel.", "wood": "Laurel"},
            {"key": "D", "text": "Go down completely alone, telling no one so it stays a secret.", "wood": "Pine"},
            {"key": "E", "text": "Look around for prank triggers, excited by the chaotic fun of it.", "wood": "Sycamore"},
            {"key": "F", "text": "Charge ahead specifically to test my skills against any traps.", "wood": "Spruce"},
            {"key": "G", "text": "Look for clues on the walls to see what historical rebel built it.", "wood": "Aspen"},
            {"key": "H", "text": "Memorize the location quietly to make a grand entrance later.", "wood": "Larch"},
        ],
    },
    "q13": {
        "id": "q13",
        "chapter": "The Gathering",
        "text": "In a busy group chat or discussion, what do you do most?",
        "answers": [
            {"key": "A", "text": "I stay calm, listen to everyone, and bring a sense of peace when things get chaotic.", "wood": "English Oak"},
            {"key": "B", "text": "I focus entirely on making sure everyone feels heard, included, and emotionally supported.", "wood": "Apple"},
            {"key": "C", "text": "I jump in passionately, sometimes starting friendly debates, but always keeping it fun.", "wood": "Hawthorn"},
            {"key": "D", "text": "I rarely speak, but I am fiercely defensive if someone treats a friend unfairly.", "wood": "Alder"},
            {"key": "E", "text": "I step back, evaluate what everyone is saying, and only speak when I have a fair point.", "wood": "Black Walnut"},
            {"key": "F", "text": "I get bored easily, so I change the subject to something weird, creative, or exciting.", "wood": "Sycamore"},
            {"key": "G", "text": "I quietly fix a misunderstanding behind the scenes without making a big scene.", "wood": "Cedar"},
            {"key": "H", "text": "I keep my real thoughts private, occasionally dropping a surprisingly clever or unexpected fact.", "wood": "Larch"},
        ],
    },
}

# Top-two category pair -> final question id. Order-independent (frozenset keys).
# All 15 possible two-trait pairs across the six categories are covered; Q13
# is reserved for 3-way-or-more ties (top-two not uniquely determined).
ROUTING = {
    frozenset({"F", "R"}): "q12",
    frozenset({"F", "I"}): "q12",
    frozenset({"F", "P"}): "q9",
    frozenset({"F", "A"}): "q8",
    frozenset({"F", "E"}): "q9",
    frozenset({"R", "I"}): "q10",
    frozenset({"R", "P"}): "q12",
    frozenset({"R", "A"}): "q10",
    frozenset({"R", "E"}): "q10",
    frozenset({"I", "P"}): "q11",
    frozenset({"I", "A"}): "q8",
    frozenset({"I", "E"}): "q8",
    frozenset({"P", "A"}): "q9",
    frozenset({"P", "E"}): "q11",
    frozenset({"A", "E"}): "q11",
}
FALLBACK_FINAL_QUESTION = "q13"

# ---------------------------------------------------------------------------
# Attribute -> wand-part mappings (from the "backend" section of the quiz).
# ---------------------------------------------------------------------------
# Core is determined by the single highest-scoring category.
CORE_BY_CATEGORY = {
    "F": "Phoenix Feather",
    "R": "Phoenix Feather",
    "I": "Dragon Heartstring",
    "P": "Unicorn Hair",
    "A": "Kelpie Hair",
    "E": "Horned Serpent Horn",
}
CORE_TIE = "Runespoor Fang"

# Flexibility is determined by the single highest-scoring category.
FLEXIBILITY_BY_CATEGORY = {
    "F": "Very Flexible",
    "P": "Flexible",
    "E": "Slightly Flexible",
    "A": "Stiff",
    "R": "Rigid / Very Stiff",
    "I": "Brittle",
}
FLEXIBILITY_TIE = "Whippy / Springy"

# ---------------------------------------------------------------------------
# Authored MEANINGS for the letter and the reference sheet.
#
# Flexibility meanings are provided in the quiz. Length, core, and wood
# meanings are still to be supplied by the organizer (Tais) per
# email_instructions.md -- fill in the empty strings below and they will
# automatically appear in the letter and reference sheet. No code change needed.
# ---------------------------------------------------------------------------
FLEXIBILITY_MEANINGS = {
    "Very Flexible": "Adaptable, open-minded, and quick to change. Works well with creative or unpredictable magic, and often suits someone who grows and changes throughout life.",
    "Flexible": "Easygoing and cooperative. Bonds quickly with its owner and is good for a wide range of spells.",
    "Slightly Flexible": "Balanced and dependable. Can adapt but still has a strong personality; often suits practical, steady witches and wizards.",
    "Stiff": "Strong-willed and loyal once bonded. Prefers confidence and consistency from its owner, and may resist someone who lacks determination.",
    "Rigid / Very Stiff": "Extremely selective \u2014 powerful but demanding. Often suits someone with strong convictions.",
    "Brittle": "Difficult to master and requires patience. May represent someone who has hidden strength but needs understanding.",
    "Whippy / Springy": "Energetic, favoring creativity, charm, and quick thinking. A fun choice for playful personalities.",
}

LENGTH_MEANINGS = {
    "9-10 inches": "A wand that often chooses witches and wizards who are careful, thoughtful, and quietly talented. It works best for those who let their actions speak louder than their words.",
    "10-11 inches": "A well-balanced wand that suits kind, dependable, and adaptable witches and wizards. It is a good match for many different kinds of magic.",
    "11-12 inches": "A wand that often chooses brave, confident witches and wizards with big dreams. It is happiest in the hands of someone ready to make a difference.",
}

CORE_MEANINGS = {
    "Phoenix Feather": "A rare core that often chooses brave witches and wizards with kind hearts. It is known for great power and the ability to achieve extraordinary magic.",
    "Dragon Heartstring": "A powerful core that favors bold, confident witches and wizards. It is quick to learn new spells and shines in the hands of those who act with courage.",
    "Unicorn Hair": "A faithful core that chooses honest, gentle witches and wizards. It is steady, dependable, and produces magic that is true and consistent.",
    "Kelpie Hair": "A mysterious core that often chooses clever, curious witches and wizards. It rewards those who are willing to explore the unknown and think in new ways.",
    "Horned Serpent Horn": "A rare core that favors wise witches and wizards with sharp minds. It is drawn to those who seek knowledge and use magic with great skill.",
    "Runespoor Fang": "An unusual core that chooses creative witches and wizards who enjoy solving difficult problems. It often bonds with those who think differently and are not afraid to stand out.",
}

# Every wood that can be assigned (union across all final questions).
WOOD_MEANINGS = {
    "Acacia": "A rare wood that chooses clever and independent witches and wizards. It works best with those who have a quiet strength and a special kind of magic.",
    "Elder": "A powerful and mysterious wood that chooses those with great courage and wisdom. It is a wand for witches and wizards who understand that true power comes with responsibility.",
    "Walnut": "A wood that favors creative and intelligent minds. It chooses those who are always learning, discovering, and finding new ways to use magic.",
    "Black Walnut": "A wood that seeks witches and wizards with strong instincts and honest hearts. It thrives with those who trust their own abilities.",
    "Cherry": "A graceful wood that chooses those with a calm spirit and a strong sense of purpose. It creates magic that is both beautiful and powerful.",
    "Hornbeam": "A wood that chooses focused and determined witches and wizards. It bonds with those who work hard to master their craft.",
    "Yew": "A rare wood that favors brave witches and wizards with strong wills. It is drawn to those who can bring change to the world around them.",
    "Willow": "A wood that chooses those with great kindness and hidden strength. It often finds its way to witches and wizards who overcome challenges.",
    "Cedar": "A wood that chooses loyal and courageous witches and wizards. It favors those who protect others and stand by their friends.",
    "Apple": "A wood that chooses warm-hearted and curious witches and wizards. It is happiest with those who use magic to help others.",
    "Holly": "A wood that often chooses brave and protective witches and wizards. It is drawn to those with strong hearts and noble intentions.",
    "Dogwood": "A playful wood that chooses cheerful and adventurous witches and wizards. It enjoys magic that is creative, surprising, and full of imagination.",
    "Hazel": "A wood that favors wise and caring witches and wizards. It is known for forming strong bonds with those who understand others.",
    "Vine": "A rare wood that chooses witches and wizards with big dreams and unique talents. It is drawn to those destined to follow their own path.",
    "Ebony": "A strong and elegant wood that chooses confident witches and wizards. It favors those who stay true to themselves, even when they are different.",
    "English Oak": "A noble wood that chooses loyal, brave, and dependable witches and wizards. It thrives with those who have a strong connection to nature.",
    "Red Oak": "A lively wood that chooses quick-thinking and courageous witches and wizards. It favors those who act with confidence and heart.",
    "Blackthorn": "A wood that chooses strong survivors who have faced challenges and grown from them. It creates powerful magic in determined hands.",
    "Cypress": "A wood that chooses honorable and fearless witches and wizards. It is drawn to those who always try to do what is right.",
    "Beech": "A wood that favors those who are patient, thoughtful, and eager to learn. It creates beautiful magic in wise hands.",
    "Fir": "A wood that chooses determined and adventurous witches and wizards. It favors those who are brave enough to try something new.",
    "Chestnut": "A wood that chooses hardworking and loyal witches and wizards. It bonds with those who value friendship and fairness.",
    "Rowan": "A protective wood that chooses kind and brave witches and wizards. It is known for magic that stands strong against darkness.",
    "Alder": "A wood that chooses helpful and generous witches and wizards. It works best with those who use their magic for good.",
    "Poplar": "A dependable wood that chooses honest and reliable witches and wizards. It favors those who can be trusted in any situation.",
    "Pear": "A warm and friendly wood that chooses creative and caring witches and wizards. It brings magic filled with kindness and joy.",
    "Ash": "A loyal wood that chooses witches and wizards with strong beliefs and determination. It bonds deeply with those who stay true to themselves.",
    "Hawthorn": "A mysterious wood that chooses witches and wizards with great inner strength. It is drawn to those who grow wiser through challenges.",
    "Elm": "A graceful wood that chooses skilled and confident witches and wizards. It favors those who use magic with patience and precision.",
    "Silver Lime": "A rare and beautiful wood that chooses intuitive and talented witches and wizards. It works best with those who trust their instincts.",
    "Redwood": "A strong wood that chooses resilient and adventurous witches and wizards. It favors those who stand tall through every challenge.",
    "Maple": "A wood that chooses ambitious and curious witches and wizards. It shines brightest with those who seek new adventures.",
    "Laurel": "A wood that chooses determined witches and wizards who strive for greatness. It favors those who work hard to achieve their goals.",
    "Pine": "A wood that chooses independent and clever witches and wizards. It thrives with those who are always discovering something new.",
    "Sycamore": "A wood that chooses adventurous and curious witches and wizards. It favors those who are always ready for the next magical journey.",
    "Spruce": "A strong wood that chooses confident and skilled witches and wizards. It is happiest with those who believe in themselves.",
    "Aspen": "A wood that chooses brave and talented witches and wizards. It is known for producing magic that is focused and powerful.",
    "Larch": "A wood that chooses creative and determined witches and wizards. It helps those with hidden talents discover their true potential.",
}

# Notes about faithful transcription of the source that the organizer may
# want to review (surfaced in the README / to the user, not shown to visitors).
KNOWN_SOURCE_NOTES: list[str] = []


def get_final_question(qid: str) -> dict:
    return FINAL_QUESTIONS[qid]


def core_questions_public() -> list[dict]:
    """Core questions (Q1-Q7) stripped of scoring info, for the browser."""
    public = []
    for q in CORE_QUESTIONS:
        public.append(
            {
                "id": q["id"],
                "chapter": q["chapter"],
                "text": q["text"],
                "answers": [{"key": a["key"], "text": a["text"]} for a in q["answers"]],
            }
        )
    return public


def final_question_public(qid: str) -> dict:
    q = FINAL_QUESTIONS[qid]
    return {
        "id": q["id"],
        "chapter": q["chapter"],
        "text": q["text"],
        "answers": [{"key": a["key"], "text": a["text"]} for a in q["answers"]],
    }
