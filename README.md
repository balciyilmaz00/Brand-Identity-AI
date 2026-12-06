# Brand Identity AI

Yapay zekâ destekli marka kimliği ve dijital iletişim öneri platformu.

## Özellikler
- Marka bilgisi formu
- Marka konumlandırması, hikâyesi ve slogan önerileri
- Görsel renk paleti ve tipografi önerileri
- Instagram ve LinkedIn metinleri
- Sosyal medya içerik fikirleri ve takvimi
- PDF marka kimliği raporu
- JSON ile yerel marka kayıtları

## Kurulum

Python 3.10 veya üzeri önerilir.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Paketleri yükleyin:
```bash
pip install -r requirements.txt
```

Uygulamayı çalıştırın:
```bash
streamlit run app.py
```

## Not
Bu portföy sürümü harici bir LLM API'si veya canlı rakip araştırması kullanmaz. Analiz motoru, kullanıcı girdilerine dayalı kural tabanlı öneriler üretir. Gerçek ticari kullanım öncesinde kullanıcı araştırması, marka uzmanı değerlendirmesi ve güvenlik testleri yapılmalıdır.
