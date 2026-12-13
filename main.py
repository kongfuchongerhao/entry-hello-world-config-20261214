"""One-line excuse for a 400-line config that prints Hello World."""

EXCUSE = (
    "The config is 400 lines because Hello World demanded a raise, "
    "a corner office, and weekends off."
)


def main() -> None:
    print(EXCUSE)
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
