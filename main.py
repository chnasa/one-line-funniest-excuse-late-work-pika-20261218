"""Write the entry text to /output/entry.txt (program/v1 harness)."""
import os

ENTRY = (
    "Snooze & Explain writes the excuse your alarm clock couldn't. "
    "Slide the tone dial from professional to unhinged and get a "
    "send-ready late-to-work line in seconds, like: 'Sorry I'm late "
    "— I set 9 alarms and they unionised.'\n"
    "• Tone dial: sheepish to shameless\n"
    "• Boss, commute and minutes-late aware\n"
    "• One-tap copy into chat, never repeats itself\n"
    "Download Snooze & Explain and turn oversleeping into copywriting."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, "gate: 1-500 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
