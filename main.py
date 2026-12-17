"""Self-incriminating bug-report subject line for a make.fun bounty."""
import os

ENTRY = (
    "Bug: the delete button deletes things, confirmed after I clicked "
    "it forty times just to check whether it was serious"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 200
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
