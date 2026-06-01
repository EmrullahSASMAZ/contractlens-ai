function HomePage() {
  return (
    <div className="page">
      <div className="container">
        <div className="card">
          <h1>ContractLens AI</h1>
          <p>
            AI destekli sözleşme karşılaştırma ve risk analizi sistemi.
          </p>

          <p>
            Bu sistem iki sözleşmeyi yükleyip metin çıkarma, madde ayırma,
            madde bazlı karşılaştırma, semantik benzerlik analizi ve risk
            raporu üretme süreçlerini destekler.
          </p>
        </div>

        <div className="grid">
          <div className="card">
            <h3>1. Sözleşme Yükle</h3>
            <p>PDF veya TXT formatındaki sözleşmeleri sisteme ekle.</p>
          </div>

          <div className="card">
            <h3>2. Karşılaştır</h3>
            <p>İki sözleşmeyi seçerek analiz sürecini başlat.</p>
          </div>

          <div className="card">
            <h3>3. Risk Raporu</h3>
            <p>Eksik, değişmiş ve riskli maddeleri görüntüle.</p>
          </div>

          <div className="card">
            <h3>4. Karar Destek</h3>
            <p>
              Sistem hukuki karar vermez; ön inceleme ve analiz desteği sağlar.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default HomePage;