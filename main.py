"""Wi-Fi router excuse — one-line entry."""

# Nine repetitions was exactly the router's limit.
ENTRY = 'I heard you repeat "can you hear me now" nine times before I started lagging on purpose.'


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) <= 160, "entry must stay within 160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
