import os

# One line: the houseplant's own performance review of its caretaker.
LINE = "Performance review: waters me like an apology, calls this 'bright indirect light,' vanished a week without notice. Escalated to HR. I am HR."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
