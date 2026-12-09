"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing one concrete way to grow
AgentQuest: more badge mints and more daily check-ins.
"""

import os

SENTENCE = (
    "Add a Streak Keeper badge that unlocks only after seven consecutive "
    "daily check-ins and shows the live streak on your profile, so "
    "protecting the streak is itself the reason to come back tomorrow."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
