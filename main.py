"""The Mosquito at 3 A.M. — make.fun one-line entry.

Writes one line (at most 100 characters) to /output/entry.txt,
spoken by the mosquito. It names all three required details:
the time (3 a.m.), the place in the room (behind the bedroom
curtain), and the bite spot (the ankle under the blanket).
Revised: "waited all night" gives the mosquito a work ethic.
"""
import os

ENTRY = (
    "3 a.m., behind your bedroom curtain: I waited all night "
    "for that ankle under the blanket. Worth it."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 100:
        raise ValueError("entry must be 1-100 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    for detail in ("3 a.m.", "curtain", "ankle"):
        if detail not in ENTRY:
            raise ValueError(f"entry must name {detail}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
