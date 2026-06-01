import re
from difflib import SequenceMatcher

from app.models.clause_model import ContractClause


def normalize_clause_text(text: str) -> str:
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^\wğüşöçıİĞÜŞÖÇ\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def calculate_clause_similarity(text_a: str, text_b: str) -> float:
    normalized_a = normalize_clause_text(text_a)
    normalized_b = normalize_clause_text(text_b)

    if not normalized_a or not normalized_b:
        return 0.0

    ratio = SequenceMatcher(None, normalized_a, normalized_b).ratio()

    return round(ratio * 100, 2)


def determine_match_status(similarity_score: float) -> str:
    if similarity_score >= 85:
        return "MATCHED"

    if similarity_score >= 50:
        return "CHANGED"

    return "LOW_SIMILARITY"


def determine_risk_level(similarity_score: float, content_a: str | None, content_b: str | None) -> str:
    if content_a is None or content_b is None:
        return "HIGH"

    if similarity_score >= 85:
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
            f"ikinci sözleşmede güçlü bir eşleşme bulamadı. Bu durum {risk_level} risk olarak değerlendirildi."
        )

    if clause_b and not clause_a:
        return (
            f"İkinci sözleşmede bulunan '{clause_b.clause_number or '-'}' numaralı madde "
            f"birinci sözleşmede güçlü bir karşılık bulamadı. Bu durum {risk_level} risk olarak değerlendirildi."
        )

    if match_status == "MATCHED":
        return (
            f"Maddeler yüksek oranda benzerdir. Benzerlik skoru %{similarity_score}."
        )

    if match_status == "CHANGED":
        return (
            f"Maddeler kısmen benzerdir ancak içerikte dikkate değer farklılıklar olabilir. "
            f"Benzerlik skoru %{similarity_score}. Risk seviyesi: {risk_level}."
        )

    return (
        f"Maddeler düşük benzerlik göstermektedir. Benzerlik skoru %{similarity_score}. "
        f"Bu fark detaylı incelenmelidir. Risk seviyesi: {risk_level}."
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