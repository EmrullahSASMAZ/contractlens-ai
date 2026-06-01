# ContractLens AI

ContractLens AI, iki farklı sözleşmeyi karşılaştırmak, sözleşme maddelerini analiz etmek ve AI destekli risk raporu üretmek için geliştirilmiş bir sözleşme karşılaştırma sistemidir.

## Proje Amacı

Bu projenin amacı, sözleşmeler arasındaki benzerlikleri, farklılıkları, eksik maddeleri ve potansiyel riskli alanları otomatik olarak analiz eden bir karar destek sistemi geliştirmektir.

Sistem hukuki danışmanlık yerine geçmez. Kullanıcıya ön inceleme ve analiz desteği sağlar.

## Kullanılan Teknolojiler

### Backend

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- pypdf
- sentence-transformers
- scikit-learn
- NumPy

### Frontend

- React
- Vite
- Axios
- React Router DOM

## Temel Özellikler

- PDF ve TXT sözleşme yükleme
- Sözleşmeden metin çıkarma
- Metni temizleme
- Sözleşmeyi maddelere ayırma
- Genel sözleşme karşılaştırması
- Madde bazlı karşılaştırma
- Semantik AI benzerlik analizi
- Risk seviyesi belirleme
- Açıklamalı risk raporu oluşturma
- React arayüzü üzerinden uçtan uca kullanım

## Proje Mimarisi

```text
contractlens-ai/
│
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── utils/
│   │
│   ├── uploads/
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   └── pages/
│   │
│   └── package.json
│
├── .env.example
├── .gitignore
└── README.md




Backend Kurulumu

Önce proje klasörüne girin:

cd contractlens-ai/backend

Sanal ortam oluşturun:

python -m venv venv

Sanal ortamı aktif edin:

Windows:

.\venv\Scripts\activate

Paketleri kurun:

pip install -r requirements.txt

.env dosyası oluşturun:

APP_NAME=ContractLens AI
APP_VERSION=1.0.0
APP_DESCRIPTION=AI destekli sözleşme karşılaştırma ve risk analizi sistemi

DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=contractlens_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your_postgresql_password

PostgreSQL içinde veritabanını oluşturun:

CREATE DATABASE contractlens_db;

Tabloları oluşturun:

python -m app.database.init_db

Backend’i çalıştırın:

python -m uvicorn app.main:app --reload

Swagger dokümantasyonu:

http://127.0.0.1:8000/docs
Frontend Kurulumu

Frontend klasörüne girin:

cd contractlens-ai/frontend

Paketleri kurun:

npm install

Frontend’i çalıştırın:

npm run dev

Uygulamayı açın:

http://localhost:5173
Kullanım Akışı
Sözleşme yüklenir.
Yüklenen sözleşmeden metin çıkarılır.
Metin sözleşme maddelerine ayrılır.
İki sözleşme seçilerek karşılaştırma başlatılır.
Madde bazlı semantik analiz oluşturulur.
Risk raporu görüntülenir.
API Endpointleri
Health
GET /health/
GET /health/db
Contracts
POST /contracts/upload
GET /contracts/
GET /contracts/{contract_id}
DELETE /contracts/{contract_id}
Text Extraction
POST /contracts/{contract_id}/extract-text
Clauses
POST /contracts/{contract_id}/split-clauses
GET /contracts/{contract_id}/clauses
DELETE /contracts/{contract_id}/clauses
Comparisons
POST /comparisons/
GET /comparisons/
GET /comparisons/{comparison_id}
DELETE /comparisons/{comparison_id}
Clause Analysis
POST /comparisons/{comparison_id}/clause-analysis
GET /comparisons/{comparison_id}/results
DELETE /comparisons/{comparison_id}/results
Risk Report
GET /comparisons/{comparison_id}/risk-report
Sürüm Yol Haritası
V0: Temiz proje kurulumu
V1: Backend mimarisi ve PostgreSQL bağlantısı
V2: Sözleşme yükleme ve listeleme
V3: Metin çıkarma sistemi
V4: Madde ayırma sistemi
V5: Basit sözleşme karşılaştırma
V6: Madde bazlı karşılaştırma
V7: Semantik AI benzerlik analizi
V8: Risk analizi ve açıklamalı rapor
V9: React frontend başlangıcı
V10: Final temizlik ve GitHub yükleme
Notlar

Bu sistem hukuki danışmanlık sağlamaz. Çıktılar karar destek amacıyla kullanılmalıdır. Nihai sözleşme değerlendirmesi için uzman görüşü alınmalıdır.

Geliştirilebilir Alanlar
Alembic migration sistemi
Kullanıcı girişi ve yetkilendirme
PDF rapor indirme
OCR desteği
DOCX dosya desteği
Daha gelişmiş risk sınıflandırma
Embedding cache sistemi
Dashboard ve grafikler




        ```text
    Bu sistem hukuki danışmanlık sağlamaz. Çıktılar karar destek amacıyla kullanılmalıdır.