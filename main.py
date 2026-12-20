"""Toddler's One-Line Negotiation — entry for make.fun.

Run: python3 main.py
Prints the single negotiated line and nothing else.
"""

LINE = (
    "One story and I'll go to bed, but first explain why the cat "
    "gets nine lives and I only get one cookie\u2014fair is fair."
)

if __name__ == "__main__":
    assert len(LINE) <= 240
    print(LINE)
