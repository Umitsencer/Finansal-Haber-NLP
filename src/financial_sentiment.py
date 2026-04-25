import warnings
warnings.filterwarnings('ignore')
import os

try:
    from transformers import pipeline
except ImportError:
    print("HATA: 'transformers' kutuphanesi bulunamadi.")
    print("Lutfen terminalden su komutu calistirin: pip install transformers torch")
    exit(1)

class FinancialNewsAnalyzer:
    def __init__(self):
        print("------------------------------------------------------------")
        print("HuggingFace FinBERT Modeli Yukleniyor...")
        print("(Not: Bu islem ilk calistirmada internet hizina bagli olarak modelin indirilmesi icin birkac dakika surebilir.)")
        print("------------------------------------------------------------\n")
        
        # FinBERT: Finansal veriler uzerinde ozel olarak egitilmis bir LLM'dir
        self.analyzer = pipeline("sentiment-analysis", model="ProsusAI/finbert")
        print("✅ FinBERT Yapay Zeka Modeli Basariyla Yuklendi!\n")

    def analyze_news(self, news_list):
        print("=" * 70)
        print("📰 FINANSAL HABER DUYGU ANALIZI VE ALGORITMIK SINYAL RAPORU")
        print("=" * 70)
        
        results = self.analyzer(news_list)
        
        for news, result in zip(news_list, results):
            label = result['label'].upper()
            score = result['score'] * 100
            
            # Gorsel ikonlar ile ticaret sinyalleri
            icon = "🟢" if label == "POSITIVE" else "🔴" if label == "NEGATIVE" else "⚪"
            
            print(f"Haber Analizi : \"{news}\"")
            print(f"Piyasa Sinyali: {icon} {label} (Yapay Zeka Guven Skoru: %{score:.2f})")
            print("-" * 70)

if __name__ == "__main__":
    # Gercek dunya senaryosu: Piyasa haber akisi (Feed)
    sample_news = [
        "Apple reports record-breaking revenue in Q3, exceeding all Wall Street expectations.",
        "The central bank unexpectedly raises interest rates, causing massive panic in the stock market.",
        "Company XYZ announces a regular board meeting scheduled for next Monday.",
        "Tesla's supply chain issues continue to delay production of the new model.",
        "Inflation drops to a 3-year low, signaling a strong economic recovery."
    ]
    
    bot = FinancialNewsAnalyzer()
    bot.analyze_news(sample_news)