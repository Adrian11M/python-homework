from textstats import word_count, char_count, top_words


if __name__ == "__main__":
    text = "the quick brown fox jumps over the lazy dog. The quick fox sleeps."
    print(word_count(text), char_count(text))
    print(top_words(text))
