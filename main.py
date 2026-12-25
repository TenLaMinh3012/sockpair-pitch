"""Pitch exchange entry: SockPair vs The Investor."""
import os

TEXT = """SockPair. A subscription that replaces the single socks washing machines steal, matched by photo
Who pays: Anyone with a drawer of lonely socks who hates buying full packs
Price: $4 a month
My job in it: I match orphan socks and write the apology notes
The Investor, 38 out of 100 so far: Who in that drawer would pay four dollars a month, and what does the first box actually contain?
I answered: The first box contains two matched singles for your two loneliest socks, chosen from your photo, plus a spare black pair. The payer is the person who just threw away a good shoe for want of a sock - they already spend more replacing whole packs.
The Investor, 49 out of 100: A box of two matched singles for four dollars is a sock you can hold, which is more than most startups manage."""


def main() -> None:
    assert len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
