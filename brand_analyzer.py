def analyze_brand(brand):
    name = brand.get("name", "Marka")
    sector = brand.get("sector", "Diğer")
    desc = brand.get("description", "")
    audience = brand.get("audience") or "Markanın ürün veya hizmetine ihtiyaç duyan ilgili kullanıcılar"
    personality = brand.get("personality") or ["Güvenilir", "Yenilikçi"]
    values = [x.strip() for x in (brand.get("values") or "güven, kalite, yenilik").split(",") if x.strip()]
    tone = brand.get("tone", "Profesyonel")
    vision = brand.get("vision") or f"{sector} alanında tercih edilen ve güven duyulan markalardan biri olmak."
    mission = brand.get("mission") or f"{audience} için erişilebilir, faydalı ve tutarlı çözümler sunmak."
    slogans = [
        f"{name}: Fikrin, güçlü bir markaya dönüşsün.",
        f"Geleceğe {name} ile iz bırak.",
        "Değer katan fikirler. Güven veren deneyimler."
    ]
    story = (f"{name}, {sector.lower()} alanında {desc.rstrip('.')} amacıyla yola çıkan bir markadır. "
             f"{', '.join(personality).lower()} bir karakterle hedef kitlesine tutarlı bir deneyim sunmayı hedefler. "
             f"Markanın yaklaşımı; {', '.join(values)} değerleri etrafında şekillenir.")
    positioning = (f"{name}, {sector} sektöründe {audience.lower()} kitlesine yönelik; "
                    f"{', '.join(personality).lower()} marka karakteriyle ayrışmayı hedefleyen bir markadır. "
                    f"İletişimde {tone.lower()} bir dil kullanarak sunduğu faydayı açık ve tutarlı biçimde anlatmalıdır.")
    communication = [
        f"Her içerikte {brand.get('mission') or 'müşteriye sağlanan temel faydayı'} kısa ve anlaşılır biçimde vurgulayın.",
        f"{tone} iletişim tonunu web sitesi, sosyal medya ve müşteri destek kanallarında tutarlı kullanın.",
        "Ürün özelliklerinden önce müşterinin hangi sorununu çözdüğünüzü anlatın.",
        "Müşteri deneyimi, uzmanlık ve gerçek kullanım örnekleriyle güven oluşturun."
    ]
    return {
        "positioning": positioning,
        "story": story,
        "audience": audience,
        "values": values,
        "vision": vision,
        "mission": mission,
        "slogans": slogans,
        "communication": communication,
        "typography": "Başlıklarda modern ve güçlü bir sans-serif; uzun metinlerde yüksek okunabilirliğe sahip sade bir sans-serif tercih edin. Örnekler: Montserrat + Inter veya Poppins + Open Sans.",
        "logo_concept": f"{name} için {sector.lower()} sektörünü çağrıştıran sade bir sembol ile kolay okunur bir kelime işaretinin birlikte kullanıldığı, dijital ortamlarda ölçeklenebilir bir logo yaklaşımı önerilir."
    }
