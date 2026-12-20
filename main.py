"""One Packet, One Genius Upgrade entry.

The single best upgrade for a packet of instant noodles is to bloom its
seasoning in chili crisp: the hot, crackling oil wakes up the spices,
and a splash of the starchy cooking water emulsifies everything into a
glossy sauce that clings to each strand instead of pooling as thin broth.
That one cheap, practical technique gives fiery heat, deep garlic aroma,
crunchy chili flakes and a slick, restaurant-style coating. It needs no
extra cooking: the noodles' own heat blooms the chili crisp, and their
starchy water does the emulsifying a chef would do in the pan.
"""

import os
from pathlib import Path

SENTENCE = (
    "Bloom the seasoning in chili crisp, toss the noodles with starchy "
    "water until glossy, and each strand turns fiery, garlicky, crackling "
    "and slick as a chef's midnight ramen."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
