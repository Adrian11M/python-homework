raw_input = input("words: ")
words = raw_input.split()
groups={}
for word in words:
    sorted_letters = "".join(sorted(word.lower()))
    if sorted_letters not in groups:
        groups[sorted_letters] = []
    groups[sorted_letters].append(word)

for group in groups.values():
    sorted_group = sorted(group, key=str.lower)
    print(", ".join(sorted_group))

if groups:
    largest_group = max(groups.values(), key=len)
    sorted_largest = sorted(largest_group, key=str.lower)
    print(f"\nLargest group ({len(sorted_largest)}words): {', '.join(sorted_largest)}")
