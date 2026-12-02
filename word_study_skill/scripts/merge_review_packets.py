#!/usr/bin/env python3
"""Merge Unit 1-8 review packets from data/review-packets.json into word-study-a4.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data_new_entries_u1_u4 import UNIT_1_TO_4_ENTRIES  # noqa: E402
from data_new_entries_u5_u8 import UNIT_5_TO_8_ENTRIES  # noqa: E402

PACKETS_PATH = Path("data/review-packets.json")
MARKDOWN_PATH = Path("word-study-a4.md")

UNIT_RE = re.compile(r"^## Unit\s+(\d+)\s*$", re.IGNORECASE)
ENTRY_HEAD_RE = re.compile(r"^## (?!Unit\b)(.+?)  /(.+)/\s+(⭐+)(?:\s+【必掌握】)?\s*$")
PHRASE_HEAD_RE = re.compile(r"^#### (\d+)\. `(.+?)`\s+(.+?)(?:\s+\[必掌握\])?\s*$")

STOP_TOKENS = {
    "a", "an", "the", "in", "on", "at", "to", "for", "of", "and", "or", "is", "are", "was", "were",
    "be", "been", "being", "it", "its", "i", "you", "we", "they", "he", "she", "my", "your", "our",
    "their", "his", "her", "this", "that", "these", "those", "can", "could", "will", "would", "shall",
    "should", "may", "might", "do", "does", "did", "done", "not", "no", "so", "if", "as", "by",
    "with", "from", "up", "down", "out", "off", "all", "one", "two", "three", "more", "most", "much",
    "many", "very", "some", "any", "sb", "sth", "get", "go", "make", "take", "have", "has", "had",
    "give", "keep", "put", "come", "came", "see", "saw", "look", "feel", "felt", "stay", "set", "sit",
    "run", "ran", "turn", "bring", "walk", "talk", "speak", "ask", "tell", "told", "say", "said",
    "learn", "work", "play", "use", "try", "stop", "start", "need", "want", "like", "know", "knew",
    "think", "thought", "find", "found", "show", "good", "well", "bad", "new", "old", "big", "small",
    "long", "high", "time", "day", "days", "year", "years", "people", "person", "thing", "things",
    "way", "ways", "else", "such", "other", "others", "around", "into", "over", "about", "after",
    "before", "during", "until", "against", "without", "towards", "through", "between", "among",
}

# Explicit host mapping for phrases whose headword is ambiguous, cross-unit, or idiomatic.
EXPLICIT_PHRASE_HOST: dict[tuple[int, str], str] = {
    # Unit 1
    (1, "take music lessons"): "vacation",
    (1, "go to a festival"): "vacation",
    (1, "go to a summer camp"): "camp",
    (1, "go on holiday/vacation"): "vacation",
    (1, "show you some photos/show some photos to you"): "vacation",
    (1, "at the festival"): "vacation",
    (1, "talk about holiday activities and experiences"): "vacation",
    (1, "uncertain people, things or places"): "anywhere",
    (1, "take one’s breath away"): "take sb's breath away",
    (1, "a silk scarf"): "scarf",
    (1, "nothing special"): "nothing",
    (1, "walk towards the window"): "towards",
    (1, "rain heavily"): "heavy",
    (1, "get to the old town"): "town",
    (1, "a few days"): "vacation",
    (1, "a double rainbow in the sky"): "rainbow",
    (1, "hear someone shout from outside"): "hear",
    (1, "the metro station"): "metro",
    (1, "feel much better"): "sick",
    (1, "walk through the halls"): "palace",
    (1, "feel like eating"): "feel like",
    (1, "get together"): "get together",
    (1, "learn about…"): "learn about",
    (1, "a good night’s sleep"): "sleep",
    (1, "such a good experience"): "fantastic",
    (1, "feel like I am walking inside a palace"): "feel like",
    (1, "take out his accordion"): "accordion",
    (1, "in the sun"): "in the sun",
    (1, "turn around"): "turn around",
    (1, "look for…"): "look for",
    (1, "regular life"): "regular",
    (1, "rest your mind and body"): "peace",
    (1, "so… that…"): "so ... that ...",
    (1, "make a noise"): "countryside",
    (1, "go back again"): "turn around",
    (1, "do nothing but relax"): "nothing but",
    (1, "be ready to do sth."): "ready to do sth",
    (1, "a holiday to-do list"): "vacation",
    (1, "be surprised at…"): "surprised",
    (1, "in Central China"): "the Great Wall",
    (1, "with sb.’s help"): "support",
    (1, "along the way"): "along the way",
    (1, "be proud of"): "be proud of",
    (1, "learn a lot from other people’s cycling experience"): "learn about",
    (1, "a stunning experience"): "amazing",
    # Unit 2
    (2, "hang out with friends"): "hang up",
    (2, "sweep the floor"): "sweep",
    (2, "grow flowers on the balcony"): "balcony",
    (2, "pack up things"): "pack up",
    (2, "keep fish in the living room"): "living room",
    (2, "water the plants"): "balcony",
    (2, "feed the fish"): "chore",
    (2, "mop the floor"): "floor",
    (2, "get ready before the movers come"): "ready",
    (2, "be careful with ..."): "be careful with",
    (2, "stay out until eleven"): "until",
    (2, "go shopping"): "go shopping",
    (2, "borrow your chess set"): "borrow",
    (2, "take notes"): "take notes",
    (2, "clean up the community"): "clean up",
    (2, "get ready for their arrival"): "arrival",
    (2, "by the window"): "apartment",
    (2, "make sb. feel at home"): "community",
    (2, "add sth to ..."): "add sth to sth",
    (2, "plan a treasure hunt"): "treasure hunt",
    (2, "change to a bus"): "journey",
    (2, "be busy cooking dinner"): "kitchen",
    (2, "after a little while"): "almost",
    (2, "share the snacks with sb."): "share sth with sb",
    (2, "set the table"): "plate",
    (2, "be familiar with"): "be familiar with",
    (2, "have a good laugh"): "joke",
    (2, "nod with tears in eyes"): "nod",
    (2, "wherever I go"): "wherever",
    (2, "no matter how long I'm away"): "no matter",
    (2, "pull the heavy luggage into the house"): "luggage",
    (2, "bring a pair of scissors"): "scissors",
    (2, "make a poster"): "poster",
    (2, "look really young in it"): "young",
    (2, "make paper-cuts"): "paper-cut",
    (2, "move your head up and down"): "nod",
    (2, "feel free to ask"): "feel free (to do sth)",
    (2, "give a hand"): "lend (sb) a hand",
    (2, "something important or with a high price"): "treasure",
    (2, "do the laundry"): "chore",
    (2, "fold the clothes"): "chore",
    (2, "be adopted by"): "neighbour",
    (2, "go to a university"): "university",
    (2, "it’s no good talking about it"): "matter",
    (2, "give up all reading, sewing, and farming"): "chore",
    (2, "go blind"): "afraid",
    (2, "sit in the darkness"): "afraid",
    (2, "before long"): "before long",
    (2, "peace in sb’s heart"): "peace",
    (2, "leave sb. alone"): "leave sb alone",
    (2, "at dusk"): "before long",
    # Unit 3
    (3, "solve the problem"): "solve",
    (3, "play the Chinese flute better"): "flute",
    (3, "win the first prize"): "prize",
    (3, "take part in the school music festival"): "attend",
    (3, "look very similar"): "similarity",
    (3, "work as hard as"): "as … as …",
    (3, "spend your spare time"): "spare",
    (3, "our pleasure"): "pleasure",
    (3, "make a great team"): "strength",
    (3, "have sth in common"): "have sth in common",
    (3, "congratulations on"): "congratulation",
    (3, "learn from"): "learn about",
    (3, "average rainfall"): "rainfall",
    (3, "be different from"): "be different from",
    (3, "be alike"): "alike",
    (3, "a great example"): "compare",
    (3, "have similar hobbies and interests"): "interest",
    (3, "hang out"): "hang up",
    (3, "get better at"): "strength",
    (3, "in other ways"): "difference",
    (3, "kind of"): "alike",
    (3, "have a great sense of humor"): "sense",
    (3, "be less straightforward"): "straightforward",
    (3, "thanks to"): "thanks to",
    (3, "speak in front of people"): "outgoing",
    (3, "by accident"): "accident",
    (3, "speak in a straightforward way"): "straightforward",
    (3, "exchange their lives"): "exchange",
    (3, "get great pleasure"): "pleasure",
    (3, "respect others"): "treat",
    (3, "be there to listen"): "friendship",
    (3, "spare time"): "spare",
    (3, "touch your heart"): "touch",
    (3, "average height"): "average",
    (3, "care about"): "care about",
    (3, "benefit from"): "benefit from",
    (3, "at the top of"): "above",
    (3, "in no time"): "in no time",
    (3, "take away"): "save",
    (3, "bring back"): "return",
    (3, "marry sb."): "princess",
    (3, "leave ... to ..."): "instead",
    (3, "settle the argument"): "solution",
    # Unit 4
    (4, "go on"): "last",
    (4, "take care of"): "take care of",
    (4, "answer the question"): "explain",
    (4, "on earth"): "earth",
    (4, "agree with sb."): "opinion",
    (4, "land animal"): "land",
    (4, "weigh up to"): "weigh",
    (4, "one of"): "popular",
    (4, "feel free (to do sth.)"): "feel free (to do sth)",
    (4, "bamboo shoots"): "shoot",
    (4, "take a walk"): "take a walk",
    (4, "use sth. to do sth."): "tool",
    (4, "folding fan"): "folding",
    (4, "in order to"): "in order to",
    (4, "play an important role in"): "play a part (in sth)",
    (4, "such as"): "in fact",
    (4, "for this reason"): "for this reason",
    (4, "be home to …"): "be home to sb/sth",
    (4, "in fact"): "in fact",
    (4, "at sea"): "ocean",
    (4, "mean a lot to sb."): "importance",
    (4, "climate change"): "climate",
    (4, "tons of"): "ton",
    (4, "store food"): "store",
    (4, "the homing pigeon"): "message",
    (4, "stop doing"): "drop",
    (4, "right away"): "right away",
    (4, "throw... into the air"): "blow",
    (4, "be away from"): "far",
    (4, "not ... anymore"): "not ... anymore",
    (4, "go straight to..."): "return",
    # Unit 5
    (5, "cut up bananas"): "cut up",
    (5, "pour … into …"): "pour sth into sth",
    (5, "cut tomatoes into pieces"): "cut sth in / into sth",
    (5, "do with"): "do with",
    (5, "mashed potatoes"): "mash",
    (5, "mix the vegetables"): "mix",
    (5, "take…out of…"): "put sth back",
    (5, "put back into…"): "put sth back",
    (5, "a banana milk shake"): "mix",
    (5, "stir-fried eggs and tomatoes"): "stir-fry",
    (5, "go boating"): "go boating",
    (5, "beef with black pepper"): "pepper",
    (5, "steamed fish"): "steamed fish",
    (5, "hot and sour soup"): "sour",
    (5, "taste delicious"): "tasty",
    (5, "a popular Chinese dish"): "popularity",
    (5, "get into her dream university"): "university",
    (5, "along with sb/sth"): "along with sb/sth",
    (5, "according to"): "according to",
    (5, "fill ... with…"): "fill sth with sth",
    (5, "Thanks to …"): "thanks to",
    (5, "stay with a host family"): "host",
    (5, "at least"): "least",
    (5, "think of"): "memory",
    (5, "show love to others"): "sweetness",
    (5, "it’s a …way to do"): "recipe",
    (5, "one by one"): "one by one",
    (5, "a glass of grape juice"): "grape",
    (5, "a spoon of sugar"): "spoon",
    (5, "a slice of bread"): "slice",
    (5, "cook for 45 minutes"): "boil",
    (5, "send meals"): "serve",
    (5, "keep it warm"): "warm up",
    (5, "reach the island"): "island",
    (5, "cut up"): "cut up",
    (5, "depend on"): "depend",
    (5, "go back to"): "go back to",
    (5, "movie stars"): "photograph",
    (5, "lead to"): "lead to",
    (5, "a new record"): "competition",
    # Unit 6
    (6, "work hard at maths"): "engineer",
    (6, "grow up"): "grow up",
    (6, "realize one’s dream"): "realize",
    (6, "make a plan"): "plan",
    (6, "practise my drawing skills"): "painter",
    (6, "dream job"): "dream",
    (6, "keep on doing"): "keep on doing sth",
    (6, "be sure about..."): "be sure about",
    (6, "in the future"): "in the future",
    (6, "take a hot bath"): "bath",
    (6, "a book of essays"): "essay",
    (6, "be able to"): "able",
    (6, "stick to sth"): "stick",
    (6, "have (...) to do with sb/sth"): "have sth to do with sb/sth",
    (6, "take up"): "take up",
    (6, "fail to do sth"): "fail",
    (6, "set a goal"): "mini-goal",
    (6, "remind sb of sth"): "remind",
    (6, "put out"): "put out",
    (6, "find out"): "find out",
    (6, "form good habits"): "form",
    (6, "last but not least"): "last",
    (6, "lose hope"): "confidence",
    (6, "achieve one’s goal"): "achieve",
    (6, "spare time to help"): "spare",
    (6, "be busy doing sth."): "worker",
    (6, "prepare for"): "prepare for",
    (6, "have a picnic"): "lovely",
    (6, "for a while"): "silent",
    (6, "fight sb’s way through sth."): "fight",
    (6, "too...to..."): "too ... to ...",
    (6, "a little bit"): "poor",
    # Unit 7
    (7, "live on earth"): "earth",
    (7, "in outer space"): "outer",
    (7, "take over"): "take over",
    (7, "climate change"): "climate",
    (7, "keep on exploring"): "keep on doing sth",
    (7, "turn deserts into forests"): "forest",
    (7, "live to be..."): "length",
    (7, "health care"): "medical",
    (7, "transport system"): "transport",
    (7, "over 100 years old"): "length",
    (7, "length of life"): "length",
    (7, "future predictions"): "prediction",
    (7, "traffic accidents"): "traffic",
    (7, "be positive about sth."): "positive",
    (7, "health care technology"): "technology",
    (7, "space pilot"): "pilot",
    (7, "AI expert"): "expert",
    (7, "smart refrigerator"): "refrigerator",
    (7, "in many ways"): "system",
    (7, "prepare for sth."): "prepare for",
    (7, "emotional intelligence"): "intelligence",
    (7, "save a lot of time"): "save",
    (7, "change the world"): "develop",
    (7, "take steps"): "task",
    (7, "meet sb.’s needs"): "service",
    (7, "run away from"): "run away from",
    (7, "public transport"): "public",
    (7, "stay close to nature"): "close",
    (7, "depend on"): "depend",
    (7, "look into sth."): "research",
    (7, "be curious about…"): "be curious about",
    (7, "for one thing"): "for one thing",
    (7, "inspire sb. to do sth."): "inspire sb to do sth",
    (7, "space station"): "station",
    (7, "in new ways"): "invention",
    (7, "in imaginary worlds or societies"): "sci-fi",
    # Unit 8
    (8, "forms of communication"): "communication",
    (8, "talk face to face"): "communication",
    (8, "send text messages"): "message",
    (8, "use sign language"): "sign",
    (8, "make up (with sb.)"): "make up (with sb)",
    (8, "in person"): "in person",
    (8, "worry about"): "worry about",
    (8, "drop sb. a line"): "line",
    (8, "right away"): "right away",
    (8, "helpful speech"): "speech",
    (8, "get nervous"): "nervous",
    (8, "show interest in…"): "interest",
    (8, "personal information"): "personal",
    (8, "argue with…"): "argue",
    (8, "move on to another topic"): "move on",
    (8, "find out"): "find out",
    (8, "pay attention to"): "attention",
    (8, "by yourself"): "yourself",
    (8, "social media"): "social",
    (8, "keep…away from…"): "keep (...) away from ...",
    (8, "take place"): "take place",
    (8, "benefit from..."): "benefit",
    (8, "cover all costs"): "cost",
    (8, "go for a picnic"): "pet",
    (8, "stay safe"): "risk",
    (8, "whether you like it or not"): "once",
    (8, "become a big part of"): "app",
    (8, "allow sb. to do sth."): "allow sb to do sth",
    (8, "stay on trend"): "app",
    (8, "avoid doing sth."): "avoid doing sth",
    (8, "be aware of"): "be aware of",
}

EXPLICIT_SENTENCE_HOST: dict[tuple[int, int, str], str] = {}

# Sentence match hints (substring -> host entry term) for clean 100% deterministic mapping.
SENTENCE_HOST_BY_SUBSTR: list[tuple[int, str, str]] = [
    # Unit 1
    (1, "Guest-Greeting Pine", "ancient"),
    (1, "Did you do anything interesting", "anywhere"),
    (1, "steamed chicken soup", "especially"),
    (1, "go on a holiday somewhere", "somewhere"),
    (1, "nothing but stay in the hotel", "nothing but"),
    (1, "Russian people built this museum", "victory"),
    (1, "reminds us that war is terrible", "remind"),
    (1, "glass “tears” falling down", "artwork"),
    (1, "finally at peace", "peace"),
    (1, "go over budget", "budget"),
    (1, "getting a little forgetful", "forgetful"),
    (1, "A holiday is a time to relax", "vacation"),
    (1, "scuba diving in the ocean", "coral"),
    # Unit 2
    (2, "sort the things into those boxes", "sort"),
    (2, "take care of them every day", "chore"),
    (2, "show them our new house", "arrival"),
    (2, "give me a lift", "give sb a lift"),
    (2, "standing in the cold wind", "journey"),
    (2, "plate of freshly-made biscuits", "biscuit"),
    (2, "feel at home here", "community"),
    (2, "cover the animals and paint", "cover"),
    (2, "East or west, home is best", "apartment"),
    (2, "Nothing is worse than giving up our home", "joy"),
    # Unit 3
    (3, "encourages Chen Jie to perform", "perform"),
    (3, "not as outgoing as you", "outgoing"),
    (3, "population of Chicago", "population"),
    (3, "Chicago's weather more than Guangzhou's", "rainfall"),
    (3, "pleasant temperature in January", "pleasant"),
    (3, "knowing their friends", "friendship"),
    (3, "plays badminton better than I do", "compare"),
    (3, "making a mistake", "make a mistake"),
    (3, "made a difference", "difference"),
    (3, "silver lining", "silver"),
    (3, "lending a hand", "lend (sb) a hand"),
    (3, "We are different, but we can be stronger together", "difference"),
    (3, "better to share than to fight", "solution"),
    # Unit 4
    (4, "What’s amazing about the blue whale", "whale"),
    (4, "Which animal runs the fastest", "cheetah"),
    (4, "one of the most popular subjects", "subject"),
    (4, "symbol of goodness", "goodness"),
    (4, "especially in mid-October", "ginkgo"),
    (4, "where and how far away the food is", "communicate"),
    (4, "people, plants and animals are all connected", "connected"),
    (4, "protect one of the most amazing animals", "protect"),
    (4, "blue whale dies at sea", "ocean"),
    (4, "frogs play an important role", "frog"),
    (4, "watching blue whale swim", "whale"),
    (4, "cannot live without them", "without"),
    (4, "running as fast as he could", "message"),
    # Unit 5
    (5, "Why do we learn to cook", "simple"),
    (5, "make mashed potatoes", "mash"),
    (5, "It looks so good! How simple!", "simple"),
    (5, "Add some salt and sugar", "ingredient"),
    (5, "looks fantastic", "Christmas"),
    (5, "tablespoon of butter", "tablespoon"),
    (5, "love made visible", "visible"),
    (5, "warm up and enjoy a taste", "warm up"),
    (5, "new recipes from other countries", "recipe"),
    (5, "Guoqiao Rice Noodles was born", "born"),
    (5, "living in Yunnan Province", "couple"),
    (5, "share the apple pie", "pie"),
    (5, "happiness and love", "sweetness"),
    (5, "Pizza is one of the most popular", "popularity"),
    # Unit 6
    (6, "want to be when you grow up", "grow up"),
    (6, "fireman needs to be strong", "fireman"),
    (6, "Not everyone knows what they want to be", "engineer"),
    (6, "try your best at school", "try one's best"),
    (6, "tired of city life", "be tired of"),
    (6, "have to do with self-improvement", "self-improvement"),
    (6, "resolutions have one thing in common", "resolution"),
    (6, "plan them wisely", "wisely"),
    (6, "happy to explain it", "relationship"),
    (6, "year draws to a close", "draw to a close"),
    (6, "Dream big, plan well", "achieve"),
    (6, "continue with my boring work", "worker"),
    # Unit 7
    (7, "sci-fi film is coming out", "sci-fi"),
    (7, "climate change be worse", "worse"),
    (7, "less land to grow food", "farmland"),
    (7, "cure for cancer in 50 years", "cure"),
    (7, "study at home or any place", "education"),
    (7, "solve small health problems", "medical"),
    (7, "almost out of some food", "refrigerator"),
    (7, "disasters and emergencies happen", "disaster"),
    (7, "important qualities that people in the future", "quality"),
    (7, "good ideas for making art", "creativity"),
    (7, "invite friends to drop in", "guest"),
    (7, "come true as long as I study hard", "as long as"),
    (7, "Seize the day", "futurist"),
    (7, "better understand the real world", "sci-fi"),
    # Unit 8
    (8, "see you at 7:15", "meeting"),
    (8, "show you around", "show sb around"),
    (8, "Texting can make things worse", "communication"),
    (8, "stay calm and say sorry", "calm"),
    (8, "face-to-face talk usually works the best", "in person"),
    (8, "such worries", "worry about"),
    (8, "pretend to be nice", "sincere"),
    (8, "having conversations much easier", "communication"),
    (8, "Education Talk event", "event"),
    (8, "excellent opportunity for students", "opportunity"),
    (8, "great honour to have you speak", "honour"),
    (8, "key to success in life", "communication"),
    (8, "post anything online, think it over", "private"),
]

WP_HOST_BY_SUBSTR: list[tuple[int, str, str]] = [
    # Unit 1
    (1, "strange adj.", "strange"),
    (1, "amazing adj.", "amazing"),
    (1, "camp v.& n.", "camp"),
    (1, "someone pron.", "anywhere"),
    (1, "something pron.", "nothing"),
    (1, "excited adj.", "excited"),
    (1, "bored adj.", "bored"),
    (1, "silk n.", "silk"),
    (1, "comfortable adj.", "comfortable"),
    (1, "somewhere adv.", "somewhere"),
    (1, "scarf n.", "scarf"),
    (1, "fight v.", "fight"),
    (1, "sleep v.", "sleep"),
    (1, "forget v.", "forget"),
    (1, "peace n.", "peace"),
    (1, "easy adj.", "easily"),
    (1, "sick adj.", "sick"),
    (1, "good adj. well adv.", "sick"),
    (1, "regular adj.", "regular"),
    (1, "surprised adj.", "surprised"),
    (1, "deer n.", "deer"),
    (1, "probably adv.", "probably"),
    (1, "Russia n.", "Russian"),
    # Unit 2
    (2, "invite v.", "invite"),
    (2, "sweep v.", "sweep"),
    (2, "feed -- fed", "chore"),
    (2, "hang v.", "hang up"),
    (2, "grow v.--grew", "balcony"),
    (2, "dead adj.", "dead"),
    (2, "careful adj.", "careful"),
    (2, "plan v./n.", "plan"),
    (2, "familiar adj.", "familiar"),
    (2, "describe v.", "describe"),
    (2, "write v.", "writer"),
    (2, "fresh adj.", "freshly"),
    (2, "nod v./n.", "nod"),
    (2, "joy n.", "joy"),
    (2, "smell v./n.", "smell"),
    (2, "decorate v.", "decorate"),
    # Unit 3
    (3, "compare v.", "compare"),
    (3, "shy adj.", "shy"),
    (3, "lazy adj.", "lazy"),
    (3, "solve v.", "solve"),
    (3, "perform v.", "perform"),
    (3, "congratulate v.", "congratulation"),
    (3, "appearance n.", "appearance"),
    (3, "attend v.", "attend"),
    (3, "pleasure n.", "pleasure"),
    (3, "person n.", "personality"),
    (3, "humour n.", "humour"),
    (3, "direct adj.", "direct"),
    (3, "similar adj.", "similarity"),
    (3, "honest adj.", "honest"),
    (3, "sense n.", "sense"),
    (3, "character n.", "character"),
    (3, "exchange v.&n.", "exchange"),
    (3, "accident n.", "accident"),
    (3, "expect v.", "expect"),
    (3, "touch v.", "touch"),
    # Unit 4
    (4, "choice 选项", "for this reason"),
    (4, "globe 地球", "planet"),
    (4, "heavy adj.", "heavy"),
    (4, "long adj.--- length", "length"),
    (4, "free adj.", "free"),
    (4, "appear v.", "appear"),
    (4, "good adj. --- better", "goodness"),
    (4, "cute adj.", "cute"),
    (4, "big adj.", "large"),
    (4, "connect v.", "connect"),
    (4, "imagine v.", "imagine"),
    (4, "disappointed adj.", "disappointed"),
    (4, "action n.", "action"),
    (4, "amazing惊人的", "amazing"),
    (4, "weigh v.", "weigh"),
    (4, "tiny adj.", "tiny"),
    (4, "sad adj.", "disappointed"),
    (4, "protect v.", "protect"),
    (4, "importance n.", "importance"),
    # Unit 5
    (5, "mix v.", "mix"),
    (5, "mash v.", "mash"),
    (5, "heat v.", "heat"),
    (5, "boil v.", "boil"),
    (5, "simple adj.", "simple"),
    (5, "instruct v.", "instruction"),
    (5, "mess n.", "mess"),
    (5, "steam v.", "steamed fish"),
    (5, "popular adj.", "popularity"),
    (5, "sweet adj.", "sweetness"),
    (5, "visible可见的", "visible"),
    (5, "memorize v.", "memory"),
    (5, "think v.", "memory"),
    (5, "pretty adj.", "pretty"),
    (5, "wife n.", "wife"),
    (5, "separate v.", "separate"),
    (5, "place n.", "take place"),
    (5, "least adj.", "least"),
    # Unit 6
    (6, "you pron.", "yourself"),
    (6, "direct v.", "director"),
    (6, "music n.", "musician"),
    (6, "fireman n.", "fireman"),
    (6, "design v.", "designer"),
    (6, "lawyer n.", "lawyer"),
    (6, "photographer n.", "photographer"),
    (6, "actress n.", "actress"),
    (6, "tire v.", "be tired of"),
    (6, "able adj.", "able"),
    (6, "achieve v.", "achieve"),
    (6, "health n.", "health"),
    (6, "confident adj.", "confident"),
    (6, "wise adj.", "wisely"),
    (6, "organise v.", "organized (= organised)"),
    (6, "possible adj.", "possible"),
    (6, "introduce v.", "introduce"),
    (6, "fail v.", "fail"),
    # Unit 7
    (7, "prediction  n.", "prediction"),
    (7, "bad adj.", "worse"),
    (7, "little adj.", "less"),
    (7, "long adj.", "length"),
    (7, "win v.", "winner"),
    (7, "efficient adj.", "efficient"),
    (7, "education n.", "education"),
    (7, "shall modal v.", "shall"),
    (7, "challenge v.", "challenging"),
    (7, "future n.", "futurist"),
    (7, "create v.", "creativity"),
    (7, "possible adj.", "impossible"),
    (7, "intelligence n.", "intelligence"),
    (7, "emotional adj.", "emotional"),
    (7, "accept v.", "accept"),
    (7, "develop v.", "develop"),
    (7, "German adj.&n.", "German"),
    (7, "value n.", "valuable"),
    (7, "medicine n.", "medical"),
    (7, "depend v.", "depend"),
    # Unit 8
    (8, "communicate v.", "communication"),
    (8, "rehearsal n.", "rehearsal"),
    (8, "speaker n.", "speaker"),
    (8, "argue v.", "argue"),
    (8, "prefer v.", "prefer"),
    (8, "expression n.", "expression"),
    (8, "difficulty n.", "difficulty"),
    (8, "training n.", "training"),
    (8, "reunion n.", "reunion"),
    (8, "stranger n.", "stranger"),
    (8, "personal adj.", "personal"),
    (8, "impolite adj.", "impolite"),
    (8, "worry v.", "worry about"),
    (8, "reasonable adj.", "reasonable"),
    (8, "invite v.", "invite"),
    (8, "visit v.", "show sb around"),
    (8, "friend n.", "friendship"),
    (8, "misunderstanding n.", "misunderstanding"),
    (8, "benefit v./n.", "benefit"),
    (8, "honour n.", "honour"),
    (8, "medium n.", "medium"),
]


def normalize_term(raw: str) -> str:
    return re.sub(r"（.*?）", "", raw).strip().lower()


def normalize_phrase_label(text: str) -> str:
    cleaned = text.strip()
    cleaned = cleaned.replace("…", "...").replace("’", "'")
    cleaned = re.sub(r"\bsb\.", "sb", cleaned)
    cleaned = re.sub(r"\bsth\.", "sth", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def render_new_entry(spec: dict[str, Any]) -> list[str]:
    """Render a new entry dict in word-study-a4.md format."""
    stars = "⭐" * spec["stars"]
    lines: list[str] = [
        f"## {spec['term']}  {spec['ipa']}     {stars}  【必掌握】",
        f"- 过关模块：{spec['section']}",
        "",
    ]
    for pos in spec["pos"]:
        lines.append(f"#### {pos['heading']}")
        lines.append("")
        senses = pos["senses"]
        if len(senses) == 1:
            s = senses[0]
            lines.append(f"- 释义：{s['en']}\t{s['zh']}")
            lines.append(f"- 例句：{s['ex_en']}  /  {s['ex_zh']}")
        else:
            for idx, s in enumerate(senses, start=1):
                lines.append(f"##### {idx}. 释义：{s['en']}\t{s['zh']}")
                lines.append(f"- 例句：{s['ex_en']}  /  {s['ex_zh']}")
        if "countability" in pos:
            lines.append(f"- 可数性：{pos['countability']}")
        if "verb_type" in pos:
            lines.append(f"- 类型：{pos['verb_type']}")
        if "forms" in pos:
            lines.append(f"- 变化：{pos['forms']}")
        if "comparison" in pos:
            lines.append(f"- 比较级与最高级：{pos['comparison']}")
        if "antonyms" in pos:
            lines.append(f"- 反义词：{pos['antonyms']}")
        for note in pos.get("notes", []):
            lines.append(f"- 用法说明：{note}")
        lines.append("")

    lines.append("#### 常用短语与考试搭配")
    lines.append("")
    for idx, p in enumerate(spec.get("phrases", []), start=1):
        p_text, p_zh, ex_en, ex_zh = p[:4]
        lines.append(f"#### {idx}. `{p_text}`     {p_zh}")
        lines.append("")
        lines.append(f"- 例句：{ex_en}  /  {ex_zh}")
        if len(p) > 4 and p[4]:
            lines.append(f"- 结构/用法：{p[4]}")
        lines.append("")

    if spec.get("notes"):
        lines.append("#### 英美用法提示")
        lines.append("")
        for note in spec["notes"]:
            lines.append(f"- {note}")
        lines.append("")

    lines.append("#### 词族与词根")
    lines.append("")
    for wf in spec.get("word_family", []):
        lines.append(f"- {wf}")
    lines.append(f"- 记忆方法：{spec['memory_tip']}")
    lines.append("")
    lines.append("---")
    lines.append("")
    return lines


def parse_existing_markdown(path: Path) -> tuple[list[str], dict[int, list[dict[str, Any]]]]:
    """Split word-study-a4.md into header lines and per-unit entry blocks."""
    lines = path.read_text(encoding="utf-8").splitlines()
    header: list[str] = []
    units: dict[int, list[dict[str, Any]]] = {}
    cur_unit: int | None = None
    cur_entry: dict[str, Any] | None = None

    for line in lines:
        if m := UNIT_RE.match(line):
            if cur_entry is not None and cur_unit is not None:
                units[cur_unit].append(cur_entry)
                cur_entry = None
            cur_unit = int(m.group(1))
            units.setdefault(cur_unit, [])
            continue
        if line.startswith("### 跨单元复现必掌握词汇索引"):
            # Strip previous cross-unit index if re-running idempotently
            continue
        if cur_unit is not None and (m := ENTRY_HEAD_RE.match(line)):
            if cur_entry is not None:
                units[cur_unit].append(cur_entry)
            cur_entry = {
                "term": m.group(1).strip(),
                "ipa": m.group(2).strip(),
                "stars": m.group(3),
                "lines": [line],
            }
            continue
        if cur_unit is None:
            header.append(line)
        elif cur_entry is not None:
            cur_entry["lines"].append(line)

    if cur_entry is not None and cur_unit is not None:
        units[cur_unit].append(cur_entry)
    return header, units


def find_entry_by_key(key: str, pref_unit: int, index_by_unit: dict[int, dict[str, dict]], global_index: dict[str, dict]) -> dict | None:
    norm = normalize_term(key)
    if norm in index_by_unit.get(pref_unit, {}):
        return index_by_unit[pref_unit][norm]
    if norm in global_index:
        return global_index[norm]
    # Try matching organized (= organised) style variants
    for k, entry in index_by_unit.get(pref_unit, {}).items():
        if norm in k or k == norm:
            return entry
    for k, entry in global_index.items():
        if norm == k or k.startswith(norm + " "):
            return entry
    return None


def insert_before_section(entry_lines: list[str], anchors: list[str], block_lines: list[str]) -> list[str]:
    """Insert block_lines before the first matching anchor heading (or before trailing '---')."""
    for i, line in enumerate(entry_lines):
        if line.strip() in anchors:
            return entry_lines[:i] + block_lines + entry_lines[i:]
    for i in range(len(entry_lines) - 1, -1, -1):
        if entry_lines[i].strip() == "---":
            return entry_lines[:i] + block_lines + entry_lines[i:]
    return entry_lines + block_lines


def add_review_source_tag(entry: dict[str, Any], tag: str) -> None:
    entry.setdefault("review_sources", [])
    if tag not in entry["review_sources"]:
        entry["review_sources"].append(tag)
    entry["must_master"] = True


def apply_entry_updates(entry: dict[str, Any]) -> None:
    """Update an entry's lines in-place with 【必掌握】, review sources, phrases, sentences, and word power."""
    lines = list(entry["lines"])
    # 1. Heading & - 过关模块：
    if entry.get("must_master"):
        head = lines[0]
        if "【必掌握】" not in head:
            lines[0] = f"{head.rstrip()}  【必掌握】"
        sources = entry.get("review_sources", [])
        if sources:
            src_line = "- 过关模块：" + "；".join(sources)
            # Replace existing - 过关模块： or insert after heading
            if len(lines) > 1 and lines[1].startswith("- 过关模块："):
                lines[1] = src_line
            else:
                lines.insert(1, src_line)

    # 2. Mark or append phrases under #### 常用短语与考试搭配
    phrase_updates: list[dict[str, str]] = entry.get("add_phrases", [])
    if phrase_updates:
        try:
            sec_idx = lines.index("#### 常用短语与考试搭配")
        except ValueError:
            sec_idx = -1

        if sec_idx == -1:
            # Create #### 常用短语与考试搭配 before #### 词族与词根 / #### 常考变形 / ---
            new_sec = ["#### 常用短语与考试搭配", ""]
            for idx, p in enumerate(phrase_updates, start=1):
                new_sec.extend([
                    f"#### {idx}. `{p['en']}`     {p['zh']}  [必掌握]",
                    "",
                    f"- 例句：{p['ex_en']}  /  {p['ex_zh']}",
                    "",
                ])
            lines = insert_before_section(lines, ["#### 常考变形", "#### 词族与词根", "#### 英美用法提示", "#### 易错点", "#### 易混结构"], new_sec)
        else:
            # Find end of phrases section
            end_idx = len(lines)
            for i in range(sec_idx + 1, len(lines)):
                if lines[i].startswith("#### ") and not re.match(r"^#### \d+\.", lines[i]):
                    end_idx = i
                    break
                if lines[i].strip() == "---":
                    end_idx = i
                    break

            existing_phrase_nums = []
            for i in range(sec_idx + 1, end_idx):
                if m := PHRASE_HEAD_RE.match(lines[i]):
                    existing_phrase_nums.append((i, int(m.group(1)), m.group(2), m.group(3)))

            next_num = max((n for _, n, _, _ in existing_phrase_nums), default=0) + 1
            to_append: list[str] = []

            for p in phrase_updates:
                p_norm = re.sub(r"[^a-z0-9]+", " ", p["en"].lower()).strip()
                matched_idx = None
                for line_i, _, ex_text, _ in existing_phrase_nums:
                    ex_norm = re.sub(r"[^a-z0-9]+", " ", ex_text.lower()).strip()
                    if ex_norm == p_norm or (len(p_norm) >= 6 and (p_norm in ex_norm or ex_norm in p_norm)):
                        matched_idx = line_i
                        break
                if matched_idx is not None:
                    if "[必掌握]" not in lines[matched_idx]:
                        lines[matched_idx] = f"{lines[matched_idx].rstrip()}  [必掌握]"
                else:
                    # Avoid duplicating across reruns
                    if any(f"`{p['en']}`" in l for l in lines[sec_idx:end_idx]):
                        continue
                    to_append.extend([
                        f"#### {next_num}. `{p['en']}`     {p['zh']}  [必掌握]",
                        "",
                        f"- 例句：{p['ex_en']}  /  {p['ex_zh']}",
                        "",
                    ])
                    next_num += 1

            if to_append:
                lines = lines[:end_idx] + to_append + lines[end_idx:]

    # 3. Add #### 过关必背句型
    sents: list[dict[str, str]] = entry.get("add_sentences", [])
    if sents:
        # Check if section already exists
        if "#### 过关必背句型" not in lines:
            sec_block = ["#### 过关必背句型", ""]
            for s in sents:
                sec_block.append(f"- 句型：{s['en']}  /  {s['zh']}  [{s['section']}]")
            sec_block.append("")
            lines = insert_before_section(lines, ["#### 常考变形", "#### 词族与词根", "#### 英美用法提示", "#### 易错点", "#### 易混结构"], sec_block)

    # 4. Add #### 常考变形 / Word Power items
    wps: list[dict[str, str]] = entry.get("add_word_power", [])
    if wps:
        if "#### 常考变形" in lines:
            wp_idx = lines.index("#### 常考变形")
            end_idx = len(lines)
            for i in range(wp_idx + 1, len(lines)):
                if lines[i].startswith("#### ") or lines[i].strip() == "---":
                    end_idx = i
                    break
            insert_rows = []
            for wp in wps:
                if not any(wp["raw"] in l for l in lines[wp_idx:end_idx]):
                    insert_rows.append(f"- `{wp['raw']}`     过关词形拓展（{wp['section']}）  [必掌握]")
            if insert_rows:
                lines = lines[:end_idx] + insert_rows + [""] + lines[end_idx:]
        else:
            wp_block = ["#### 常考变形", ""]
            for wp in wps:
                wp_block.append(f"- `{wp['raw']}`     过关词形拓展（{wp['section']}）  [必掌握]")
            wp_block.append("")
            lines = insert_before_section(lines, ["#### 词族与词根", "#### 英美用法提示", "#### 易错点", "#### 易混结构"], wp_block)

    entry["lines"] = lines


