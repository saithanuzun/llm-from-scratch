import get_data

def examine_data():

    text = get_data.download_tiny_shakespeare()

    print(f"\nData loaded: {len(text):,} characters")
    print(f"Approximately {len(text.split()):,} words")


    chars = sorted(list(set(text)))
    print(f"Unique characters: {len(chars)}")
    print(f"Characters: {''.join(chars)}")

    from collections import Counter
    counter = Counter(text.split())
    most_common = counter.most_common(5)  # top 5 words
    print(f"most common chars = {most_common}")

