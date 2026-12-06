import streamlit as st

PALETTES = {
    "Mavi": ["#14213D", "#2563EB", "#60A5FA", "#DBEAFE", "#F8FAFC"],
    "Yeşil": ["#12372A", "#2D6A4F", "#74C69D", "#D8F3DC", "#F7FFF9"],
    "Mor": ["#2E1065", "#6D28D9", "#A78BFA", "#EDE9FE", "#FAF7FF"],
    "Turuncu": ["#7C2D12", "#EA580C", "#FDBA74", "#FFEDD5", "#FFFAF5"],
    "Kırmızı": ["#7F1D1D", "#DC2626", "#FCA5A5", "#FEE2E2", "#FFFAFA"],
    "Siyah-beyaz": ["#111827", "#374151", "#9CA3AF", "#E5E7EB", "#FFFFFF"]
}

def build_palette(brand):
    preferred = brand.get("preferred", "Otomatik seç")
    if preferred == "Otomatik seç":
        sector = brand.get("sector", "")
        preferred = "Mavi" if sector in ["Teknoloji", "Finans"] else "Yeşil" if sector in ["Sağlık", "Gıda"] else "Mor"
    colors = PALETTES.get(preferred, PALETTES["Mavi"])
    return [{"name": n, "hex": c} for n, c in zip(["Ana renk", "İkincil", "Vurgu", "Açık zemin", "Nötr"], colors)]

def render_palette(palette):
    cols = st.columns(len(palette))
    for col, item in zip(cols, palette):
        col.markdown(
            f'<div style="height:90px;background:{item["hex"]};border-radius:12px;border:1px solid #999;"></div>'
            f'<div style="font-size:13px;margin-top:6px"><b>{item["name"]}</b><br>{item["hex"]}</div>',
            unsafe_allow_html=True
        )