def synthesize_phrase_example(en: str, zh: str, unit_sentences: list[dict[str, str]]) -> tuple[str, str]:
    """Use a matching review sentence if available, otherwise return a concise natural example."""
    en_clean = normalize_phrase_label(en)
    core_words = [w for w in re.findall(r"[a-z]+", en_clean.lower()) if w not in ("sb", "sth")]
    for s in unit_sentences:
        low = s["en"].lower()
        if core_words and all(re.search(r"\b" + re.escape(w), low) for w in core_words[:3]):
            return s["en"], s["zh"]

    # Deterministic fallback example templates covering remaining school phrases cleanly
    CUSTOM_EXAMPLES: dict[str, tuple[str, str]] = {
        "take music lessons": ("She takes music lessons every Saturday morning.", "她每周六早上上音乐课。"),
        "go to a festival": ("Many families go to a festival in the city square.", "许多家庭去城市广场参加节日活动。"),
        "go to a summer camp": ("I plan to go to a summer camp in July.", "我计划七月份去参加夏令营。"),
        "go on holiday/vacation": ("We will go on holiday in Yunnan this August.", "今年八月我们将去云南度假。"),
        "show you some photos/show some photos to you": ("Let me show you some photos from my trip.", "让我给你展示一些我旅行的照片。"),
        "at the festival": ("People enjoyed traditional music at the festival.", "人们在节日期间欣赏了传统音乐。"),
        "talk about holiday activities and experiences": ("Students talked about holiday activities and experiences in class.", "学生们在课堂上谈论假期活动和经历。"),
        "uncertain people, things or places": ("Indefinite pronouns refer to uncertain people, things or places.", "不定代词用来指代不确定的人、事或地点。"),
        "rain heavily": ("It began to rain heavily when we got to the town.", "我们到达古镇时开始下起大雨。"),
        "get to the old town": ("We took a bus to get to the old town before noon.", "我们中午前乘公交车到达了古镇。"),
        "a few days": ("We stayed in the countryside for a few days.", "我们在乡下待了几天。"),
        "a double rainbow in the sky": ("After the rain, we saw a double rainbow in the sky.", "雨后，我们在天空中看到了一道双彩虹。"),
        "hear someone shout from outside": ("I heard someone shout from outside the window.", "我听到有人从窗外大喊。"),
        "the metro station": ("The hotel is only five minutes from the metro station.", "旅馆离地铁站只有五分钟路程。"),
        "feel much better": ("After a good night's sleep, I felt much better.", "睡了个好觉后，我感觉好多了。"),
        "walk through the halls": ("We walked through the halls of the Victory Museum.", "我们穿行在胜利博物馆的展厅中。"),
        "a good night's sleep": ("You need a good night's sleep before the exam.", "考试前你需要一夜好眠。"),
        "such a good experience": ("Visiting the ancient palace was such a good experience.", "参观古宫殿是一次如此美好的经历。"),
        "feel like I am walking inside a palace": ("When I entered the metro station, I felt like I was walking inside a palace.", "当我走进地铁站时，感觉就像走在宫殿里。"),
        "take out his accordion": ("He took out his accordion and played a Russian song.", "他拿出他的手风琴，演奏了一首俄罗斯歌曲。"),
        "regular life": ("After the holiday, everyone returned to regular life.", "假期过后，大家都回到了日常生活。"),
        "rest your mind and body": ("A quiet weekend helps rest your mind and body.", "安静的周末有助于放松身心。"),
        "make a noise": ("Please don't make a noise in the reading room.", "请不要在阅览室里制造噪音。"),
        "go back again": ("The place was so peaceful that we want to go back again.", "那个地方太宁静了，我们还想再去一次。"),
        "do nothing but relax": ("On Sunday afternoon, I did nothing but relax at home.", "周日下午，我在家什么也没做，只是休息。"),
        "a holiday to-do list": ("Write a holiday to-do list before packing your bag.", "打包行李前先列一份假期活动清单。"),
        "be surprised at...": ("Everyone was surprised at the beautiful coral.", "大家都对美丽的珊瑚感到惊讶。"),
        "in Central China": ("Hubei is a province in Central China.", "湖北是位于华中地区的一个省份。"),
        "with sb's help": ("With my teacher's help, I finished the report on time.", "在老师的帮助下，我按时完成了报告。"),
        "learn a lot from other people's cycling experience": ("We can learn a lot from other people's cycling experience.", "我们可以从其他人的骑行经历中学到很多。"),
        "a stunning experience": ("Diving in the clear ocean was a stunning experience.", "在清澈的海洋里潜水是一次绝妙的体验。"),
        "hang out with friends": ("Teenagers like to hang out with friends at weekends.", "青少年喜欢在周末和朋友出去玩。"),
        "sweep the floor": ("Could you please sweep the floor after dinner?", "晚饭后你能扫一下地吗？"),
        "grow flowers on the balcony": ("My grandmother loves to grow flowers on the balcony.", "我奶奶喜欢在阳台上种花。"),
        "pack up things": ("Help me pack up things before the movers arrive.", "在搬家工人来之前帮我收拾东西。"),
        "keep fish in the living room": ("We keep fish in the living room near the window.", "我们在客厅靠窗的地方养鱼。"),
        "water the plants": ("Remember to water the plants every morning.", "记得每天早上给植物浇水。"),
        "feed the fish": ("It is my chore to feed the fish every day.", "每天喂鱼是我的家务。"),
        "mop the floor": ("Dad is mopping the floor in the kitchen.", "爸爸正在厨房拖地。"),
        "get ready before the movers come": ("Let's get ready before the movers come tomorrow.", "明天搬家工人来之前我们先把东西准备好。"),
        "stay out until eleven": ("Don't stay out until eleven on school nights.", "上学日晚上不要在外面待到十一点。"),
        "borrow your chess set": ("May I borrow your chess set for the weekend?", "周末我可以借用你的国际象棋吗？"),
        "clean up the community": ("Volunteers helped clean up the community park.", "志愿者们帮忙打扫了社区公园。"),
        "get ready for their arrival": ("We cleaned the bedroom to get ready for their arrival.", "我们打扫了卧室，为他们的到来做好准备。"),
        "by the window": ("Grandma likes reading by the window.", "奶奶喜欢在窗边看书。"),
        "make sb feel at home": ("Warm smiles always make guests feel at home.", "温暖的微笑总是让客人感到宾至如归。"),
        "add sth to ...": ("Add some sugar to the warm milk.", "往温牛奶里加些糖。"),
        "plan a treasure hunt": ("Let's plan a treasure hunt in the garden.", "我们在花园里策划一次寻宝游戏吧。"),
        "change to a bus": ("At the station, we changed to a bus to the village.", "在车站，我们换乘公交车去了村里。"),
        "be busy cooking dinner": ("Mum was busy cooking dinner in the kitchen.", "妈妈正在厨房忙着做晚饭。"),
        "after a little while": ("After a little while, the rain stopped.", "过了一会儿，雨停了。"),
        "share the snacks with sb": ("She shared the snacks with her classmates.", "她和同学们分享了零食。"),
        "set the table": ("Please set the table before dinner is ready.", "晚饭做好前请把餐具摆好。"),
        "have a good laugh": ("Everyone had a good laugh at his funny joke.", "大家听了他有趣的笑话都开怀大笑。"),
        "nod with tears in eyes": ("Grandpa nodded with tears in his eyes.", "爷爷含泪点了点头。"),
        "wherever I go": ("Wherever I go, I miss my hometown.", "无论我去哪里，我都会想念我的家乡。"),
        "no matter how long I'm away": ("No matter how long I'm away, home welcomes me.", "无论我离开多久，家都欢迎我。"),
        "pull the heavy luggage into the house": ("He helped pull the heavy luggage into the house.", "他帮忙把沉重的行李拖进屋里。"),
        "bring a pair of scissors": ("Please bring a pair of scissors for the art class.", "美术课请带一把剪刀。"),
        "make a poster": ("We will make a poster about environmental protection.", "我们将制作一张关于环保的海报。"),
        "look really young in it": ("Mum looks really young in this old photo.", "妈妈在这张老照片里显得很年轻。"),
        "make paper-cuts": ("People make paper-cuts during the Spring Festival.", "人们在春节期间做剪纸。"),
        "move your head up and down": ("Nodding means moving your head up and down.", "点头就是上下移动你的头。"),
        "feel free to ask": ("Feel free to ask if anything is unclear.", "如果有什么不清楚的，尽管问。"),
        "give a hand": ("Could you give me a hand with these boxes?", "你能搭把手帮我搬这些箱子吗？"),
        "something important or with a high price": ("Treasure means something important or with a high price.", "宝藏指重要的或价格很高的东西。"),
        "do the laundry": ("I help my parents do the laundry on Sundays.", "我周日帮父母洗衣服。"),
        "fold the clothes": ("She learned to fold the clothes neatly.", "她学会了把衣服叠整齐。"),
        "be adopted by": ("The little girl was adopted by a kind family.", "小女孩被一个善良的家庭收养了。"),
        "go to a university": ("He studied hard to go to a good university.", "他努力学习以考上一所好大学。"),
        "it's no good talking about it": ("It's no good talking about it without taking action.", "光说不做是没有用的。"),
        "give up all reading, sewing, and farming": ("She had to give up all reading, sewing, and farming.", "她不得不放弃所有的阅读、缝纫和农活。"),
        "go blind": ("In the story, Mary went blind after a serious illness.", "在故事里，玛丽生了一场大病后失明了。"),
        "sit in the darkness": ("She sat in the darkness, listening to the wind.", "她坐在黑暗中，倾听风声。"),
        "peace in sb's heart": ("Kind words brought peace in her heart.", "善意的话语让她内心平静。"),
        "at dusk": ("Birds flew back to the forest at dusk.", "黄昏时分，鸟儿飞回了森林。"),
        "solve the problem": ("Let's work together to solve the problem.", "让我们一起努力解决这个问题。"),
        "play the Chinese flute better": ("She practises daily to play the Chinese flute better.", "她每天练习以把中国笛子吹得更好。"),
        "win the first prize": ("Our class won the first prize in the competition.", "我们班在比赛中获得了一等奖。"),
        "take part in the school music festival": ("Many students took part in the school music festival.", "许多学生参加了学校的音乐节。"),
        "look very similar": ("The twins look very similar in appearance.", "这对双胞胎在外貌上看起来很相似。"),
        "work as hard as": ("He works as hard as his elder brother.", "他和哥哥一样努力学习。"),
        "spend your spare time": ("How do you spend your spare time on weekends?", "周末你如何度过空闲时间？"),
        "our pleasure": ("Thank you for helping us! — It's our pleasure.", "谢谢你们的帮助！——这是我们的荣幸。"),
        "make a great team": ("With different strengths, we make a great team.", "凭着各自的优势，我们组成了一支出色的团队。"),
        "congratulations on": ("Congratulations on winning the singing match!", "祝贺你在歌唱比赛中获胜！"),
        "learn from": ("We should learn from each other's strong points.", "我们应该向彼此的优点学习。"),
        "average rainfall": ("The average rainfall in July is quite high here.", "这里七月的平均降雨量相当高。"),
        "be alike": ("Though they are brothers, they are not very alike.", "虽然他们是兄弟，但性格并不太像。"),
        "a great example": ("She is a great example for all of us.", "她是我们所有人的好榜样。"),
        "have similar hobbies and interests": ("Good friends often have similar hobbies and interests.", "好朋友常常有相似的爱好和兴趣。"),
        "hang out": ("We sometimes hang out at the bookstore after school.", "放学后我们有时去书店闲逛。"),
        "get better at": ("Keep practising and you will get better at English.", "坚持练习，你的英语会变得更好。"),
        "in other ways": ("We are alike in hobbies, though different in other ways.", "我们在爱好上相似，但在其他方面不同。"),
        "kind of": ("This maths problem is kind of difficult for me.", "这道数学题对我来说有点儿难。"),
        "have a great sense of humor": ("Our history teacher has a great sense of humour.", "我们的历史老师很有幽默感。"),
        "be less straightforward": ("He tends to be less straightforward when giving advice.", "他提建议时不那么直率。"),
        "speak in front of people": ("She was too shy to speak in front of people.", "她太害羞，不敢在众人面前讲话。"),
        "by accident": ("I met my primary school friend at the airport by accident.", "我在机场意外遇到了小学朋友。"),
        "speak in a straightforward way": ("A true friend speaks in a straightforward way.", "真正的朋友会直截了当地说话。"),
        "exchange their lives": ("In the novel, the prince and the pauper exchange their lives.", "小说里王子和乞丐互换了人生。"),
        "get great pleasure": ("I get great pleasure from reading classic novels.", "我从阅读经典小说中获得很大乐趣。"),
        "respect others": ("We should learn to respect others' opinions.", "我们应该学会尊重他人的意见。"),
        "be there to listen": ("True friends are always there to listen when you are sad.", "当你难过时，真正的朋友总在身边倾听。"),
        "spare time": ("He enjoys playing chess in his spare time.", "他喜欢在空闲时间下国际象棋。"),
        "touch your heart": ("The touching story will surely touch your heart.", "这个动人的故事一定会触动你的心灵。"),
        "average height": ("The average height of the players is 1.80 metres.", "队员们的平均身高是一米八。"),
        "at the top of": ("There is an old temple at the top of the hill.", "山顶上有一座古老的寺庙。"),
        "take away": ("Please take away the empty plates after lunch.", "午饭后请把空盘子拿走。"),
        "bring back": ("Don't forget to bring back the library book on time.", "别忘了按时把图书馆的书还回来。"),
        "marry sb": ("In the story, the brave hero married the princess.", "在故事里，勇敢的英雄娶了公主。"),
        "leave ... to ...": ("You can leave this task to me.", "你可以把这个任务交给我。"),
        "settle the argument": ("Talking calmly helped them settle the argument.", "冷静交谈帮助他们解决了争论。"),
        "go on": ("Let's go on reading the next paragraph.", "让我们继续读下一段。"),
        "answer the question": ("Who can answer the question in English?", "谁能用英语回答这个问题？"),
        "on earth": ("The blue whale is the largest animal on earth.", "蓝鲸是世界上最大的动物。"),
        "agree with sb": ("I completely agree with you on this point.", "在这一点上我完全同意你。"),
        "land animal": ("The elephant is the largest land animal.", "大象是陆地上最大的动物。"),
        "weigh up to": ("A blue whale can weigh up to 180 tons.", "一头蓝鲸可重达 180 吨。"),
        "one of": ("Bamboo is one of the most useful plants.", "竹子是最有用的植物之一。"),
        "feel free (to do sth)": ("Feel free to ask questions after class.", "课后尽管提问。"),
        "bamboo shoots": ("Pandas love eating fresh bamboo shoots.", "大熊猫喜欢吃新鲜的竹笋。"),
        "use sth to do sth": ("People use bamboo to make folding fans.", "人们用竹子做折扇。"),
        "folding fan": ("He bought a paper folding fan as a gift.", "他买了一把纸折扇作为礼物。"),
        "play an important role in": ("Frogs play an important role in the ecosystem.", "青蛙在生态系统中发挥重要作用。"),
        "such as": ("We grow vegetables such as peas and tomatoes.", "我们种植豌豆和番茄等蔬菜。"),
        "be home to ...": ("The rainforest is home to millions of animals.", "热带雨林是数百万动物的家园。"),
        "at sea": ("Sailors spent three months at sea.", "水手们在海上待了三个月。"),
        "mean a lot to sb": ("Your kind support means a lot to me.", "你善意的支持对我来说很重要。"),
        "climate change": ("Climate change affects plants and animals worldwide.", "气候变化影响着全世界的动植物。"),
        "tons of": ("There are tons of useful books in this library.", "这座图书馆里有大量的有用书籍。"),
        "store food": ("Bees store food in honeycombs for winter.", "蜜蜂把食物储存在蜂巢里过冬。"),
        "the homing pigeon": ("The homing pigeon flew straight back to its home.", "信鸽径直飞回了自己的家。"),
        "stop doing": ("Stop talking and listen carefully to the teacher.", "停止说话，认真听老师讲课。"),
        "throw... into the air": ("He threw the pigeon into the air to send the message.", "他把鸽子抛向空中去传递信息。"),
        "be away from": ("Keep away from dangerous places.", "远离危险的地方。"),
        "go straight to...": ("Go straight to the office after class.", "下课后径直去办公室。"),
        "cut up bananas": ("First, peel and cut up the bananas.", "首先，把香蕉剥皮切碎。"),
        "pour ... into ...": ("Pour the hot milk into the bowl slowly.", "慢慢把热牛奶倒入碗中。"),
        "cut tomatoes into pieces": ("Cut the tomatoes into small pieces before cooking.", "烹饪前把番茄切成小块。"),
        "mashed potatoes": ("Mashed potatoes go well with roast beef.", "土豆泥配烤牛肉很好吃。"),
        "mix the vegetables": ("Mix the vegetables with a spoon of olive oil.", "把蔬菜和一勺橄榄油拌匀。"),
        "take...out of...": ("Take the bread out of the oven carefully.", "小心地把面包从烤箱里取出来。"),
        "put back into...": ("Put the unused butter back into the fridge.", "把没用完的黄油放回冰箱。"),
        "a banana milk shake": ("Let's make a banana milk shake for breakfast.", "我们早餐做一份香蕉奶昔吧。"),
        "stir-fried eggs and tomatoes": ("Stir-fried eggs and tomatoes is a classic Chinese dish.", "番茄炒鸡蛋是一道经典中国菜。"),
        "beef with black pepper": ("My brother ordered beef with black pepper.", "我哥哥点了黑椒牛柳。"),
        "hot and sour soup": ("A bowl of hot and sour soup warms you up quickly.", "一碗酸辣汤能让你很快暖和起来。"),
        "taste delicious": ("The pancakes made by Mum taste delicious.", "妈妈做的烙饼尝起来很美味。"),
        "a popular Chinese dish": ("Peking duck is a popular Chinese dish.", "北京烤鸭是一道受欢迎的中国菜。"),
        "get into her dream university": ("She worked hard to get into her dream university.", "她努力学习以进入她梦想中的大学。"),
        "fill ... with...": ("Fill the glass with fresh apple juice.", "把杯子装满新鲜苹果汁。"),
        "Thanks to ...": ("Thanks to her recipe, the pie tasted amazing.", "多亏了她的食谱，这个派味道极佳。"),
        "stay with a host family": ("She stayed with a friendly host family in London.", "她在伦敦住在一个友好的寄宿家庭里。"),
        "at least": ("Drink at least eight glasses of water every day.", "每天至少喝八杯水。"),
        "think of": ("The sweet smell makes me think of my grandma.", "香甜的味道让我想起我的奶奶。"),
        "show love to others": ("Cooking for family is a warm way to show love to others.", "为家人做饭是向他人表达爱的温暖方式。"),
        "it's a ...way to do": ("It's a great way to bring people together.", "这是把人们聚在一起的好方法。"),
        "a glass of grape juice": ("Would you like a glass of grape juice?", "你想喝一杯葡萄汁吗？"),
        "a spoon of sugar": ("Add a spoon of sugar to the tea.", "往茶里加一勺糖。"),
        "a slice of bread": ("I had a slice of bread and an egg for breakfast.", "我早餐吃了一片面包和一个鸡蛋。"),
        "cook for 45 minutes": ("Cover the pot and cook for 45 minutes.", "盖上锅盖煮 45 分钟。"),
        "send meals": ("She walked to the island to send meals to her husband.", "她走到岛上去给丈夫送饭。"),
        "keep it warm": ("Use a thick pot to keep the soup warm.", "用厚锅来给汤保温。"),
        "reach the island": ("They took a small boat to reach the island.", "他们乘小船到达了那座岛。"),
        "depend on": ("Success depends on hard work and good planning.", "成功取决于努力和周密的计划。"),
        "movie stars": ("Many movie stars attended the film festival.", "许多电影明星出席了电影节。"),
        "a new record": ("She set a new record in the school sports meeting.", "她在校运会上创下了新纪录。"),
        "work hard at maths": ("He decided to work hard at maths to become an engineer.", "他决定努力学习数学以成为一名工程师。"),
        "realize one's dream": ("Keep trying and you will realize your dream.", "坚持不懈，你会实现你的梦想。"),
        "make a plan": ("Let's make a plan for the coming holiday.", "让我们为即将到来的假期制定一个计划。"),
        "practise my drawing skills": ("I practise my drawing skills for an hour daily.", "我每天练习一个小时的绘画技巧。"),
        "dream job": ("Being a photographer is my dream job.", "成为摄影师是我的理想工作。"),
        "keep on doing": ("Keep on reading every day and your vocabulary will grow.", "每天坚持阅读，你的词汇量就会增长。"),
        "take a hot bath": ("Take a hot bath to relax after a busy day.", "忙碌一天后洗个热水澡放松一下。"),
        "a book of essays": ("She is reading a book of essays by a famous writer.", "她正在读一位著名作家的散文集。"),
        "be able to": ("Robots will be able to help with dangerous tasks.", "机器人将能够协助完成危险任务。"),
        "stick to sth": ("Once you make a resolution, stick to it.", "一旦定下决心，就要坚持下去。"),
        "have (...) to do with sb/sth": ("Many resolutions have to do with self-improvement.", "许多决心都与自我提升有关。"),
        "fail to do sth": ("Don't worry if you fail to reach the goal at first.", "如果一开始没能达到目标，不要担心。"),
        "set a goal": ("Set a clear mini-goal at the start of each week.", "每周初设立一个清晰的小目标。"),
        "remind sb of sth": ("This song reminds me of our summer camp.", "这首歌让我想起了我们的夏令营。"),
        "form good habits": ("Teenagers should form good study habits.", "青少年应当养成良好的学习习惯。"),
        "last but not least": ("Last but not least, thank you all for coming.", "最后但同样重要的是，感谢各位的到来。"),
        "lose hope": ("Never lose hope even when things seem hard.", "即使事情看起来很艰难，也永远不要失去希望。"),
        "achieve one's goal": ("Plan well so you can achieve your goal.", "周密规划，这样你就能实现目标。"),
        "spare time to help": ("She always spares time to help her classmates.", "她总是留出时间帮助同学。"),
        "be busy doing sth": ("The ants are busy collecting food for winter.", "蚂蚁们正忙着为冬天收集食物。"),
        "have a picnic": ("Let's have a picnic by the lake this Sunday.", "这周日我们去湖边野餐吧。"),
        "for a while": ("Rest for a while before continuing your work.", "继续工作前先休息一会儿。"),
        "fight sb's way through sth": ("They fought their way through the heavy snow.", "他们冒着大雪奋力前行。"),
        "a little bit": ("I felt a little bit nervous before the speech.", "演讲前我感到有点儿紧张。"),
        "live on earth": ("Humans and animals live on earth together.", "人类和动物共同生活在地球上。"),
        "in outer space": ("Astronauts work in outer space stations.", "宇航员在太空站工作。"),
        "keep on exploring": ("Scientists will keep on exploring the ocean.", "科学家们将继续探索海洋。"),
        "turn deserts into forests": ("People worked hard to turn deserts into forests.", "人们努力将沙漠变成森林。"),
        "live to be...": ("Many people may live to be over 100 years old.", "许多人或许能活到一百多岁。"),
        "health care": ("Better health care helps people live longer.", "更好的医疗保健帮助人们活得更久。"),
        "transport system": ("A green transport system reduces air pollution.", "绿色交通系统减少空气污染。"),
        "over 100 years old": ("My great-grandmother is over 100 years old.", "我的曾祖母超过一百岁了。"),
        "length of life": ("Healthy habits increase the length of life.", "健康的习惯延长生命的长度。"),
        "future predictions": ("Some future predictions in sci-fi came true.", "科幻作品中的一些未来预测成为了现实。"),
        "traffic accidents": ("Smart cars help reduce traffic accidents.", "智能汽车有助于减少交通事故。"),
        "be positive about sth": ("Stay positive about the challenges ahead.", "对未来的挑战保持乐观。"),
        "health care technology": ("Health care technology is developing rapidly.", "医疗保健技术正在快速发展。"),
        "space pilot": ("He dreams of becoming a space pilot one day.", "他梦想有一天成为一名太空飞行员。"),
        "AI expert": ("An AI expert gave us a talk on robotics.", "一位人工智能专家给我们作了关于机器人技术的报告。"),
        "smart refrigerator": ("A smart refrigerator can order fresh food online.", "智能冰箱可以在网上下单买新鲜食物。"),
        "in many ways": ("Technology has changed our lives in many ways.", "科技在许多方面改变了我们的生活。"),
        "prepare for sth": ("We should prepare for future challenges.", "我们应该为未来的挑战做准备。"),
        "emotional intelligence": ("Emotional intelligence helps us get along with others.", "情商帮助我们与他人友好相处。"),
        "save a lot of time": ("The high-speed train saves us a lot of time.", "高铁为我们节约了很多时间。"),
        "change the world": ("Great inventions can change the world.", "伟大的发明可以改变世界。"),
        "take steps": ("We must take steps to protect our planet.", "我们必须采取措施保护我们的地球。"),
        "meet sb's needs": ("Good services should meet customers' needs.", "优质的服务应当满足顾客的需求。"),
        "public transport": ("Taking public transport is good for the environment.", "乘坐公共交通对环境有益。"),
        "stay close to nature": ("Hiking lets us stay close to nature.", "徒步让我们亲近自然。"),
        "look into sth": ("Scientists are looking into new clean energy.", "科学家们正在研究新的清洁能源。"),
        "space station": ("Astronauts live and do experiments on a space station.", "宇航员在空间站生活并做实验。"),
        "in new ways": ("AI helps students learn in new ways.", "人工智能帮助学生以新的方式学习。"),
        "in imaginary worlds or societies": ("Sci-fi stories are often set in imaginary worlds or societies.", "科幻故事常设定在虚构的世界或社会中。"),
        "forms of communication": ("Letters and emails are different forms of communication.", "书信和电子邮件是不同的交流形式。"),
        "talk face to face": ("It is better to talk face to face when solving a problem.", "解决问题时面对面交流更好。"),
        "send text messages": ("Young people often send text messages to friends.", "年轻人经常给朋友发短信。"),
        "use sign language": ("We can use sign language to communicate with deaf people.", "我们可以用手语和听障人士交流。"),
        "drop sb a line": ("Drop me a line when you arrive safely.", "你安全到达后给我写封信。"),
        "helpful speech": ("The professor gave a helpful speech on teamwork.", "教授发表了一场关于团队合作的有益演讲。"),
        "get nervous": ("Take a deep breath when you get nervous.", "紧张时深吸一口气。"),
        "show interest in...": ("The listeners showed great interest in his talk.", "听众们对他的演讲表现出浓厚兴趣。"),
        "personal information": ("Never give personal information to strangers online.", "千万不要在网上把私人信息告诉陌生人。"),
        "argue with...": ("Try to stay calm and don't argue with your parents.", "尽量保持冷静，不要和父母争吵。"),
        "move on to another topic": ("If a talk gets awkward, move on to another topic.", "如果谈话变得尴尬，就换另一个话题。"),
        "pay attention to": ("Please pay attention to your spelling and punctuation.", "请注意你的拼写和标点。"),
        "by yourself": ("You don't have to solve the problem by yourself.", "你不必独自一人解决这个问题。"),
        "social media": ("Don't spend too much time on social media.", "不要在社交媒体上花太多时间。"),
        "keep...away from...": ("Keep your private photos away from public websites.", "让你的私人照片远离公开网站。"),
        "benefit from...": ("Students will benefit from this communication course.", "学生们将从这门沟通课程中获益。"),
        "cover all costs": ("The school will cover all costs of the trip.", "学校将承担这次旅行的所有费用。"),
        "go for a picnic": ("Let's go for a picnic in the park tomorrow.", "明天我们去公园野餐吧。"),
        "stay safe": ("Follow safety rules to stay safe online.", "遵守安全规则以保持网络安全。"),
        "whether you like it or not": ("Whether you like it or not, technology is part of life.", "不管你喜不喜欢，科技都是生活的一部分。"),
        "become a big part of": ("Smart phones have become a big part of daily life.", "智能手机已成为日常生活的重要组成部分。"),
        "stay on trend": ("Many teenagers use new apps to stay on trend.", "许多青少年使用新应用以紧跟潮流。"),
        "walk towards the window": ("I got up and walked towards the window to see the rainbow.", "我起身走向窗口去看彩虹。"),
        "the Atlantic Ocean": ("The pigeon flew all the way across the Atlantic Ocean.", "信鸽一路飞越大西洋。"),
        "sit by the fire": ("The ants sat by the warm fire during the cold winter.", "寒冷的冬天里蚂蚁们坐在温暖的火堆旁。"),
        "take one's breath away": ("The view from the mountain took our breath away.", "从山上看到的景色令我们叹为观止。"),
        "nothing special": ("There is nothing special in the news today.", "今天的新闻里没什么特别的事。"),
        "be ready to do sth": ("The players are ready to start the game.", "队员们已经准备好开始比赛了。"),
        "cut up": ("Cut up the vegetables before cooking them.", "做菜前把蔬菜切碎。"),
    }

    if en_clean in CUSTOM_EXAMPLES:
        return CUSTOM_EXAMPLES[en_clean]
    if en_clean.lower() in {k.lower(): v for k, v in CUSTOM_EXAMPLES.items()}:
        for k, v in CUSTOM_EXAMPLES.items():
            if k.lower() == en_clean.lower():
                return v
    return (f"We often use the expression '{en_clean}' in daily English.", f"我们在日常英语中常使用“{zh}”这一表达。")


