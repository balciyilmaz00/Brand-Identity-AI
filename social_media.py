def generate_social_pack(brand, analysis):
    name = brand.get("name", "Marka")
    sector = brand.get("sector", "sektör")
    tone = brand.get("tone", "Profesyonel")
    audience = brand.get("audience") or "hedef kitleniz"
    bio = f"{name} | {sector}\n{analysis['positioning'][:95]}\nDetaylar ve bizimle iletişim için mesaj gönderin."
    linkedin = (f"{name}, {sector} alanında {audience.lower()} kitlesine yönelik çözümler sunmayı hedefleyen bir markadır. "
                f"{analysis['mission']} Marka yaklaşımımız; {', '.join(analysis['values'])} değerlerine dayanır.")
    ideas = [
        f"{name} nasıl ortaya çıktı? Marka hikâyemiz",
        "Hedef kitlenizin yaşadığı temel sorun ve çözüm yaklaşımınız",
        "Ürün veya hizmetinizin öne çıkan 3 faydası",
        "Sık sorulan 5 soruya kısa yanıtlar",
        "Sektörünüzde doğru bilinen yanlışlar",
        "Bir ürün/hizmetin arka planındaki üretim süreci",
        "Müşteri deneyimini iyileştirmek için yaptıklarımız",
        "Ekibin veya kurucunun markaya bakış açısı",
        "Marka değerlerimizi günlük işimize nasıl yansıtıyoruz?",
        "Takipçiler için faydalı ipuçları ve mini rehber"
    ]
    calendar = [
        {"Gün": "1. Hafta / Pazartesi", "Format": "Carousel", "İçerik": ideas[0]},
        {"Gün": "1. Hafta / Çarşamba", "Format": "Reels", "İçerik": ideas[1]},
        {"Gün": "1. Hafta / Cuma", "Format": "Tek görsel", "İçerik": ideas[2]},
        {"Gün": "2. Hafta / Pazartesi", "Format": "Carousel", "İçerik": ideas[3]},
        {"Gün": "2. Hafta / Çarşamba", "Format": "Reels", "İçerik": ideas[4]},
        {"Gün": "2. Hafta / Cuma", "Format": "Hikâye", "İçerik": ideas[5]},
    ]
    hashtags = [name, sector, "marka", "markastratejisi", "dijitalkimlik", "girişimcilik", "markayönetimi"]
    return {"instagram_bio": bio, "linkedin": linkedin, "ideas": ideas, "calendar": calendar, "hashtags": hashtags}
