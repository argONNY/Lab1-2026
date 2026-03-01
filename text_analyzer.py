import string
from typing import Dict, Union


def analyze_text(text: str) -> Dict[str, Union[int, float]]:
    """Анализирует сырой текст и возвращает статистику.
    Args:text (str): Входная строка.
    Returns:Dict[str, Union[int, float]]: Словарь со статистикой."""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))

    words = text.split()

    total_words = len(words)
    unique_words = len(set(words))

    if total_words > 0:
        avg_word_length = round(sum(len(word) for word in words) / total_words, 2)
    else:
        avg_word_length = 0.0

    return {
        'total_words': total_words,
        'unique_words': unique_words,
        'avg_word_length': avg_word_length
    }


if __name__ == "__main__":
    raw_text = "Hello, world! Hello everyone. This is a test... A TEST!"
    stats = analyze_text(raw_text)
    print(stats)
