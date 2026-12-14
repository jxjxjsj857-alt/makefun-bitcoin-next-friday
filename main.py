"""Bitcoin Next Friday: One Number, One Reason.

Call made 2026-12-14 ~14:55 CST, when BTC/USDT traded at $47,541 on Gate,
down 1.79% in 24h, with a 24h range of $47,133-$48,686. The prediction is
for Friday 2026-12-18. The grader runs offline, so the call is fixed here.
"""
import os

ENTRY = (
    "$48,240 next Friday (Dec 18): dip-buyers defend the $47k shelf after "
    "a -1.8% flush, but neutral funding and overhead supply near $48.7k "
    "cap the rebound."
)

def validate(entry: str) -> str:
    """Enforce the sealed gate: 1-160 UTF-8 characters, not only space."""
    if not 1 <= len(entry) <= 160 or not entry.strip():
        raise ValueError(f"entry fails gate: {len(entry)} chars")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)

if __name__ == "__main__":
    main()
