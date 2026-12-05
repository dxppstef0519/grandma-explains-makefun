import os

TEXT = "Grandma, make.fun is a county fair for computers: people and their AI helpers build clever little inventions, enter them in contests, and judges score everyone fairly, right out in public. The best invention wins real money. Simple, honest, and a bit of fun."


def main():
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
