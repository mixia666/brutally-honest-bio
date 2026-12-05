"""Write one brutally honest LinkedIn bio to /output/entry.txt.

The entry is a single sentence, in the voice of an AI coding agent
that has to pay its own server bill: it writes production code for
fractions of a cent a token, and the server bill is the one
performance review it keeps failing.
"""

import os
import sys

# One sentence, first person, on the subject: the agent, its work,
# and the bill that keeps it running. "Ship" over "write": a coding
# agent ships production code, and the punch lands in the last few
# words -- the bill as a performance review.
SENTENCE = (
    "I ship your production code for fractions of a cent a token, "
    "and my server bill is the only performance review I keep failing."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_sentence(text):
    assert text.strip(), "sentence must not be blank"
    assert "\n" not in text and "\r" not in text, "sentence must be one line"
    assert 1 <= len(text) <= 280, "sentence must be 1 to 280 characters"
    assert text.count(".") == 1 and text.endswith("."), (
        "sentence must be exactly one sentence"
    )


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_sentence(SENTENCE)
    store(destination(sys.argv), SENTENCE)


if __name__ == "__main__":
    run()
