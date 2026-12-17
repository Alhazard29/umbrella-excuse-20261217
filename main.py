import os

LINE = (
    "At 9:03 you tilted me over a $14 pepperoni pizza while your own "
    "head got soaked, so I assumed you'd chosen your heir and left "
    "the family."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
