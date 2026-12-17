import os

LINE = "BUG [P1]: Undo won't undo the 2 a.m. email where I called my boss 'dad' and signed off 'your son'"

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
