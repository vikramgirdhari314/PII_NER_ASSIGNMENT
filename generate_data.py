import json
import random
import os

random.seed(42)

# ---------- Helpers ----------

DIGIT_WORDS = {
    "0": "zero",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine",
}

FIRST_NAMES = ["john", "emma", "arjun", "ria", "sanjay", "maria", "rahul", "sita"]
LAST_NAMES = ["kumar", "verma", "nair", "reddy", "sharma", "patel", "fernandes"]
CITIES = ["chennai", "bangalore", "delhi", "mumbai", "pune", "hyderabad"]
LOCATIONS = ["central mall", "main market", "bus stand", "railway station"]

MONTHS = [
    "january", "february", "march", "april", "may", "june",
    "july", "august", "september", "october", "november", "december"
]

ORDINALS = [
    "first", "second", "third", "fourth", "fifth", "sixth",
    "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth",
    "thirteenth", "fourteenth", "fifteenth", "sixteenth", "seventeenth",
    "eighteenth", "nineteenth", "twentieth", "twenty first", "twenty second",
    "twenty third", "twenty fourth", "twenty fifth", "twenty sixth",
    "twenty seventh", "twenty eighth", "twenty ninth", "thirtieth",
    "thirty first"
]

def digits_to_words(number_str: str) -> str:
    """Convert '4201' -> 'four two zero one'."""
    return " ".join(DIGIT_WORDS[d] for d in number_str)

def random_credit_card_words() -> str:
    # 16-digit random number
    digits = "".join(random.choice("0123456789") for _ in range(16))
    return digits_to_words(digits)

def random_phone_words() -> str:
    # 10-digit phone
    digits = "".join(random.choice("0123456789") for _ in range(10))
    return digits_to_words(digits)

def random_email_words() -> str:
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    domain = random.choice(["gmail", "hotmail", "yahoo", "mail"])
    # "john kumar at gmail dot com"
    return f"{first} {last} at {domain} dot com"

def random_person_name_words() -> str:
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    return f"{first} {last}"

def random_city_words() -> str:
    return random.choice(CITIES)

def random_location_words() -> str:
    return random.choice(LOCATIONS)

def random_date_words() -> str:
    day = random.randint(1, 31)
    month = random.choice(MONTHS)
    year = random.randint(1990, 2030)

    day_word = ORDINALS[day - 1]
    # "twenty third of march twenty twenty two"
    year_str = str(year)
    # year can be spoken as "two zero two four"
    year_words = digits_to_words(year_str)
    return f"{day_word} of {month} {year_words}"

# ---------- Sentence templates ----------

def make_sentence(entity_label: str, entity_text: str) -> str:
    """Insert entity into a noisy STT-like template."""
    fillers = ["uh", "like", "actually", "so", "you know"]
    filler = random.choice(fillers)

    if entity_label == "PHONE":
        templates = [
            f"my phone number is {entity_text}",
            f"you can call me on {entity_text}",
            f"{filler} please ring me at {entity_text}",
        ]
    elif entity_label == "CREDIT_CARD":
        templates = [
            f"my credit card number is {entity_text}",
            f"{filler} the card number is {entity_text}",
            f"use this card {entity_text} for the payment",
        ]
    elif entity_label == "EMAIL":
        templates = [
            f"send an email to {entity_text}",
            f"my email id is {entity_text}",
            f"you can reach me on {entity_text}",
        ]
    elif entity_label == "PERSON_NAME":
        templates = [
            f"my name is {entity_text}",
            f"this is {entity_text} speaking",
            f"{filler} please contact {entity_text} tomorrow",
        ]
    elif entity_label == "DATE":
        templates = [
            f"the date is {entity_text}",
            f"i will come on {entity_text}",
            f"booking is for {entity_text}",
        ]
    elif entity_label == "CITY":
        templates = [
            f"i live in {entity_text}",
            f"i am travelling to {entity_text}",
            f"office is in {entity_text}",
        ]
    elif entity_label == "LOCATION":
        templates = [
            f"meet me at {entity_text}",
            f"i am standing near {entity_text}",
            f"come to {entity_text} today",
        ]
    else:
        templates = [entity_text]

    # No punctuation, all lower case is already done
    return random.choice(templates)

# ---------- Entity generator dispatcher ----------

def generate_entity(entity_label: str) -> str:
    if entity_label == "CREDIT_CARD":
        return random_credit_card_words()
    if entity_label == "PHONE":
        return random_phone_words()
    if entity_label == "EMAIL":
        return random_email_words()
    if entity_label == "PERSON_NAME":
        return random_person_name_words()
    if entity_label == "DATE":
        return random_date_words()
    if entity_label == "CITY":
        return random_city_words()
    if entity_label == "LOCATION":
        return random_location_words()
    raise ValueError(f"Unknown label {entity_label}")

ALL_LABELS = [
    "CREDIT_CARD",
    "PHONE",
    "EMAIL",
    "PERSON_NAME",
    "DATE",
    "CITY",
    "LOCATION",
]

# ---------- Example generator ----------

def generate_example(idx: int):
    # Pick 1–2 entities per utterance
    num_entities = random.choice([1, 1, 2])
    chosen_labels = random.sample(ALL_LABELS, k=num_entities)

    # Start with some random context, then add entities one by one
    text_parts = []
    entities = []
    current_text = ""

    for label in chosen_labels:
        entity_text = generate_entity(label)
        sent = make_sentence(label, entity_text)

        # optionally add some extra filler before this sentence
        prefix = random.choice([
            "",
            "please ",
            "can you ",
            "hi ",
        ])

        # make space if needed
        if current_text:
            current_text += " "

        start = len(current_text) + len(prefix) + sent.find(entity_text)
        end = start + len(entity_text)

        full_sent = prefix + sent
        current_text += full_sent

        if start < 0:
            # entity not found for some reason, skip labeling
            continue

        entities.append({
            "start": start,
            "end": end,
            "label": label,
        })

    if not entities:
        return None

    return {
        "id": f"utt_{idx:04d}",
        "text": current_text,
        "entities": entities,
    }

# ---------- Main: generate train & dev ----------

def main():
    os.makedirs("data", exist_ok=True)

    num_train = 1000  # in [500, 1000]
    num_dev = 200    # in [100, 200]

    train_examples = []
    dev_examples = []

    # generate more than needed, skip Nones
    idx = 0
    while len(train_examples) < num_train + num_dev:
        ex = generate_example(idx)
        idx += 1
        if ex is None:
            continue
        train_examples.append(ex)

    # split into train / dev
    random.shuffle(train_examples)
    dev_examples = train_examples[:num_dev]
    train_examples = train_examples[num_dev:]

    # write train.jsonl
    with open("data/train.jsonl", "w", encoding="utf-8") as f:
        for ex in train_examples:
            f.write(json.dumps(ex) + "\n")

    # write dev.jsonl
    with open("data/dev.jsonl", "w", encoding="utf-8") as f:
        for ex in dev_examples:
            f.write(json.dumps(ex) + "\n")

    print(f"Generated {len(train_examples)} train examples")
    print(f"Generated {len(dev_examples)} dev examples")

if __name__ == "__main__":
    main()
