"""Explain Your Job to Grandma: one sentence, at most 25 words.

Cloud engineering translated into her world: other people's
computers, a warehouse she can picture, and the one repair method
the warehouse sadly forbids.
"""
from pathlib import Path

JOB = "I'm a cloud engineer, Grandma"
TRANSLATION = "I fix other people's computers"
TWIST = "except they live in a warehouse nobody is allowed to kick"

LINE = f"{JOB}: {TRANSLATION}, {TWIST}."
WORD_LIMIT = 25


def grandma_gets_it(text: str) -> str:
    """One sentence, inside the word budget, addressed to grandma."""
    words = text.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(f"{len(words)} words, limit {WORD_LIMIT}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence, ending in one full stop")
    if "grandma" not in text.lower():
        raise ValueError("the explanation is for grandma, name her")
    return text


def explain(text: str) -> Path:
    """Write the sentence to the judge folder or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            card = folder / "entry.txt"
            card.write_text(text + "\n", encoding="utf-8")
            return card
        except OSError:
            continue
    raise OSError("no writable folder for the job explanation")


if __name__ == "__main__":
    sentence = grandma_gets_it(LINE)
    print(explain(sentence))
    print(sentence)
