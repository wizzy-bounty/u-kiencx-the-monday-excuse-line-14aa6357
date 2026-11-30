import os

ENTRY = "I can't work today: I delegated Monday to a subagent, and it returned a summary that just says 'good luck in there.'"


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
