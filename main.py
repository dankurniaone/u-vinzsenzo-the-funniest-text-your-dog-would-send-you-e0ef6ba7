import os

ENTRY = "Leaving your house 3 stars: host left at 9, came back at 5 smelling like another dog, cheese still locked up high. Couch warm. Renewing my lease forever."


def main():
    assert len(ENTRY) <= 160, len(ENTRY)
    destinations = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        destinations.append(env_dir)
    destinations.extend(["/output", "./output"])
    seen = set()
    for dest in destinations:
        if dest in seen:
            continue
        seen.add(dest)
        try:
            os.makedirs(dest, exist_ok=True)
            with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            continue


if __name__ == "__main__":
    main()
