import streamlit as st
from brand_analyzer import analyze_brand
from visual_identity import build_palette, render_palette
from social_media import generate_social_pack
from database import load_brands, save_brand, delete_brand
from report_generator import create_pdf

st.set_page_config(page_title="Brand Identity AI", page_icon="✦", layout="wide")

st.markdown("""
<style>
    .block-container {padding-top: 2rem; max-width: 1250px;}
    .hero {padding: 1.5rem 1.8rem; border-radius: 18px; background: linear-gradient(120deg,#172554,#312e81,#6d28d9); color:white; margin-bottom:1.2rem;}
    .hero h1 {font-size:2.25rem; margin:0;}
    .hero p {opacity:.88; margin:.45rem 0 0 0;}
    div[data-testid="stMetric"] {background:rgba(120,120,140,.08); padding:14px; border-radius:12px;}
    .small-muted {color: #888; font-size:.9rem;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>✦ Brand Identity AI</h1><p>Marka stratejisi, görsel kimlik ve sosyal medya planını tek yerde oluştur.</p></div>', unsafe_allow_html=True)

saved = load_brands()
with st.sidebar:
    st.title("Çalışma alanı")
    page = st.radio("Menü", ["Yeni Marka Oluştur", "Kayıtlı Markalar", "Proje Hakkında"])
    st.divider()
    st.caption("Portföy projesi • Yerel çalışma")
    st.caption("Veriler bu proje klasöründeki data/brands.json dosyasında saklanır.")

if page == "Yeni Marka Oluştur":
    st.subheader("Marka bilgileri")
    with st.form("brand_form"):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Marka adı *", placeholder="Örn. Nova Studio")
            sector = st.selectbox("Sektör", ["Teknoloji", "Eğitim", "Sağlık", "Moda", "Gıda", "Kozmetik", "E-ticaret", "Finans", "Danışmanlık", "Diğer"])
            description = st.text_area("Marka ne sunuyor? *", height=100, placeholder="Ürün veya hizmetinizi kısaca anlatın.")
            audience = st.text_input("Hedef kitle", placeholder="Örn. 20-35 yaş arası genç profesyoneller")
            competitors = st.text_input("Rakip markalar (isteğe bağlı)", placeholder="Virgülle ayırabilirsiniz")
        with c2:
            vision = st.text_area("Vizyon", height=68)
            mission = st.text_area("Misyon", height=68)
            values = st.text_input("Marka değerleri", placeholder="Örn. güven, yenilik, sadelik")
            personality = st.multiselect("Marka karakteri", ["Yenilikçi", "Güvenilir", "Samimi", "Premium", "Minimal", "Enerjik", "Uzman", "Cesur", "Doğal"], default=["Yenilikçi", "Güvenilir"])
            tone = st.selectbox("İletişim dili", ["Profesyonel", "Samimi", "Yenilikçi", "Premium", "Enerjik", "Minimal"])
            preferred = st.selectbox("Tercih edilen renk ailesi", ["Otomatik seç", "Mavi", "Yeşil", "Mor", "Turuncu", "Kırmızı", "Siyah-beyaz"])
        submitted = st.form_submit_button("✦ Marka kimliğini oluştur", use_container_width=True)

    if submitted:
        if not name.strip() or not description.strip():
            st.error("Lütfen marka adı ve marka açıklaması alanlarını doldurun.")
        else:
            brand = {
                "name": name.strip(), "sector": sector, "description": description.strip(),
                "audience": audience.strip(), "competitors": competitors.strip(),
                "vision": vision.strip(), "mission": mission.strip(), "values": values.strip(),
                "personality": personality, "tone": tone, "preferred": preferred
            }
            brand["analysis"] = analyze_brand(brand)
            brand["palette"] = build_palette(brand)
            brand["social"] = generate_social_pack(brand, brand["analysis"])
            st.session_state["current_brand"] = brand
            save_brand(brand)
            st.success("Marka kimliği oluşturuldu ve kaydedildi.")

    brand = st.session_state.get("current_brand")
    if brand:
        st.divider()
        st.subheader(f"✦ {brand['name']} — Marka kimliği")
        a = brand["analysis"]
        tabs = st.tabs(["Marka Stratejisi", "Görsel Kimlik", "Sosyal Medya", "PDF Rapor"])
        with tabs[0]:
            m1, m2, m3 = st.columns(3)
            m1.metric("Sektör", brand["sector"])
            m2.metric("İletişim tonu", brand["tone"])
            m3.metric("Marka karakteri", len(brand["personality"]))
            st.markdown("#### Marka konumlandırması")
            st.write(a["positioning"])
            st.markdown("#### Marka hikâyesi")
            st.write(a["story"])
            st.markdown("#### Hedef kitle")
            st.write(a["audience"])
            st.markdown("#### Marka değerleri")
            st.write(", ".join(a["values"]))
            st.markdown("#### Slogan önerileri")
            for slogan in a["slogans"]:
                st.markdown(f"- **{slogan}**")
            st.markdown("#### Stratejik iletişim önerileri")
            for item in a["communication"]:
                st.markdown(f"- {item}")
            st.info("Rakip alanı kullanıcı tarafından girilen isimleri kaydeder; canlı pazar araştırması yapmaz.")
        with tabs[1]:
            st.markdown("#### Renk paleti")
            render_palette(brand["palette"])
            st.markdown("#### Tipografi önerisi")
            st.write(a["typography"])
            st.markdown("#### Logo konsepti")
            st.write(a["logo_concept"])
            st.markdown("#### Logo kullanım önerileri")
            st.write("Logoyu küçük boyutlarda okunabilir tutun; açık ve koyu zeminler için ayrı varyantlar hazırlayın. Sosyal medya profilinde sade ikon sürümünü kullanın.")
        with tabs[2]:
            s = brand["social"]
            st.markdown("#### Instagram biyografisi")
            st.code(s["instagram_bio"])
            st.markdown("#### LinkedIn şirket açıklaması")
            st.write(s["linkedin"])
            st.markdown("#### İlk 10 içerik fikri")
            for i, idea in enumerate(s["ideas"], 1):
                st.markdown(f"{i}. {idea}")
            st.markdown("#### 2 haftalık içerik planı")
            st.dataframe(s["calendar"], use_container_width=True, hide_index=True)
            st.markdown("#### Hashtag önerileri")
            st.write(" ".join("#" + x.replace(" ", "") for x in s["hashtags"]))
        with tabs[3]:
            st.write("Marka stratejisi, renk paleti, sloganlar ve sosyal medya önerilerini PDF olarak dışa aktarın.")
            pdf_bytes = create_pdf(brand)
            st.download_button("⬇ Marka kimliği PDF raporunu indir", data=pdf_bytes,
                               file_name=f"{brand['name'].replace(' ','_')}_Brand_Identity.pdf",
                               mime="application/pdf", use_container_width=True)

elif page == "Kayıtlı Markalar":
    st.subheader("Kayıtlı marka projeleri")
    brands = load_brands()
    if not brands:
        st.info("Henüz kayıtlı marka yok. Yeni Marka Oluştur bölümünden başlayabilirsiniz.")
    else:
        for i, b in enumerate(brands):
            with st.expander(f"✦ {b.get('name','Adsız marka')} — {b.get('sector','')}"):
                st.write(b.get("description", ""))
                c1, c2 = st.columns(2)
                if c1.button("Bu markayı aç", key=f"open_{i}"):
                    st.session_state["current_brand"] = b
                    st.session_state["page_hint"] = True
                    st.info("Marka yüklendi. Yeni Marka Oluştur sekmesine geçerek ayrıntılarını görüntüleyebilirsiniz.")
                if c2.button("Sil", key=f"del_{i}"):
                    delete_brand(b.get("name"))
                    st.rerun()
else:
    st.subheader("Proje hakkında")
    st.write("Brand Identity AI; marka stratejisi, görsel kimlik ve sosyal medya içerik önerilerini bir araya getiren portföy amaçlı bir Streamlit uygulamasıdır.")
    st.markdown("""
    **Teknik bileşenler**
    - Python ve Streamlit arayüzü
    - Kural tabanlı marka analiz motoru
    - Renk paleti üretimi ve görsel önizleme
    - Sosyal medya içerik paketi
    - PDF rapor dışa aktarma
    - JSON tabanlı yerel kayıt sistemi
    """)
    st.warning("Bu sürüm harici bir LLM veya canlı rakip araştırması kullanmaz. Analizler girilen bilgilere göre kural tabanlı öneriler üretir.")
