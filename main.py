import os

ENTRY = (
    "$45,237 at 00:00 UTC, 8 Dec 2026. Sellers are spent \u2014 Dec 5's low "
    "printed on 3,828 BTC vs 10,962 at capitulation \u2014 yet Dec 5's bounce "
    "failed at $45,871 and the Fed decides Dec 9, so the retrace stops at "
    "23.6%: 40,811+0.236\u00d718,755=$45,237; wrong under $40,811."
)


def check(text):
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only white space"
    # Judge criterion 1: a definite price number for the named moment.
    assert "$45,237" in text, "definite price number missing"
    assert "00:00 UTC, 8 Dec 2026" in text, "target moment missing"
    # The retrace arithmetic must reproduce the called number.
    assert round(40811 + 0.236 * 18755) == 45237, "retrace arithmetic off"


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
