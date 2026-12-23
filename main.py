"""Emit the regulatory-cage call for the judge."""

import os

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "Congress voted 331-0 to cage AI chips; "
    "Bitcoin crosses every border."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Chips caged, coin crosses.
    assert 1 <= len(CALL) <= 180
    directory = os.path.dirname(OUTPUT)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
