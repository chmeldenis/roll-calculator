import streamlit as st
import math

st.set_page_config(page_title="Калькулятор рулона ткани", page_icon="🧵", layout="wide")
st.title("🧵 Калькулятор габаритов рулона ткани")
st.caption("Меняйте параметры — расчёт обновляется автоматически.")

# --- Параметры в боковой панели ---
with st.sidebar:
    st.header("Параметры")
    thickness = st.number_input("Толщина ткани, мм", 0.01, 10.0, 1.2, 0.1, format="%.2f")
    width = st.number_input("Ширина ткани / длина рулона, см", 10, 400, 140, 1)
    pipe_d = st.number_input("Внешний диаметр трубы, см", 0.5, 20.0, 4.0, 0.1, format="%.1f")
    looseness = st.number_input("Коэффициент рыхлости намотки", 1.0, 2.0, 1.0, 0.05, format="%.2f")
    density = st.number_input("Плотность ткани, г/м² (0 — не считать)", 0.0, 2000.0, 0.0, 10.0, format="%.0f")


def calc_diameter(L, t, pipe_d, loos):
    """Внешний диаметр рулона в см."""
    S = L * 100 * (t / 10) * loos
    R = math.sqrt((pipe_d / 2) ** 2 + S / math.pi)
    return 2 * R


# --- Один рулон ---
st.subheader("Один рулон")
L = st.number_input("Длина отреза, м", 0.1, 5000.0, 50.0, 1.0, format="%.1f")

D = calc_diameter(L, thickness, pipe_d, looseness)

c1, c2, c3 = st.columns(3)
c1.metric("Внешний диаметр", f"{D:.1f} см")
c2.metric("Габариты (Д × Ш × В)", f"{width:.0f} × {D:.1f} × {D:.1f} см")
volume = math.pi * (D / 200) ** 2 * (width / 100)
c3.metric("Объём рулона", f"{volume:.4f} м³")

if density > 0:
    weight = (width / 100) * L * density / 1000
    st.metric("Вес ткани (без трубы)", f"{weight:.2f} кг")

# --- Таблица по разным длинам ---
st.subheader("Таблица по разным длинам отрезов")

lengths = [5, 10, 15, 20, 30, 50, 75, 100, 150, 200]
rows = []
for L2 in lengths:
    D2 = calc_diameter(L2, thickness, pipe_d, looseness)
    rows.append({
        "Длина, м": L2,
        "Диаметр, см": round(D2, 1),
        "Габариты, см": f"{width:.0f} × {D2:.1f} × {D2:.1f}",
        "Объём, м³": round(math.pi * (D2 / 200) ** 2 * (width / 100), 4),
        "Вес, кг": round((width / 100) * L2 * density / 1000, 2) if density > 0 else "—",
    })

st.dataframe(rows, use_container_width=True)