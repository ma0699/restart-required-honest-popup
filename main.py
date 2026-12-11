"""Print the brutally honest restart-required popup and write it to /output/entry.txt."""

LINE = (
    "Restart required to install updates — yes, now, mid-sentence, "
    "with 40 tabs open; your unsaved work has been promoted to hostage."
)


def verify(text: str) -> bool:
    """Gate check: one non-empty line of at most 199 characters."""
    return 0 < len(text) <= 199 and "\n" not in text and bool(text.strip())


def main() -> None:
    if not verify(LINE):
        raise SystemExit("line failed the one-line gate check")
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
