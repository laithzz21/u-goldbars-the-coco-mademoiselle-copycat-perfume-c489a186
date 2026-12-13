#!/usr/bin/env python3
"""Write the DIY perfume recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY = """Bright Rose-Citrus Perfume (original inspired-by blend, ~30 ml)

Need: dark 30 ml spray bottle, 24 ml perfumer's alcohol (or 95% ethanol), 3 ml distilled water, 1 ml glycerin.
Top: 18 drops FCF bergamot, 12 sweet orange.
Heart: 14 rose, 10 jasmine, 6 lychee fragrance oil.
Base: 6 patchouli, 4 vetiver, 8 vanilla, 6 white musk fragrance oil.

1. Add base, heart, then top oils to the bottle.
2. Add alcohol, cap, and shake for 30 seconds.
3. Rest 2 weeks in a cool, dark cupboard, shaking daily the first week.
4. Add water and glycerin, shake, rest 2 days. Too strong? Add 2 ml alcohol. Too faint? Add 4 drops rose and 3 orange.

Safety: flammable - keep from flames and eyes, never ingest. Patch-test on inner elbow for 24 hours; stop if irritated. FCF bergamot avoids sun sensitivity.
"""


def main() -> None:
    if not 600 <= len(ENTRY) <= 900:
        raise ValueError(f"entry length {len(ENTRY)} outside 600-900 characters")
    if not ENTRY.endswith("\n") or ENTRY.endswith("\n\n"):
        raise ValueError("entry must end with exactly one trailing newline")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured).expanduser() if configured else Path.cwd()
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    expected = ENTRY.encode("utf-8")
    target.write_bytes(expected)
    actual = target.read_bytes()
    if actual != expected:
        raise RuntimeError(
            f"verification failed: wrote {len(expected)} bytes, "
            f"read back {len(actual)} bytes from {target}"
        )
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
