# One line: one packet, one genius upgrade.
# The judge reads /output/entry.txt, so write the line there too.
the_upgrade = (
    "Stir in a spoonful of chili crisp and a squeeze of lime at the very end, "
    "and the broth turns silky, fiery and bright — "
    "like a tiny late-night ramen bar in a bowl."
)

if __name__ == "__main__":
    import os
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(the_upgrade)
    print(the_upgrade)
