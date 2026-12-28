import streamlit as st
import math

st.set_page_config(page_title="Калькулятор рулона ткани", page_icon="🧵", layout="wide")
st.title("🧵 Калькулятор габаритов рулона ткани")
st.caption("Меняйте параметры — расчёт обновляется автоматически.")

# --- Параметры в боковой панели ---
with st.sidebar:
    st.header("Параметры")

    thickness = st.number_input(
        "Толщина ткани, мм",
        min_value=0.01, max_value=10.0, value=1.2, step=0.1, format="%.2f",
        help="Толщина одного слоя ткани в миллиметрах."
    )
    width = st.number_input(
        "Ширина ткани / длина рулона, см",
        min_value=10, max_value=400, value=140, step=1,
        help="Ширина полотна — она же длина рулона после намотки."
    )
    pipe_d = st.number_input(
        "Внешний диаметр трубы, см",
        min_value=0.5, max_value=20.0, value=4.0, step=0.1, format="%.1f",
        help="Внешний диаметр картонной или пластиковой трубы, на которую наматывается ткань."
    )
    pipe_weight = st.number_input(
        "Вес трубы, кг",
        min_value=0.0, max_value=10.0, value=0.5, step=0.05, format="%.2f",
        help="Вес пустой трубы. Для картонной трубы длиной 140 см и диаметром 4 см обычно около 0,4–0,6 кг."
    )

    looseness = st.number_input(
        "Коэффициент рыхлости намотки",
        min_value=1.0, max_value=2.0, value=1.0, step=0.05, format="%.2f",
        help=(
            "Учитывает воздушные зазоры между слоями ткани. "
            "1,0 — идеально плотная намотка; 1,05–1,10 — стандартная; "
            "1,15–1,30 — рыхлая (объёмные, мягкие ткани)."
        )
    )

    st.info(
        "💡 **Коэффициент рыхлости намотки:**\n"
        "- **1,00** — плотная намотка (без зазоров)\n"
        "- **1,05–1,10** — стандартная намотка\n"
        "- **1,15–1,30** — рыхлая (трикотаж, флис, махра, пухлые ткани)\n\n"
        "Чем рыхлее намотка, тем больше диаметр рулона."
    )

    density = st.number_input(
        "Плотность ткани, г/м² (0 — не считать)",
        min_value=0.0, max_value=2000.0, value=0.0, step=10.0, format="%.0f",
        help="Поверхностная плотность ткани. Если 0 — вес ткани не рассчитывается."
    )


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

fabric_weight = (width / 100) * L * density / 1000 if density > 0 else 0.0
total_weight = fabric_weight + pipe_weight

c4, c5 = st.columns(2)
c4.metric("Вес ткани", f"{fabric_weight:.2f} кг" if density > 0 else "—")
c5.metric("Общий вес рулона (с трубой)", f"{total_weight:.2f} кг")

# --- Таблица по разным длинам ---
st.subheader("Таблица по разным длинам отрезов")

lengths = [5, 10, 15, 20, 30, 50, 75, 100, 150, 200]
rows = []
for L2 in lengths:
    D2 = calc_diameter(L2, thickness, pipe_d, looseness)
    fabric_w = (width / 100) * L2 * density / 1000 if density > 0 else 0.0
    total_w = fabric_w + pipe_weight
    rows.append({
        "Длина, м": L2,
        "Диаметр, см": round(D2, 1),
        "Габариты, см": f"{width:.0f} × {D2:.1f} × {D2:.1f}",
        "Объём, м³": round(math.pi * (D2 / 200) ** 2 * (width / 100), 4),
        "Вес ткани, кг": round(fabric_w, 2) if density > 0 else "—",
        "Общий вес, кг": round(total_w, 2),
    })

st.dataframe(rows, use_container_width=True)
