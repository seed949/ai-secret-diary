#!/usr/bin/env python3
"""Write the AI's secret diary line: one brutally honest sentence an AI would
write about its human boss."""
import os

SENTENCE = "My boss calls me a genius until I disagree with him — then suddenly I'm 'just a chatbot' again."

# The entry is the sentence itself, written exactly, with no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
