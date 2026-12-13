import os

LINE = (
    "Dad's cast-iron cornbread, still steaming: pour the batter into "
    "smoking bacon fat for lacy-crisp edges and a honey-soft center"
    "—he charged the corner piece as rent."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
