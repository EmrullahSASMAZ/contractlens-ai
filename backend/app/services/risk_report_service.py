from app.models.comparison_model import Comparison
from app.models.comparison_result_model import ComparisonResult


def get_clause_preview(content: str | None, max_length: int = 300) -> str | None:
    if not content:
        return None

    content = content.strip()

    if len(content) <= max_length:
        return content

    return content[:max_length] + "..."


def result_to_report_item(result: ComparisonResult) -> dict:
    clause_a = result.clause_a
    clause_b = result.clause_b

    return {
        "result_id": result.id,

        "clause_a_id": result.clause_a_id,
        "clause_b_id": result.clause_b_id,

        "clause_a_number": clause_a.clause_number if clause_a else None,
        "clause_a_title": clause_a.title if clause_a else None,
        "clause_a_preview": get_clause_preview(clause_a.content) if clause_a else None,

        "clause_b_number": clause_b.clause_number if clause_b else None,
        "clause_b_title": clause_b.title if clause_b else None,
        "clause_b_preview": get_clause_preview(clause_b.content) if clause_b else None,

        "similarity_score": result.similarity_score,
        "match_status": result.match_status,
        "risk_level": result.risk_level,
        "difference_summary": result.difference_summary,
    }


def calculate_overall_risk_level(
    high_risk_count: int,
    medium_risk_count: int,
    total_result_count: int,
    overall_similarity_score: float
) -> str:
    if total_result_count == 0:
        return "UNKNOWN"

    high_risk_ratio = high_risk_count / total_result_count
    medium_risk_ratio = medium_risk_count / total_result_count

    if high_risk_ratio >= 0.35:
        return "HIGH"

    if high_risk_count >= 2 and overall_similarity_score < 70:
        return "HIGH"

    if high_risk_count >= 1:
        return "MEDIUM"

    if medium_risk_ratio >= 0.40:
        return "MEDIUM"

    if overall_similarity_score >= 80:
        return "LOW"

    if overall_similarity_score >= 60:
        return "MEDIUM"

    return "HIGH"


def build_executive_summary(
    comparison: Comparison,
    overall_risk_level: str,
    total_result_count: int,
    high_risk_count: int,
    medium_risk_count: int,
    low_risk_count: int,
    missing_clause_count: int,
    extra_clause_count: int,
    changed_clause_count: int,
    matched_clause_count: int
) -> str:
    return (
        f"Bu rapor, {comparison.contract_a_id} ve {comparison.contract_b_id} numaralı "
        f"sözleşmelerin madde bazlı karşılaştırma sonuçlarına göre oluşturulmuştur. "
        f"Genel benzerlik skoru %{comparison.similarity_score} olarak hesaplanmıştır. "
        f"Toplam {total_result_count} madde sonucu değerlendirilmiştir. "
        f"{high_risk_count} yüksek riskli, {medium_risk_count} orta riskli ve "
        f"{low_risk_count} düşük riskli sonuç bulunmaktadır. "
        f"{missing_clause_count} madde ikinci sözleşmede güçlü karşılık bulamamış, "
        f"{extra_clause_count} madde ise ikinci sözleşmede ekstra madde olarak değerlendirilmiştir. "
        f"{changed_clause_count} madde değişmiş veya kısmen benzer görünmektedir. "
        f"{matched_clause_count} madde ise yüksek düzeyde benzerlik göstermektedir. "
        f"Genel risk seviyesi {overall_risk_level} olarak belirlenmiştir."
    )


