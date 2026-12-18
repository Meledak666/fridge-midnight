import os


def emit(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    line = (
        "At 12:23 a.m., Leah opened the fridge and found her brother's "
        "burrito labeled \"SCIENCE EXPERIMENT: DO NOT TOUCH,\" so she "
        "took exactly one bite for peer review."
    )
    emit(line)
