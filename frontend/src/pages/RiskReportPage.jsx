import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/api";

function getRiskBadgeClass(riskLevel) {
  if (riskLevel === "HIGH") return "badge badge-high";
  if (riskLevel === "MEDIUM") return "badge badge-medium";
  if (riskLevel === "LOW") return "badge badge-low";
  return "badge";
}

function RiskReportPage() {
  const { comparisonId } = useParams();

  const [report, setReport] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchReport = async () => {
      try {
        const response = await api.get(
          `/comparisons/${comparisonId}/risk-report`
        );
        setReport(response.data);
      } catch (err) {
        setError(
          err.response?.data?.detail || "Risk raporu alınırken hata oluştu."
        );
      }
    };

    fetchReport();
  }, [comparisonId]);

  if (error) {
    return (
      <div className="page">
        <div className="container">
          <div className="card">
            <p className="error">{error}</p>
          </div>
        </div>
      </div>
    );
  }

  if (!report) {
    return (
      <div className="page">
        <div className="container">
          <div className="card">
            <p>Rapor yükleniyor...</p>
          </div>
        </div>
      </div>
    );
  }

  const renderItems = (title, items) => (
    <div className="card">
      <h3>{title}</h3>

      {items.length === 0 ? (
        <p>Bu kategoride sonuç bulunmuyor.</p>
      ) : (
        items.map((item) => (
          <div
            key={item.result_id}
            style={{
              borderTop: "1px solid #e5e7eb",
              paddingTop: "14px",
              marginTop: "14px",
            }}
          >
            <p>
              <span className={getRiskBadgeClass(item.risk_level)}>
                {item.risk_level}
              </span>{" "}
              <span className="badge">{item.match_status}</span>
            </p>

            <p>
              <strong>Benzerlik:</strong> %{item.similarity_score}
            </p>

            <p>
              <strong>A Maddesi:</strong>{" "}
              {item.clause_a_number || "-"} {item.clause_a_title || ""}
            </p>
            <p>{item.clause_a_preview || "A tarafında madde yok."}</p>

            <p>
              <strong>B Maddesi:</strong>{" "}
              {item.clause_b_number || "-"} {item.clause_b_title || ""}
            </p>
            <p>{item.clause_b_preview || "B tarafında madde yok."}</p>

            <p>
              <strong>Açıklama:</strong> {item.difference_summary}
            </p>
          </div>
        ))
      )}
    </div>
  );

  return (
    <div className="page">
      <div className="container">
        <div className="card">
          <h2>Risk Analizi Raporu</h2>

          <p>
            <strong>Comparison ID:</strong> {report.comparison_id}
          </p>

          <p>
            <strong>Genel Benzerlik:</strong> %
            {report.overall_similarity_score}
          </p>

          <p>
            <strong>Genel Risk:</strong>{" "}
            <span className={getRiskBadgeClass(report.overall_risk_level)}>
              {report.overall_risk_level}
            </span>
          </p>
        </div>

        <div className="grid">
          <div className="card">
            <h3>Yüksek Risk</h3>
            <p>{report.high_risk_count}</p>
          </div>

          <div className="card">
            <h3>Orta Risk</h3>
            <p>{report.medium_risk_count}</p>
          </div>

          <div className="card">
            <h3>Düşük Risk</h3>
            <p>{report.low_risk_count}</p>
          </div>

          <div className="card">
            <h3>Toplam Sonuç</h3>
            <p>{report.total_result_count}</p>
          </div>
        </div>

        <div className="card">
          <h3>Yönetici Özeti</h3>
          <p>{report.executive_summary}</p>
        </div>

        <div className="card">
          <h3>Öneriler</h3>
          <ul>
            {report.recommendations.map((recommendation, index) => (
              <li key={index}>{recommendation}</li>
            ))}
          </ul>
        </div>

        {renderItems("Yüksek Riskli Maddeler", report.high_risk_items)}
        {renderItems("Eksik Maddeler", report.missing_items)}
        {renderItems("Ekstra Maddeler", report.extra_items)}
        {renderItems("Değişmiş Maddeler", report.changed_items)}
      </div>
    </div>
  );
}

export default RiskReportPage;