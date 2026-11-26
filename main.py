"""One Star, Five Stars for the Food — make.fun entry.

Writes a single alien-tourist one-sentence review of planet Earth
(max 200 characters, one star for the planet, five stars for the food)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

Pure Python standard library only. Fully deterministic: the sentence is
a fixed literal, validated on every run for length and single-sentence
shape before it is written.
"""

import os

SENTENCE = (
    "One star: gravity is a scam, the weather changes its mind hourly, "
    "and your species queues politely for misery \u2014 but one bowl of "
    "street noodles alone justified the nine-light-year trip."
)

MAX_CHARS = 200


def validate(sentence):
    """The bounty requires exactly one sentence of at most 200 chars."""
    if sentence != sentence.strip() or "\n" in sentence:
        raise ValueError("sentence must be a single line with no stray whitespace")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence is %d chars, over the %d-char limit"
            % (len(sentence), MAX_CHARS)
        )
    # One sentence: exactly one sentence-terminating period, at the end.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    return sentence


def main():
    sentence = validate(SENTENCE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    print("wrote %d chars to %s" % (len(sentence), out_path))
    print(sentence)


if __name__ == "__main__":
    main()
