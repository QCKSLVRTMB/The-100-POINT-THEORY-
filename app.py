# -*- coding: utf-8 -*-
"""Модель 100 баллов — калькулятор мужской привлекательности (РФ-2024)"""
import json
import streamlit as st
import plotly.graph_objects as go
from data import PARAM_ORDER, PARAMS, BANDS, WEIGHTS, REGIONS
from levels_descriptions import get_level_description, BEHAVIOR_MODELS, WOMEN_CLASSIFICATION, SUCCESS_THRESHOLDS

st.set_page_config(page_title="Модель 100 баллов", page_icon="◆", layout="wide", initial_sidebar_state="collapsed")

# CSS стили (аналогично предыдущей версии)
CSS = """
<style>
/* ... (те же стили) ... */
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# Инициализация состояния
def init_state():
    for p in PARAM_ORDER:
        st.session_state.setdefault(f"sc_{p}", 10)
    st.session_state.setdefault("mode", "long")
    st.session_state.setdefault("region", "moscow")
init_state()

def current_scores():
    return {p: int(st.session_state[f"sc_{p}"]) for p in PARAM_ORDER}

def raw_total(scores):
    return sum(scores.values())

def band_of(total):
    for lo, hi, name, color, advice in BANDS:
        if lo <= total <= hi:
            return name, color, advice
    return BANDS[-1][2], BANDS[-1][3], BANDS[-1][4]

# Hero секция
st.markdown("""
<div class="hero">
  <h1>Модель 100 баллов</h1>
  <p>Калькулятор мужской привлекательности для современной России</p>
  <div class="chips">
    <span class="chip"><b>5</b> параметров × <b>20</b> уровней</span>
    <span class="chip">Минимум для успеха: <b>60</b> баллов</span>
    <span class="chip">Достаточный уровень: <b>80</b> баллов</span>
  </div>
