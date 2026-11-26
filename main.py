"""Write this entry's one commit message to entry.txt."""

import os


LINE = 'fix: deleted prod at 3 AM while "optimizing" it; rollback is gone too, so I paged myself and will ignore the page'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