def resolve_phrase_host(
    unit_id: int,
    phrase_en: str,
    index_by_unit: dict[int, dict[str, dict]],
    global_index: dict[str, dict],
) -> dict[str, Any]:
    """Deterministically resolve the target entry for a review phrase."""
    if (unit_id, phrase_en) in EXPLICIT_PHRASE_HOST:
        key = EXPLICIT_PHRASE_HOST[(unit_id, phrase_en)]
        found = find_entry_by_key(key, unit_id, index_by_unit, global_index)
        if found is None:
            raise KeyError(f"Explicit phrase host {key!r} not found for U{unit_id} {phrase_en!r}")
        return found

    norm_p = normalize_phrase_label(phrase_en).lower()
    # Try exact match with an entry term
    if norm_p in index_by_unit[unit_id]:
        return index_by_unit[unit_id][norm_p]
    if norm_p in global_index:
        return global_index[norm_p]

    # Try core non-stop token in same unit
    toks = re.findall(r"[a-z]+(?:'[a-z]+)?", norm_p)
    for t in toks:
        if t not in STOP_TOKENS and t in index_by_unit[unit_id]:
            return index_by_unit[unit_id][t]
    for t in toks:
        if t not in STOP_TOKENS and t in global_index:
            return global_index[t]

    raise KeyError(f"Unmapped phrase in U{unit_id}: {phrase_en!r}")