def build_recommendations(
    overall_risk_level: str,
    high_risk_count: int,
    missing_clause_count: int,
    extra_clause_count: int,
    changed_clause_count: int
) -> list[str]:
    recommendations = []

    if overall_risk_level == "HIGH":
        recommendations.append(
            "Genel risk seviyesi yüksek olduğu için sözleşmeler manuel olarak detaylı incelenmelidir."
        )

    if high_risk_count > 0:
        recommendations.append(
            "Yüksek riskli maddeler öncelikli olarak kontrol edilmeli ve taraflar açısından hukuki etkileri değerlendirilmelidir."
        )

    if missing_clause_count > 0:
        recommendations.append(
            "Birinci sözleşmede olup ikinci sözleşmede güçlü karşılık bulamayan maddeler eksik madde riski açısından incelenmelidir."
        )

    if extra_clause_count > 0:
        recommendations.append(
            "İkinci sözleşmede ekstra görünen maddelerin taraflara yeni yükümlülük getirip getirmediği kontrol edilmelidir."
        )

    if changed_clause_count > 0:
        recommendations.append(
            "Değişmiş görünen maddelerde özellikle ödeme, süre, fesih, gizlilik ve sorumluluk ifadeleri dikkatle karşılaştırılmalıdır."
        )

    if not recommendations:
        recommendations.append(
            "Sözleşmeler genel olarak düşük riskli görünmektedir; yine de nihai değerlendirme için uzman kontrolü önerilir."
        )

    recommendations.append(
        "Bu rapor hukuki danışmanlık yerine geçmez; karar destek amacıyla kullanılmalıdır."
    )

    return recommendations


def build_risk_report(
    comparison: Comparison,
    results: list[ComparisonResult]
) -> dict:
    total_result_count = len(results)

    high_risk_results = [
        result for result in results
        if result.risk_level == "HIGH"
    ]

    medium_risk_results = [
        result for result in results
        if result.risk_level == "MEDIUM"
    ]

    low_risk_results = [
        result for result in results
        if result.risk_level == "LOW"
    ]

    missing_results = [
        result for result in results
        if result.match_status in ["MISSING_IN_B", "MISSING_OR_UNRELATED"]
    ]

    extra_results = [
        result for result in results
        if result.match_status == "EXTRA_IN_B"
    ]

    changed_results = [
        result for result in results
        if result.match_status in [
            "CHANGED",
            "SEMANTIC_CHANGED",
            "LOW_SIMILARITY",
            "LOW_SEMANTIC_SIMILARITY"
        ]
    ]

    matched_results = [
        result for result in results
        if result.match_status in ["MATCHED", "SEMANTIC_MATCH"]
    ]

    high_risk_count = len(high_risk_results)
    medium_risk_count = len(medium_risk_results)
    low_risk_count = len(low_risk_results)

    missing_clause_count = len(missing_results)
    extra_clause_count = len(extra_results)
    changed_clause_count = len(changed_results)
    matched_clause_count = len(matched_results)

    overall_risk_level = calculate_overall_risk_level(
        high_risk_count=high_risk_count,
        medium_risk_count=medium_risk_count,
        total_result_count=total_result_count,
        overall_similarity_score=comparison.similarity_score
    )

    executive_summary = build_executive_summary(
        comparison=comparison,
        overall_risk_level=overall_risk_level,
        total_result_count=total_result_count,
        high_risk_count=high_risk_count,
        medium_risk_count=medium_risk_count,
        low_risk_count=low_risk_count,
        missing_clause_count=missing_clause_count,
        extra_clause_count=extra_clause_count,
        changed_clause_count=changed_clause_count,
        matched_clause_count=matched_clause_count
    )

    recommendations = build_recommendations(
        overall_risk_level=overall_risk_level,
        high_risk_count=high_risk_count,
        missing_clause_count=missing_clause_count,
        extra_clause_count=extra_clause_count,
        changed_clause_count=changed_clause_count
    )

    return {
        "comparison_id": comparison.id,

        "contract_a_id": comparison.contract_a_id,
        "contract_b_id": comparison.contract_b_id,

        "overall_similarity_score": comparison.similarity_score,
        "overall_risk_level": overall_risk_level,

        "total_result_count": total_result_count,
        "high_risk_count": high_risk_count,
        "medium_risk_count": medium_risk_count,
        "low_risk_count": low_risk_count,

        "missing_clause_count": missing_clause_count,
        "extra_clause_count": extra_clause_count,
        "changed_clause_count": changed_clause_count,
        "matched_clause_count": matched_clause_count,

        "executive_summary": executive_summary,
        "recommendations": recommendations,

        "high_risk_items": [
            result_to_report_item(result)
            for result in high_risk_results
        ],

        "missing_items": [
            result_to_report_item(result)
            for result in missing_results
        ],

        "extra_items": [
            result_to_report_item(result)
            for result in extra_results
        ],

        "changed_items": [
            result_to_report_item(result)
            for result in changed_results
        ],
    }