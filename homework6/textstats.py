from collections import Counter


def word_count(text):
    return len(text.split())


def char_count(text):
    return len(text)


def top_words(text, limit=3):
    words = [w.strip(".,!?;:").casefold() for w in text.split()]
    words = [w for w in words if w]
    return Counter(words).most_common(limit)


if __name__ == "__main__":
    text = "the quick brown fox jumps over the lazy dog. The quick fox sleeps."
    print(word_count(text), char_count(text))
    print(top_words(text))
