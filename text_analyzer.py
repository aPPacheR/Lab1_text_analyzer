import re
from collections import Counter

def clean_text(text):
    """Очистка текста: перевод в нижний регистр, удаление знаков препинания."""
    text = text.lower()
    text = re.sub(r'[^а-яёa-z\s]', '', text)
    return text

def count_words(text):
    """Подсчёт общего количества слов в тексте."""
    words = text.split()
    return len(words)

def word_frequency(text, top_n=10):
    """Определение топ-N наиболее часто встречающихся слов."""
    words = text.split()
    # Исключаем стоп-слова (предлоги, союзы)
    stop_words = {'и', 'в', 'на', 'с', 'по', 'к', 'о', 'из', 'за', 'что',
                  'не', 'но', 'от', 'до', 'а', 'я', 'он', 'она', 'они'}
    words = [w for w in words if w not in stop_words and len(w) > 2]
    freq = Counter(words)
    return freq.most_common(top_n)

def count_sentences(text):
    """Подсчёт количества предложений (по знакам .  !  ?)."""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return len(sentences)

def analyze(text):
    """Главная функция: выводит результаты анализа текста."""
    cleaned = clean_text(text)
    total_words = count_words(cleaned)
    sentences = count_sentences(text)
    freq = word_frequency(cleaned, top_n=5)

    print("АНАЛИЗ ТЕКСТА")
    print(f"Всего слов:       {total_words}")
    print(f"Всего предложений: {sentences}")
    if sentences > 0:
        print(f"Средняя длина предложения: {total_words // sentences} слов")
    print("\nТоп-5 частых слов:")
    for i, (word, count) in enumerate(freq, 1):
        print(f"  {i}. '{word}' — {count} раз(а)")

# -------- Точка входа --------
if __name__ == "__main__":
    sample_text = (
        "Методология программирования определяет подходы к разработке программного "
        "обеспечения. Метод декомпозиции позволяет разбить сложную задачу на простые "
        "подзадачи. Разработчики применяют различные методы тестирования. "
        "Методология Agile широко используется в современных ИТ-проектах. "
        "Каждый метод имеет свою область применения и ограничения."
    )
    analyze(sample_text)
