import re
from difflib import SequenceMatcher


def normalize_text_for_comparison(text: str) -> str:
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^\wğüşöçıİĞÜŞÖÇ\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def tokenize_text(text: str) -> set[str]:
    normalized_text = normalize_text_for_comparison(text)

    if not normalized_text:
        return set()

    words = normalized_text.split()

    # Çok kısa kelimeleri çıkarıyoruz.
    return {word for word in words if len(word) > 2}


def calculate_sequence_similarity(text_a: str, text_b: str) -> float:
    normalized_a = normalize_text_for_comparison(text_a)
    normalized_b = normalize_text_for_comparison(text_b)

    if not normalized_a or not normalized_b:
        return 0.0

    ratio = SequenceMatcher(None, normalized_a, normalized_b).ratio()

    return round(ratio * 100, 2)


def calculate_word_similarity(text_a: str, text_b: str) -> tuple[float, int, int]:
    words_a = tokenize_text(text_a)
    words_b = tokenize_text(text_b)

    if not words_a or not words_b:
        return 0.0, 0, 0

    common_words = words_a.intersection(words_b)
    different_words = words_a.symmetric_difference(words_b)
    all_words = words_a.union(words_b)

    similarity = len(common_words) / len(all_words) * 100

    return round(similarity, 2), len(common_words), len(different_words)


def calculate_overall_similarity(text_a: str, text_b: str) -> tuple[float, int, int]:
    sequence_similarity = calculate_sequence_similarity(text_a, text_b)
    word_similarity, common_word_count, different_word_count = calculate_word_similarity(
        text_a,
        text_b
    )

    # İki farklı yöntemi dengeli bir şekilde birleştiriyoruz.
    overall_similarity = (sequence_similarity * 0.6) + (word_similarity * 0.4)

    return round(overall_similarity, 2), common_word_count, different_word_count


def generate_basic_summary(
    similarity_score: float,
    common_word_count: int,
    different_word_count: int
) -> str:
    if similarity_score >= 85:
        similarity_comment = "İki sözleşme yüksek oranda benzerdir."
    elif similarity_score >= 60:
        similarity_comment = "İki sözleşme orta düzeyde benzerdir."
    elif similarity_score >= 35:
        similarity_comment = "İki sözleşme düşük-orta düzeyde benzerdir."
    else:
        similarity_comment = "İki sözleşme arasında belirgin farklılıklar bulunmaktadır."

    return (
        f"{similarity_comment} "
        f"Ortak kelime sayısı {common_word_count}, "
        f"farklı kelime sayısı {different_word_count} olarak hesaplanmıştır. "
        f"Bu sonuç basit metin karşılaştırma algoritmasıyla üretilmiştir; "
        f"madde bazlı ve semantik AI analizi sonraki sürümlerde geliştirilecektir."
    )