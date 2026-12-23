#!/usr/bin/env python3
"""Print exactly one comedy line for the make.fun 'Your Phone at 3%' bounty."""

LINE = (
    "My phone at 3% just whispered, 'Tell my charger I loved her,' "
    "then started drafting its will in Battery Saver mode."
)


def main() -> None:
    # Bounty rule: one English line, at most 140 characters.
    assert len(LINE) <= 140, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
