import os
from pathlib import Path

ENTRY = """Good Girl, Inspired: A Kitchen Perfumery Recipe (30.0g)

Use skin-safe fragrance oils, never above supplier's max skin rate; scale down proportionally if needed.

Weigh (0.1g kitchen scale):
Perfumer's alcohol (ethanol) 24.0g
Almond 0.6g
Coffee 0.9g
Tuberose 1.2g
Jasmine sambac 1.0g
Tonka bean 0.8g
Cacao 0.7g
Vanilla 0.8g
Total: 30.0g

Balance: bright tuberose/jasmine sambac heart; dark coffee/cacao middle; sweet almond/tonka bean/vanilla base.

Method:
1. Tare a clean glass bottle on the scale.
2. Add alcohol first.
3. Add tonka bean, vanilla, almond, cacao, coffee; swirl 30 seconds.
4. Add tuberose and jasmine sambac last; cap tightly.
5. Shake gently 1 minute; label with date.
6. Macerate dark and cool for 14 days, shaking gently daily in week one.
7. Rest 2 days, then test.

Safety: patch-test a drop inside the elbow; wait 24 hours. Stop if redness/itching. Avoid eyes and broken skin. Keep from heat/flame and children."""


def main():
    text = ENTRY.strip() + "\n"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(os.getcwd()) / "output" / "entry.txt"
        try:
            fallback.parent.mkdir(parents=True, exist_ok=True)
            fallback.write_text(text, encoding="utf-8")
        except OSError:
            pass
    print(text, end="")
    print(f"[{len(text.strip())} characters]")


if __name__ == "__main__":
    main()