</div>
""", unsafe_allow_html=True)

# Вкладки
tabs = st.tabs(["Калькулятор", "Модели поведения", "Классификация женщин", "Методика"])

# Вкладка 1: Калькулятор
with tabs[0]:
    st.markdown("## Калькулятор")
    
    # Слайдеры для каждого параметра
    cols = st.columns(5)
    for i, p in enumerate(PARAM_ORDER):
        with cols[i]:
            meta = PARAMS[p]
            val = st.slider(meta["short"], 1, 20, st.session_state[f"sc_{p}"], key=f"sc_{p}")
            st.markdown(f"**{meta['name']}: {val}/20**")
    
    scores = current_scores()
    total = raw_total(scores)
    band_name, band_color, advice = band_of(total)
    
    # Общий счёт
    st.markdown(f"### Итоговый счёт: {total}/100")
    st.markdown(f'<span class="band-pill" style="background:{band_color}">{band_name}</span>', unsafe_allow_html=True)
    
    # Описание уровня
    level_desc = get_level_description(total)
    
    with st.container(border=True):
        st.markdown("### Справка по уровню")
        st.markdown(f"**Диапазон:** {level_desc['band']}")
        st.markdown(f"**Доступные женщины:** {level_desc['women_level']}")
        st.markdown(f"**Автомобиль:** {level_desc['car']}")
        st.markdown(f"**Одежда:** {level_desc['clothing']}")
        st.markdown(f"**Стоимость одежды:** {level_desc['clothing_cost']}")
        st.markdown(f"**Аксессуары:** {level_desc['accessories']}")
        st.markdown(f"**Стоимость аксессуаров:** {level_desc['accessories_cost']}")
        st.markdown(f"**Жильё:** {level_desc['housing']}")
        st.markdown(f"**Характерные навыки:** {level_desc['skills']}")
        st.markdown(f"**Доход:** {level_desc['income']}")
        st.markdown(f"**Что улучшить:** {level_desc['improvement']}")
    
    # Пороги успеха
    with st.container(border=True):
        st.markdown("### Пороги успеха (из РМЭС)")
        for key, threshold in SUCCESS_THRESHOLDS.items():
            status = "✓" if total >= threshold["score"] else "✗"
            st.markdown(f"**{status} {threshold['description']}:** {threshold['score']} баллов (по {threshold['per_param']} на параметр) → женщины {threshold['women_access']}")
    
    # Рекомендации по улучшению
    with st.container(border=True):
        st.markdown("### Что улучшить для перехода на следующий уровень")
        weakest = min(scores, key=scores.get)
        st.markdown(f"**Слабое звено:** {PARAMS[weakest]['name']} ({scores[weakest]}/20)")
        st.markdown(f"Рекомендация: поднять {PARAMS[weakest]['name']} до {min(scores[weakest]+2, 20)} баллов")
        
        # Детальные рекомендации по каждому параметру
        for p in PARAM_ORDER:
            if scores[p] < 15:
                st.markdown(f"- **{PARAMS[p]['name']}** ({scores[p]}/20): требуется прокачка")

# Вкладка 2: Модели поведения
with tabs[1]:
    st.markdown("## Модели поведения (из РМЭС)")
    
    for key, model in BEHAVIOR_MODELS.items():
        with st.expander(f"{model['name']} (диапазон {model['score_range']} баллов)"):
            st.markdown(f"**Описание:** {model['description']}")
            st.markdown(f"**Лучше для:** {model['best_for']}")
            st.markdown(f"**Сильные стороны:** {', '.join(model['strengths'])}")
            st.markdown(f"**Слабые стороны:** {', '.join(model['weaknesses'])}")
            
            st.markdown("**Типичные баллы по параметрам:**")
            for p in PARAM_ORDER:
                st.markdown(f"- {PARAMS[p]['name']}: {model['typical_scores'][p]}/20")

# Вкладка 3: Классификация женщин
with tabs[2]:
    st.markdown("## Классификация женщин по РМЭС")
    
    for key, woman in WOMEN_CLASSIFICATION.items():
        with st.container(border=True):
            st.markdown(f"### Уровень {woman['level']}")
            st.markdown(f"**Описание:** {woman['description']}")
            st.markdown(f"**Требования:** {woman['requirements']}")
            st.markdown(f"**Примечание:** {woman['notes']}")
    
    st.markdown("### Ваш текущий уровень доступа")
    total = raw_total(current_scores())
    
    # Определение доступного уровня женщин
    if total < 40:
        accessible = "1-3 (практически недоступны)"
    elif total < 60:
        accessible = "4-5 (доступны легко)"
    elif total < 75:
        accessible = "6-7 (нужны усилия)"
    elif total < 85:
        accessible = "8 (высокий статус)"
    elif total < 95:
        accessible = "9 (элита)"
    else:
        accessible = "10 (практически недоступны)"
    
    st.markdown(f"**При {total} баллах вам доступны женщины уровня:** {accessible}")

# Вкладка 4: Методика
with tabs[3]:
    st.markdown("## Методика")
    
    with st.container(border=True):
        st.markdown("### Правила из РМЭС")
        st.markdown("""
        1. **Минимум для успеха:** 60 баллов (по 12 на параметр)
        2. **Достаточный уровень:** 80+ баллов (по 16 на параметр)
        3. **Отличный уровень:** 90+ баллов (по 18 на параметр)
        
        **Важно:** Все 5 параметров должны быть прокачаны равномерно.
        Слабое звено (параметр ≤ 4) обрушивает весь результат.
        """)
    
    with st.container(border=True):
        st.markdown("### Интерпретация суммы")
        st.markdown("<table><tr><th>Сумма</th><th>Зона</th><th>Что делать</th></tr>"
                    + "".join(f"<tr><td>{lo}–{hi}</td><td style='color:{c};font-weight:800'>{n}</td><td>{a}</td></tr>"
                              for lo, hi, n, c, a in BANDS) + "</table>", unsafe_allow_html=True)
