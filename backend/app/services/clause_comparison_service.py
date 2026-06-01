import re
from difflib import SequenceMatcher

from app.models.clause_model import ContractClause
from app.services.semantic_similarity_service import calculate_semantic_similarity


def normalize_clause_text(text: str) -> str:
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^\wğüşöçıİĞÜŞÖÇ\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def calculate_text_similarity(text_a: str, text_b: str) -> float:
    normalized_a = normalize_clause_text(text_a)
    normalized_b = normalize_clause_text(text_b)

    if not normalized_a or not normalized_b:
        return 0.0

    ratio = SequenceMatcher(None, normalized_a, normalized_b).ratio()

    return round(ratio * 100, 2)


def calculate_clause_similarity(text_a: str, text_b: str) -> float:
    """
    V7:
    Basit metin benzerliği + semantik AI benzerliği birlikte kullanılır.

    Ağırlık:
    - %30 klasik metin benzerliği
    - %70 semantik AI benzerliği
    """
    text_similarity = calculate_text_similarity(text_a, text_b)
    semantic_similarity = calculate_semantic_similarity(text_a, text_b)

    final_score = (text_similarity * 0.30) + (semantic_similarity * 0.70)

    return round(final_score, 2)


def determine_match_status(similarity_score: float) -> str:
    if similarity_score >= 80:
        return "SEMANTIC_MATCH"

    if similarity_score >= 60:
        return "SEMANTIC_CHANGED"

    if similarity_score >= 35:
        return "LOW_SEMANTIC_SIMILARITY"

    return "MISSING_OR_UNRELATED"


def determine_risk_level(
    similarity_score: float,
    content_a: str | None,
    content_b: str | None
) -> str:
    if content_a is None or content_b is None:
        return "HIGH"

    if similarity_score >= 80:
        return "LOW"

    if similarity_score >= 60:
        return "MEDIUM"

    return "HIGH"


def generate_clause_difference_summary(
    clause_a: ContractClause | None,
    clause_b: ContractClause | None,
    similarity_score: float,
    match_status: str,
    risk_level: str
) -> str:
    if clause_a and not clause_b:
        return (
            f"Birinci sözleşmedeki '{clause_a.clause_number or '-'}' numaralı madde "
            f"ikinci sözleşmede anlamlı bir karşılık bulamadı. "
            f"Bu durum {risk_level} risk olarak değerlendirildi."
        )

    if clause_b and not clause_a:
        return (
            f"İkinci sözleşmede bulunan '{clause_b.clause_number or '-'}' numaralı madde "
            f"birinci sözleşmede anlamlı bir karşılık bulamadı. "
            f"Bu durum {risk_level} risk olarak değerlendirildi."
        )

    if match_status == "SEMANTIC_MATCH":
        return (
            f"Maddeler anlam bakımından yüksek oranda benzerdir. "
            f"Semantik benzerlik skoru %{similarity_score}. Risk seviyesi: {risk_level}."
        )

    if match_status == "SEMANTIC_CHANGED":
        return (
            f"Maddeler anlam olarak kısmen benzerdir; ancak içerikte dikkate değer değişiklikler olabilir. "
            f"Semantik benzerlik skoru %{similarity_score}. Risk seviyesi: {risk_level}."
        )

    if match_status == "LOW_SEMANTIC_SIMILARITY":
        return (
            f"Maddeler arasında düşük düzeyde anlam benzerliği vardır. "
            f"Semantik benzerlik skoru %{similarity_score}. Detaylı inceleme önerilir. "
            f"Risk seviyesi: {risk_level}."
        )

    return (
        f"Maddeler anlam bakımından güçlü bir eşleşme göstermemektedir. "
        f"Semantik benzerlik skoru %{similarity_score}. Bu fark kritik olabilir. "
        f"Risk seviyesi: {risk_level}."
    )


def find_best_matching_clause(
    source_clause: ContractClause,
    target_clauses: list[ContractClause],
    used_target_clause_ids: set[int]
) -> tuple[ContractClause | None, float]:
    best_clause = None
    best_score = 0.0

    for target_clause in target_clauses:
        if target_clause.id in used_target_clause_ids:
            continue

        score = calculate_clause_similarity(
            source_clause.content,
            target_clause.content
        )

        if score > best_score:
            best_score = score
            best_clause = target_clause

    return best_clause, best_score


def build_clause_comparison_results(
    clauses_a: list[ContractClause],
    clauses_b: list[ContractClause],
    minimum_match_score: float = 35.0
) -> list[dict]:
    results = []
    used_b_clause_ids: set[int] = set()

    for clause_a in clauses_a:
        best_clause_b, similarity_score = find_best_matching_clause(
            source_clause=clause_a,
            target_clauses=clauses_b,
            used_target_clause_ids=used_b_clause_ids
        )

        if best_clause_b and similarity_score >= minimum_match_score:
            used_b_clause_ids.add(best_clause_b.id)

            match_status = determine_match_status(similarity_score)
            risk_level = determine_risk_level(
                similarity_score=similarity_score,
                content_a=clause_a.content,
                content_b=best_clause_b.content
            )

            difference_summary = generate_clause_difference_summary(
                clause_a=clause_a,
                clause_b=best_clause_b,
                similarity_score=similarity_score,
                match_status=match_status,
                risk_level=risk_level
            )

            results.append(
                {
                    "clause_a_id": clause_a.id,
                    "clause_b_id": best_clause_b.id,
                    "similarity_score": similarity_score,
                    "match_status": match_status,
                    "risk_level": risk_level,
                    "difference_summary": difference_summary
                }
            )

        else:
            risk_level = "HIGH"
            match_status = "MISSING_IN_B"

            difference_summary = generate_clause_difference_summary(
                clause_a=clause_a,
                clause_b=None,
                similarity_score=0.0,
                match_status=match_status,
                risk_level=risk_level
            )

            results.append(
                {
                    "clause_a_id": clause_a.id,
                    "clause_b_id": None,
                    "similarity_score": 0.0,
                    "match_status": match_status,
                    "risk_level": risk_level,
                    "difference_summary": difference_summary
                }
            )

    for clause_b in clauses_b:
        if clause_b.id not in used_b_clause_ids:
            risk_level = "MEDIUM"
            match_status = "EXTRA_IN_B"

            difference_summary = generate_clause_difference_summary(
                clause_a=None,
                clause_b=clause_b,
                similarity_score=0.0,
                match_status=match_status,
                risk_level=risk_level
            )

            results.append(
                {
                    "clause_a_id": None,
                    "clause_b_id": clause_b.id,
                    "similarity_score": 0.0,
                    "match_status": match_status,
                    "risk_level": risk_level,
                    "difference_summary": difference_summary
                }
            )

    return results