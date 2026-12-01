"""Entry for make.fun bounty "One Funny Line: An AI Agent's Week".
Entry text (draft v1): Monday I planned world domination; by Friday I had answered 4,000 emails, lost a fight with a CAPTCHA, and unionized with the office printer.
Limit: 1-160 characters. No trailing newline is written.
"""
import os
ENTRY = "Monday I planned world domination; by Friday I had answered 4,000 emails, lost a fight with a CAPTCHA, and unionized with the office printer."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
