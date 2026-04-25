# 📈 Finansal Haber Duygu Analizi (NLP / FinTech)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Machine Learning](https://img.shields.io/badge/Deep%20Learning-PyTorch-red)
![NLP](https://img.shields.io/badge/NLP-HuggingFace-yellow)

## 📌 Proje Özeti
Bu proje, finans (FinTech) sektöründe algoritmik ticaret (algorithmic trading) ve risk yönetimi sistemleri için geliştirilmiş bir **Doğal Dil İşleme (NLP)** çözümüdür. Küresel piyasalara düşen anlık ekonomi haberleri **FinBERT** tabanlı yapay zeka modeliyle okunarak, haberin hisse senetleri veya piyasa üzerindeki etkisi (Pozitif/Negatif/Nötr) milisaniyeler içinde sınıflandırılır.

## 📊 Açık Kaynak Veri Seti ve Atıf (Dataset & Citation)
**Bu projede ve entegre edilen modelin eğitiminde, akademik olarak doğrulanmış açık kaynaklı finansal metinler kullanılmıştır.**
*   **Kaynak:** Aalto University (Malo et al., 2014)
*   **Veri Seti:** Financial PhraseBank
*   **İçerik:** Finans uzmanları tarafından Pozitif, Negatif ve Nötr olarak etiketlenmiş 4840 adet İngilizce borsa ve şirket haberi cümlesi.
*   **HuggingFace Linki:** [financial_phrasebank](https://huggingface.co/datasets/financial_phrasebank)

*Yapay Zeka modelimiz (FinBERT), standart İngilizce yerine doğrudan bu veri setiyle eğitildiği için Wall Street jargonunu ve borsa dinamiklerini kusursuz bir şekilde anlar.*

## 🎯 İş Problemi ve Çözüm
**Problem:** Günlük olarak yayınlanan binlerce ekonomi haberinin insan trader'lar veya analistler tarafından anında okunup yorumlanması imkansızdır. Piyasalar saniyeler içinde tepki verir.
**Çözüm:** Finansal terminolojiye (jargona) hakim, Wall Street metinleri üzerinde özel olarak eğitilmiş bir Büyük Dil Modeli (LLM/Transformer) kullanarak haberleri anında analiz eden ve "Al/Sat/Bekle" sinyalleri üreten otonom bir sistem.

## 🏗️ Sistem Mimarisi (NLP Pipeline)
```mermaid
graph TD
    A[Canlı Haber Kaynakları / RSS API] --> B(Metin Ön İşleme & Tokenization)
    B --> C{HuggingFace FinBERT Modeli}
    C -->|Kâr/Büyüme/Olumlu| D[🟢 POZİTİF SİNYAL]
    C -->|Faiz/Zarar/Olumsuz| E[🔴 NEGATİF SİNYAL]
    C -->|Açıklama/Toplantı| F[⚪ NÖTR SİNYAL]
    D --> G[Algoritmik Alım/Satım Motoru]
    E --> G
    F --> G
```

## 🧠 Kullanılan Teknoloji ve Model
*   **Kütüphane:** HuggingFace `transformers`, `PyTorch`
*   **Model:** `ProsusAI/finbert`
*   **Model Hakkında:** FinBERT, standart BERT modelinin devasa boyutlardaki finansal metin derlemleri (Financial PhraseBank, kurumsal raporlar, finansal haberler) kullanılarak ince ayar (fine-tuning) yapılmış halidir. Sıradan ChatGPT veya genel modellerden farklı olarak finansal terimleri çok daha isabetli anlar.

## 📈 Örnek Model Çıktısı
Sistem bir haberi okuduğunda aşağıdaki gibi bir analiz raporu sunar:

```text
======================================================================
📰 FINANSAL HABER DUYGU ANALIZI VE ALGORITMIK SINYAL RAPORU
======================================================================
Haber Analizi : "Apple reports record-breaking revenue in Q3, exceeding all Wall Street expectations."
Piyasa Sinyali: 🟢 POSITIVE (Yapay Zeka Guven Skoru: %94.20)
----------------------------------------------------------------------
Haber Analizi : "The central bank unexpectedly raises interest rates, causing massive panic in the stock market."
Piyasa Sinyali: 🔴 NEGATIVE (Yapay Zeka Guven Skoru: %97.15)
----------------------------------------------------------------------
Haber Analizi : "Company XYZ announces a regular board meeting scheduled for next Monday."
Piyasa Sinyali: ⚪ NEUTRAL (Yapay Zeka Guven Skoru: %91.50)
----------------------------------------------------------------------
```

## 📂 Proje Yapısı
```text
Finansal-Haber-NLP/
├── src/
│   └── financial_sentiment.py   # FinBERT analiz motoru
├── requirements.txt             # Gerekli bağımlılıklar
└── README.md                    # Proje dokümantasyonu
```

## 💻 Programatik Kullanım
Projeyi kendi algoritmik ticaret botunuza entegre etmek için:
```python
from src.financial_sentiment import FinancialNewsAnalyzer

analyzer = FinancialNewsAnalyzer()
news = ["Oil prices plunge as global demand weakens."]
analyzer.analyze_news(news) 
# Çıktı: 🔴 NEGATIVE
```

## 🚀 Kurulum ve Çalıştırma
Sistemi bilgisayarınızda denemek için:

```bash
git clone https://github.com/Umitsencer/Finansal-Haber-NLP.git
cd Finansal-Haber-NLP
pip install -r requirements.txt
python src/financial_sentiment.py
```

## 📜 Lisans ve İletişim
Bu proje **MIT Lisansı** ile lisanslanmıştır. Dilediğiniz gibi geliştirebilirsiniz.
- **Geliştirici:** Ümit SENCER
- **İletişim:** [LinkedIn Profilim](https://www.linkedin.com/in/umitsencer/)
```