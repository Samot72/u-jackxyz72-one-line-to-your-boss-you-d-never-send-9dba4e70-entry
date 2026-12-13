# SPDX-License-Identifier: MIT
"""One Line to Your Boss You'd Never Send.

One line, at most 200 characters, to /output/entry.txt.
"""

import os

LINE = (
    "Per my last email, the 'quick question' at 6 p.m. on Friday is "
    "why final_v7_REAL exists \u2014 and why my resignation letter "
    "has its own version history."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
