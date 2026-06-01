import { useState } from "react";
import api from "../api/api";

function UploadContractPage() {
  const [title, setTitle] = useState("");
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleUpload = async (event) => {
    event.preventDefault();

    setMessage("");
    setError("");

    if (!title || !file) {
      setError("Başlık ve dosya alanı zorunludur.");
      return;
    }

    const formData = new FormData();
    formData.append("title", title);
    formData.append("file", file);

    try {
      const response = await api.post("/contracts/upload", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });

      setMessage(
        `Sözleşme başarıyla yüklendi. ID: ${response.data.contract.id}`
      );

      setTitle("");
      setFile(null);
      event.target.reset();
    } catch (err) {
      setError(
        err.response?.data?.detail || "Sözleşme yüklenirken hata oluştu."
      );
    }
  };

  return (
    <div className="page">
      <div className="container">
        <div className="card">
          <h2>Sözleşme Yükle</h2>

          <form onSubmit={handleUpload}>
            <label className="label">Sözleşme Başlığı</label>
            <input
              className="input"
              type="text"
              placeholder="Örn: Hizmet Sözleşmesi A"
              value={title}
              onChange={(event) => setTitle(event.target.value)}
            />

            <label className="label">Dosya</label>
            <input
              className="input"
              type="file"
              accept=".txt,.pdf"
              onChange={(event) => setFile(event.target.files[0])}
            />

            <button className="btn" type="submit">
              Yükle
            </button>
          </form>

          {message && <p className="success">{message}</p>}
          {error && <p className="error">{error}</p>}
        </div>
      </div>
    </div>
  );
}

export default UploadContractPage;