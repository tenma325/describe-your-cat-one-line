"""One line that has to carry the whole cat, habits included.

Written for the make.fun bounty called Describe Your Cat
in One Line, this program holds a single line about a
grey cat with aristocratic habits and a criminal record
against the household furniture. The bounty warns that a
line only its writer could write beats a generic one, so
every clause carries a specific behaviour: sleeping in
the clean laundry, opening breakfast negotiations at
4 a.m. by screaming, and holding the left side of the
sofa under what can only be described as legal seizure.
Looks, behaviour and one documented crime, in one line.
"""

from pathlib import Path

ENTRY = "My cat is a grey aristocrat who sleeps in the clean laundry, screams at 4 a.m. for breakfast negotiations, and has legally seized the left side of the sofa."


def specific_behaviours_present(text: str) -> list[str]:
    """Collect the cat's documented behaviours in reading order.

    Specificity is what this bounty scores, so this helper
    walks the line and gathers each concrete habit as it
    appears, returning them in order so the caller can be
    sure the laundry sleeping, the dawn screaming and the
    sofa seizure all survived into the final single line.
    """
    markers = ["clean laundry", "4 a.m.", "left side of the sofa"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def cat_is_identified_by_colour(text: str) -> bool:
    """Confirm the line says what the cat actually looks like.

    Behaviour alone would describe any cat in the world, so
    this helper requires the appearance detail near the
    start of the line, anchoring the habits to one grey
    animal rather than to the universal idea of a cat.
    """
    return "grey aristocrat" in text.lower()


def line_fits_the_bounty(text: str) -> bool:
    """Check the description is one line of 200 characters or fewer.

    The bounty forbids paragraphs, lists and threads, so
    the helper rejects line breaks outright, requires the
    single closing full stop, and measures the whole line
    against the stated ceiling before anything is written.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def main() -> None:
    behaviours = specific_behaviours_present(ENTRY)
    assert behaviours == ["clean laundry", "4 a.m.", "left side of the sofa"], behaviours
    assert cat_is_identified_by_colour(ENTRY), "the grey appearance detail must be present"
    assert line_fits_the_bounty(ENTRY), "one line, 200 characters or fewer"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
