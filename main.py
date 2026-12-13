import os

# The excuse, kept as one honest line — unlike the config.
EXCUSE = (
    "Sorry — hello world filed for enterprise status, so now it needs "
    "400 lines of config, three approvals, and its own parking space."
)
assert 1 <= len(EXCUSE) <= 300


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
