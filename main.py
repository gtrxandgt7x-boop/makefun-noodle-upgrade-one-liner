# Noodle upgrade, one genius line.
# Judge reads /output/entry.txt.
upgrade = (
    "Stir in a spoonful of chili crisp and a squeeze of lime at the very end, "
    "and the broth turns silky, fiery and bright — "
    "like a tiny late-night ramen bar in a bowl."
)

if __name__ == "__main__":
    import os

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(upgrade)
    print(upgrade)
