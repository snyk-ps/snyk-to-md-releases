"""Stand-in for snyk-to-md, used only to test the setup action.

The default branch does not contain the real zipapp, which is tested in the
source repository. This stub needs Python 3.12 and returns two of the real
exit codes.
"""

import json
import sys


def main() -> int:
    """Print a heading for valid JSON, or return 4 for malformed JSON."""
    if sys.version_info[:2] != (3, 12):
        print(f"Unexpected Python version: {sys.version}", file=sys.stderr)
        return 1
    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            json.load(file)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 4
    print("## Executive Summary")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
