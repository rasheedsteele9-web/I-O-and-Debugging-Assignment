import os

def main():
    a = "Hello" + str(1)          # same as f"Hello{1}"
    b = "How do you do?"

    # Always write next to THIS script, no matter your Run config
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, "output.txt")

    # Use "w" so each run overwrites with a single, known-good line
    line = f"{a}, {b}"
    with open(output_path, "w", encoding="utf-8") as db:
        db.write(line + "\n")

    # Show exactly where we wrote and what it says
    print("Wrote to:", output_path)
    with open(output_path, "r", encoding="utf-8") as db:
        print("Preview:", db.read().strip())

if __name__ == "__main__":
    main()

