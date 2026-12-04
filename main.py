ENTRY_LINE = "I asked my group chat to proofread one sentence, and by noon they had diagnosed my tone, corrected my childhood, and elected a new moderator."

def write_entry():
    import os
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    stripped = ENTRY_LINE.strip()
    assert len(stripped) <= 200, f"Entry line too long: {len(stripped)} chars"
    with open(entry_path, "w") as f:
        f.write(stripped)
    print(stripped)
    print(len(stripped))

if __name__ == "__main__":
    write_entry()