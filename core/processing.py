def process_data(data: str) -> str:
    """Переводит строку в верхний регистр."""
    return data.upper()


def count_words(data: str) -> int:
    """Считает количество слов в строке."""
    return len(data.split())
