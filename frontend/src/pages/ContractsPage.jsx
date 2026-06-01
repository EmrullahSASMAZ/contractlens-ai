import { useEffect, useState } from "react";
import api from "../api/api";

function ContractsPage() {
  const [contracts, setContracts] = useState([]);
  const [error, setError] = useState("");
  const [loadingId, setLoadingId] = useState(null);

  const fetchContracts = async () => {
    try {
      const response = await api.get("/contracts/");
      setContracts(response.data);
    } catch (err) {
      setError("Sözleşmeler alınırken hata oluştu.");
    }
  };

  useEffect(() => {
    fetchContracts();
  }, []);

  const handleExtractText = async (contractId) => {
    setLoadingId(contractId);
    setError("");

    try {
      await api.post(`/contracts/${contractId}/extract-text`);
      alert("Metin çıkarma işlemi başarılı.");
    } catch (err) {
      setError(err.response?.data?.detail || "Metin çıkarma hatası.");
    } finally {
      setLoadingId(null);
    }
  };

  const handleSplitClauses = async (contractId) => {
    setLoadingId(contractId);
    setError("");

    try {
      await api.post(`/contracts/${contractId}/split-clauses`);
      alert("Madde ayırma işlemi başarılı.");
    } catch (err) {
      setError(err.response?.data?.detail || "Madde ayırma hatası.");
    } finally {
      setLoadingId(null);
    }
  };

  const handleDelete = async (contractId) => {
    const confirmed = confirm("Bu sözleşmeyi silmek istediğine emin misin?");

    if (!confirmed) return;

    try {
      await api.delete(`/contracts/${contractId}`);
      fetchContracts();
    } catch (err) {
      setError("Sözleşme silinirken hata oluştu.");
    }
  };

  return (
    <div className="page">
      <div className="container">
        <div className="card">
          <h2>Yüklenen Sözleşmeler</h2>
          {error && <p className="error">{error}</p>}
        </div>

        {contracts.length === 0 && (
          <div className="card">
            <p>Henüz sözleşme yüklenmedi.</p>
          </div>
        )}

        {contracts.map((contract) => (
          <div className="card" key={contract.id}>
            <h3>{contract.title}</h3>
            <p>
              <strong>ID:</strong> {contract.id}
            </p>
            <p>
              <strong>Dosya:</strong> {contract.original_filename}
            </p>
            <p>
              <strong>Tür:</strong> {contract.file_type}
            </p>

            <div style={{ display: "flex", gap: "10px", flexWrap: "wrap" }}>
              <button
                className="btn"
                onClick={() => handleExtractText(contract.id)}
                disabled={loadingId === contract.id}
              >
                Metin Çıkar
              </button>

              <button
                className="btn btn-secondary"
                onClick={() => handleSplitClauses(contract.id)}
                disabled={loadingId === contract.id}
              >
                Maddelere Ayır
              </button>

              <button
                className="btn"
                style={{ background: "#dc2626" }}
                onClick={() => handleDelete(contract.id)}
              >
                Sil
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ContractsPage;