def resolve_sentence_host(
    unit_id: int,
    sent_en: str,
    index_by_unit: dict[int, dict[str, dict]],
    global_index: dict[str, dict],
) -> dict[str, Any]:
    for u, substr, host_key in SENTENCE_HOST_BY_SUBSTR:
        if u == unit_id and substr in sent_en:
            found = find_entry_by_key(host_key, unit_id, index_by_unit, global_index)
            if found is None:
                raise KeyError(f"Sentence host {host_key!r} not found for U{unit_id} {sent_en!r}")
            return found
    raise KeyError(f"Unmapped sentence in U{unit_id}: {sent_en!r}")


def resolve_wp_host(
    unit_id: int,
    wp_raw: str,
    index_by_unit: dict[int, dict[str, dict]],
    global_index: dict[str, dict],
) -> dict[str, Any]:
    for u, substr, host_key in WP_HOST_BY_SUBSTR:
        if u == unit_id and substr in wp_raw:
            found = find_entry_by_key(host_key, unit_id, index_by_unit, global_index)
            if found is None:
                raise KeyError(f"WordPower host {host_key!r} not found for U{unit_id} {wp_raw!r}")
            return found
    raise KeyError(f"Unmapped word_power in U{unit_id}: {wp_raw!r}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Verify mappings without writing word-study-a4.md")
    args = parser.parse_args()

    packets = json.loads(PACKETS_PATH.read_text(encoding="utf-8"))
    header, units = parse_existing_markdown(MARKDOWN_PATH)

    # Combine new entries from both data modules
    new_entries_by_unit: dict[int, list[dict]] = {}
    for uid in range(1, 5):
        new_entries_by_unit[uid] = UNIT_1_TO_4_ENTRIES.get(uid, [])
    for uid in range(5, 9):
        new_entries_by_unit[uid] = UNIT_5_TO_8_ENTRIES.get(uid, [])

    # Build lookup indexes
    index_by_unit: dict[int, dict[str, dict]] = {u: {} for u in range(1, 9)}
    global_index: dict[str, dict] = {}
    for uid, elist in units.items():
        for e in elist:
            norm = normalize_term(e["term"])
            index_by_unit[uid][norm] = e
            global_index.setdefault(norm, e)

    # Append missing/standalone entries to each unit
    added_count = 0
    for uid, specs in new_entries_by_unit.items():
        for spec in specs:
            norm = normalize_term(spec["term"])
            if norm not in global_index:
                rendered_lines = render_new_entry(spec)
                entry_obj = {
                    "term": spec["term"],
                    "ipa": spec["ipa"].strip("/"),
                    "stars": "⭐" * spec["stars"],
                    "lines": rendered_lines,
                    "must_master": True,
                    "review_sources": [spec["section"]],
                }
                units[uid].append(entry_obj)
                index_by_unit[uid][norm] = entry_obj
                global_index[norm] = entry_obj
                added_count += 1

    # Track cross-unit references per unit
    cross_unit_refs: dict[int, list[dict[str, str]]] = {u: [] for u in range(1, 9)}

    # 1. Process I. Words -> mark must_master & cross-unit index
    for u in packets["units"]:
        uid = u["unit_id"]
        for s in u["sections"]:
            sec = s["section"]
            for w in s["words"]:
                norm = normalize_term(w["term"])
                if norm in index_by_unit[uid]:
                    target = index_by_unit[uid][norm]
                    add_review_source_tag(target, sec)
                elif norm in global_index:
                    home = global_index[norm]
                    home_uid = next(k for k, v in index_by_unit.items() if norm in v)
                    add_review_source_tag(home, f"复现于 Unit {uid} {sec}")
                    if not any(r["term"].lower() == norm and r["section"] == sec for r in cross_unit_refs[uid]):
                        cross_unit_refs[uid].append({
                            "term": home["term"],
                            "home_unit": str(home_uid),
                            "zh_pos": w["zh_pos"],
                            "section": sec,
                        })
                else:
                    raise KeyError(f"Missing word {w['term']!r} in Unit {uid} was not added!")

    # 2. Process II. Phrases, III. Sentences, IV. Word Power
    mapped_phrases = 0
    mapped_sentences = 0
    mapped_wp = 0
    for u in packets["units"]:
        uid = u["unit_id"]
        unit_sents = [sent for s in u["sections"] for sent in s["sentences"]]
        for s in u["sections"]:
            sec = s["section"]
            for p in s["phrases"]:
                host = resolve_phrase_host(uid, p["en"], index_by_unit, global_index)
                ex_en, ex_zh = synthesize_phrase_example(p["en"], p["zh"], unit_sents)
                host.setdefault("add_phrases", []).append({
                    "en": normalize_phrase_label(p["en"]),
                    "zh": p["zh"],
                    "ex_en": ex_en,
                    "ex_zh": ex_zh,
                    "section": sec,
                })
                mapped_phrases += 1

            for sent in s["sentences"]:
                host = resolve_sentence_host(uid, sent["en"], index_by_unit, global_index)
                host.setdefault("add_sentences", []).append({
                    "en": re.sub(r"\s+", " ", sent["en"]).strip(),
                    "zh": re.sub(r"\s+", " ", sent["zh"]).strip(),
                    "section": sec,
                })
                mapped_sentences += 1

            for wp in s["word_power"]:
                host = resolve_wp_host(uid, wp, index_by_unit, global_index)
                host.setdefault("add_word_power", []).append({
                    "raw": wp.strip(),
                    "section": sec,
                })
                mapped_wp += 1

    print(
        f"Mapping verified: +{added_count} new entries, "
        f"{mapped_phrases} phrases, {mapped_sentences} sentences, {mapped_wp} word_power items, "
        f"{sum(len(v) for v in cross_unit_refs.values())} cross-unit index links."
    )

    if args.dry_run:
        return 0

    # Apply updates to every entry and write word-study-a4.md
    out_lines: list[str] = list(header)
    # Ensure header notes mention 过关卷 fusion
    if out_lines and "【必掌握】" not in "\n".join(out_lines):
        for idx, l in enumerate(out_lines):
            if l.startswith("星级由"):
                out_lines.insert(idx + 1, "标有 `【必掌握】` / `[必掌握]` 的词条、短语、变形与必背句型源自八年级上册各单元过关卷重点复习内容。")
                break

    for uid in sorted(units.keys()):
        out_lines.append(f"## Unit {uid}")
        out_lines.append("")
        if cross_unit_refs[uid]:
            out_lines.append("### 跨单元复现必掌握词汇索引")
            out_lines.append("")
            for ref in cross_unit_refs[uid]:
                out_lines.append(
                    f"- `{ref['term']}`（见 Unit {ref['home_unit']}）\t{ref['zh_pos']}  [{ref['section']}]  [必掌握]"
                )
            out_lines.append("")

        for entry in units[uid]:
            apply_entry_updates(entry)
            out_lines.extend(entry["lines"])
            if entry["lines"] and entry["lines"][-1] != "":
                out_lines.append("")

    MARKDOWN_PATH.write_text("\n".join(out_lines).rstrip() + "\n", encoding="utf-8")
    total_entries = sum(len(v) for v in units.values())
    must_entries = sum(1 for v in units.values() for e in v if e.get("must_master"))
    print(f"Updated {MARKDOWN_PATH}: {total_entries} total entries ({must_entries} marked 【必掌握】).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
