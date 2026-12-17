import json
from collections import Counter
from pathlib import Path


def word_report(text):
    """Return lines, words, chars and the top three words."""
    if not text:
        lines = 0
    else:
        lines = text.count("\n") + 1

    words = []
    for raw_word in text.split():
        cleaned = raw_word.strip(".,!?;:").casefold()
        if cleaned:
            words.append(cleaned)

    return {
        "lines": lines,
        "words": len(words),
        "chars": len(text),
        "top": Counter(words).most_common(3),
    }


def write_report(text, path):
    """Write the word report as UTF-8 JSON with indent=2."""
    report = word_report(text)
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def read_report(path):
    """Read and return the JSON report as a dict."""
    file_path = Path(path)
    return json.loads(file_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    import tempfile

    sample = "the quick brown fox jumps over the lazy dog. The quick fox sleeps."
    print(word_report(sample))

    # Scriem într-un folder temporar ca să nu lăsăm fișiere de test în proiect
    with tempfile.TemporaryDirectory() as tmp_dir:
        report_path = Path(tmp_dir) / "report.json"
        write_report(sample, report_path)

        print("\nConținut JSON:")
        print(report_path.read_text(encoding="utf-8"))

        loaded = read_report(report_path)
        print("Citit din JSON:", loaded)
