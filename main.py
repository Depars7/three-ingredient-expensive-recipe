import os

# Smash, crisp, snow: three ordinary things, one patient pan,
# and the edges do all the showing off.
# The middle stays soft while the crust shatters.
TEXT = (
    "Baby potatoes, butter, Parmesan: smash flat, fry in foaming butter "
    "undisturbed until lacy-crisp, snow with Parmesan "
    "— shattering edges, fondue-soft middles."
)


def main():
    assert 1 <= len(TEXT) <= 160, "recipe line must fit the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
