import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/api";

function CompareContractsPage() {
  const navigate = useNavigate();

  const [contracts, setContracts] = useState([]);
  const [contractAId, setContractAId] = useState("");
  const [contractBId, setContractBId] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const fetchContracts = async () => {
      try {
        const response = await api.get("/contracts/");
        setContracts(response.data);
      } catch (err) {
        setError("Sözleşmeler alınırken hata oluştu.");
      }
    };

    fetchContracts();
  }, []);

  const handleCompare = async (event) => {
    event.preventDefault();

    setError("");

    if (!contractAId || !contractBId) {
      setError("Lütfen iki sözleşme seç.");
      return;
    }

    if (contractAId === contractBId) {
      setError("Aynı sözleşme kendisiyle karşılaştırılamaz.");
      return;
    }

    setLoading(true);

    try {
      const comparisonResponse = await api.post("/comparisons/", {
        contract_a_id: Number(contractAId),
        contract_b_id: Number(contractBId),
      });

      const comparisonId = comparisonResponse.data.comparison.id;

      await api.post(`/comparisons/${comparisonId}/clause-analysis`);

      navigate(`/risk-report/${comparisonId}`);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Karşılaştırma yapılırken hata oluştu. Önce iki sözleşme için metin çıkarma ve madde ayırma işlemlerini yaptığından emin ol."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="container">
        <div className="card">
          <h2>Sözleşme Karşılaştır</h2>

          <p>
            Karşılaştırma yapmadan önce iki sözleşme için de metin çıkarma ve
            madde ayırma işlemlerinin yapılmış olması gerekir.
          </p>

          {error && <p className="error">{error}</p>}

          <form onSubmit={handleCompare}>
            <label className="label">Birinci Sözleşme</label>
            <select
              className="select"
              value={contractAId}
              onChange={(event) => setContractAId(event.target.value)}
            >
              <option value="">Sözleşme seç</option>
              {contracts.map((contract) => (
                <option key={contract.id} value={contract.id}>
                  #{contract.id} - {contract.title}
                </option>
              ))}
            </select>

            <label className="label">İkinci Sözleşme</label>
            <select
              className="select"
              value={contractBId}
              onChange={(event) => setContractBId(event.target.value)}
            >
              <option value="">Sözleşme seç</option>
              {contracts.map((contract) => (
                <option key={contract.id} value={contract.id}>
                  #{contract.id} - {contract.title}
                </option>
              ))}
            </select>

            <button className="btn" type="submit" disabled={loading}>
              {loading ? "Analiz yapılıyor..." : "Karşılaştır ve Rapor Oluştur"}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default CompareContractsPage;