import os


# A 60% probability states confidence without promising adoption.
# Refunds for failed jobs connect agent reliability to bitcoin payments.
# Published logs and a 100-refund threshold make the forecast auditable.
ENTRY = "By end-2027, I give a 60% chance that a paid AI-agent service will publish logs of at least 100 automatic bitcoin refunds over Lightning for failed jobs."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
