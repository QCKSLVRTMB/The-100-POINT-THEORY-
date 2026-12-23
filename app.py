# -*- coding: utf-8 -*-
"""Модель 100 баллов — калькулятор мужской привлекательности (РФ-2026)."""
import json
import random
from datetime import datetime, timezone

import plotly.graph_objects as go
import streamlit as st

from data import (
    ANCHORS, BANDS, BEHAVIOR_MODELS, GLOSSARY, MAN_DESCRIPTIONS,
    PARAM_ORDER, PARAMS, REGIONS, SEED_PROFILES, SUCCESS_THRESHOLDS,
    WEIGHTS, WOMEN_CLASSIFICATION, fmt_usd, get_man_description, get_usd_rate
)
from quiz import QUIZ_QUESTIONS, calculate_quiz_score, get_age_income_benchmark
from recommendations import get_recommendations

st.set_page_config(
    page_title="Модель 100 баллов",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------------------------------- #
#  CSS
# --------------------------------------------------------------------------- #
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Unbounded:wght@500;700;900&display=swap');
:root{
  --bg:#0B0E14; --surface:#121722; --overlay:#1A2130; --line:#232B3D;
  --text:#F5EFE6; --muted:#8B93A7;
  --red:#FF4D5E; --amber:#FF9F1C; --gold:#F5C542; --green:#2EE6A6;
  --blue:#3D8BFF; --magenta:#FF3D9A; --violet:#B18CFF;
}
html,body,.stApp{background:var(--bg);color:var(--text);font-family:'Manrope',sans-serif;}
#MainMenu,header[data-testid="stHeader"],footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
.block-container{padding-top:0!important;max-width:1240px;padding-bottom:6rem;}
.stApp::before{content:"";position:fixed;inset:0;z-index:-2;background:
  radial-gradient(60% 50% at 12% 8%, rgba(61,139,255,.16), transparent 60%),
  radial-gradient(50% 45% at 88% 12%, rgba(255,61,154,.14), transparent 60%),
  radial-gradient(55% 55% at 70% 90%, rgba(46,230,166,.10), transparent 60%),
  radial-gradient(45% 45% at 20% 85%, rgba(255,159,28,.10), transparent 60%),
  var(--bg);}
.topnav{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:.4rem;
  padding:.7rem 1rem;margin:0 -1rem 1.2rem;backdrop-filter:blur(14px);
  background:rgba(11,14,20,.78);border-bottom:1px solid var(--line);overflow-x:auto;}
.topnav .brand{font-family:'Unbounded';font-weight:900;font-size:1rem;margin-right:.8rem;white-space:nowrap;
  background:linear-gradient(90deg,var(--blue),var(--magenta),var(--gold));
  -webkit-background-clip:text;background-clip:text;color:transparent;}
.topnav button{color:var(--muted);font-weight:700;font-size:.86rem;padding:.45rem .8rem;
  border-radius:10px;white-space:nowrap;transition:.2s;background:none;
  border:1px solid transparent;cursor:pointer;font-family:'Manrope';}
.topnav button:hover{color:var(--text);background:var(--overlay);}
.topnav button.active{color:#0B0E14;background:linear-gradient(90deg,var(--magenta),var(--violet));}
.hero{padding:3.2rem 0 2rem;}
.hero h1{font-family:'Unbounded';font-weight:900;font-size:clamp(2.2rem,5.4vw,4rem);line-height:1.04;margin:0 0 .8rem;
  background:linear-gradient(100deg,var(--text) 10%,var(--blue) 45%,var(--magenta) 70%,var(--gold) 95%);
  -webkit-background-clip:text;background-clip:text;color:transparent;}
.hero p{color:var(--muted);max-width:64ch;font-size:1.02rem;}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.1rem;}
.chip{border:1px solid var(--line);background:var(--surface);border-radius:999px;
  padding:.35rem .8rem;font-size:.8rem;font-weight:700;color:var(--text);}
.chip b{color:var(--magenta);}
[data-testid="stVerticalBlockBorderWrapper"]{background:linear-gradient(160deg,var(--surface),var(--overlay));
  border:1px solid var(--line)!important;border-radius:16px!important;box-shadow:0 10px 30px rgba(0,0,0,.35);}
.stButton>button,.stDownloadButton>button{border-radius:12px;font-weight:800;font-family:'Manrope';
  border:1px solid var(--line);transition:.18s;}
.stButton>button:hover,.stDownloadButton>button:hover{transform:translateY(-2px);filter:brightness(1.1);}
[data-testid="stSlider"] [role="slider"]{background:var(--magenta);}
[data-testid="stTextInput"] input,[data-baseweb="select"]>div{background:var(--overlay)!important;
  border-color:var(--line)!important;color:var(--text)!important;border-radius:10px!important;}
label{color:var(--text)!important;font-weight:700;}
.p-label{display:flex;align-items:center;gap:.55rem;font-weight:800;font-size:1rem;margin:.2rem 0 .1rem;}
.p-dot{width:12px;height:12px;border-radius:4px;box-shadow:0 0 12px currentColor;}
.p-score{margin-left:auto;font-family:'Unbounded';font-weight:700;}
.p-desc{color:var(--muted);font-size:.86rem;line-height:1.45;border-left:3px solid var(--line);
  padding-left:.7rem;margin:.3rem 0 .6rem;}
.big-total{font-family:'Unbounded';font-weight:900;font-size:clamp(3rem,7vw,4.6rem);line-height:1;
  background:linear-gradient(90deg,var(--green),var(--blue));
  -webkit-background-clip:text;background-clip:text;color:transparent;}
.band-pill{display:inline-block;border-radius:999px;padding:.4rem 1rem;font-weight:800;font-size:.9rem;color:#0B0E14;}
.warn{border:1px solid rgba(255,77,94,.5);background:rgba(255,77,94,.12);color:#FFB3BB;
  border-radius:12px;padding:.7rem 1rem;font-weight:700;margin:.4rem 0;}
.note{color:var(--muted);font-size:.85rem;}
h2,h3{font-family:'Unbounded';}
h2{font-size:1.5rem;margin:2.4rem 0 .8rem;}
table{border-collapse:collapse;width:100%;font-size:.88rem;}
th,td{border:1px solid var(--line);padding:.5rem .7rem;text-align:left;}
th{background:var(--overlay);font-family:'Unbounded';font-size:.78rem;}
[data-testid="stExpander"]{background:var(--surface);border:1px solid var(--line);border-radius:14px;}
[data-testid="stExpander"] summary{font-weight:800;}
hr{border-color:var(--line);}
.usd-rate{font-size:.8rem;color:var(--muted);margin-top:.5rem;}
.progress-bar{background:var(--surface);border-radius:8px;height:8px;margin:4px 0;overflow:hidden;}
.progress-fill{height:100%;background:linear-gradient(90deg,var(--green),var(--blue));border-radius:8px;transition:width .3s;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# --------------------------------------------------------------------------- #
#  STATE
# --------------------------------------------------------------------------- #
def init_state():
    st.session_state.setdefault("mode", "long")
    st.session_state.setdefault("region", "moscow")
    st.session_state.setdefault("veto_on", True)
    st.session_state.setdefault("weakest_on", True)
    st.session_state.setdefault("active_page", "calculator")
    st.session_state.setdefault("quiz_answers", {p: [None] * 10 for p in PARAM_ORDER})
    st.session_state.setdefault("quiz_scores", {p: 10 for p in PARAM_ORDER})
    st.session_state.setdefault("age", 28)
    st.session_state.setdefault("income", 150000)
    st.session_state.setdefault("quiz_region", "moscow")
    # Инициализация значений слайдеров ТОЛЬКО если их нет
    for p in PARAM_ORDER:
        key = f"sc_{p}"
        if key not in st.session_state:
            st.session_state[key] = 10
init_state()

def current_scores():
    scores = {}
    for p in PARAM_ORDER:
        key = f"sc_{p}"
        scores[p] = int(st.session_state.get(key, 10))
    return scores

def raw_total(scores):
    return sum(scores.values())

def band_of(total):
    for lo, hi, name, color, advice in BANDS:
        if lo <= total <= hi:
            return name, color, advice
    return BANDS[-1][2], BANDS[-1][3], BANDS[-1][4]

def apply_rules(scores):
    raw = raw_total(scores)
    weakest = min(scores, key=scores.get)
    veto_params = [p for p in PARAM_ORDER if scores[p] <= 4]
    final = raw
    if st.session_state.weakest_on:
        final = min(final, scores[weakest] * 5)
    if st.session_state.veto_on and veto_params:
        final = min(final, 20)
    w = WEIGHTS[st.session_state.mode]["w"]
    weighted = sum(scores[p] * w[p] for p in PARAM_ORDER) / sum(w.values()) * 5
    wfinal = weighted
    if st.session_state.weakest_on:
        wfinal = min(wfinal, scores[weakest] * 5)
    if st.session_state.veto_on and veto_params:
        wfinal = min(wfinal, 20)
    return raw, final, wfinal, veto_params, weakest

# --------------------------------------------------------------------------- #
#  CALLBACKS — ИСПРАВЛЕНО для Streamlit 1.69.0
# --------------------------------------------------------------------------- #
def reset_scores():
    for p in PARAM_ORDER:
        key = f"sc_{p}"
        if key in st.session_state:
            del st.session_state[key]
        st.session_state[key] = 10
    st.toast("Оценка сброшена к медиане")
    st.rerun()

def random_scores():
    for p in PARAM_ORDER:
        key = f"sc_{p}"
        if key in st.session_state:
            del st.session_state[key]
        st.session_state[key] = random.randint(1, 20)
    st.toast("Сгенерирован случайный профиль")
    st.rerun()

def apply_all_quiz_results():
    """Применить все результаты теста к калькулятору."""
    for p in PARAM_ORDER:
        key = f"sc_{p}"
        if key in st.session_state:
            del st.session_state[key]
        st.session_state[key] = st.session_state.quiz_scores[p]
    st.toast("Результаты теста применены к калькулятору!")
    st.session_state.active_page = "calculator"
    st.rerun()

def apply_single_quiz_score(param_key):
    """Применить балл одного параметра из теста."""
    key = f"sc_{param_key}"
    if key in st.session_state:
        del st.session_state[key]
    st.session_state[key] = st.session_state.quiz_scores[param_key]
    st.toast(f"{PARAMS[param_key]['name']} = {st.session_state.quiz_scores[param_key]}")
    st.rerun()

# --------------------------------------------------------------------------- #
#  CHARTS
# --------------------------------------------------------------------------- #
def hex_rgba(hexstr, a):
    h = hexstr.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{a})"

def radar(scores_list, names_list, colors_list):
    theta = [PARAMS[p]["short"] for p in PARAM_ORDER]
    closed = theta + [theta[0]]
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=[10] * 6, theta=closed, mode="lines",
        line=dict(color="rgba(139,147,167,.5)", dash="dot", width=1), name="Медиана"))
    for scores, name, color in zip(scores_list, names_list, colors_list):
        vals = [scores[p] for p in PARAM_ORDER]
        fig.add_trace(go.Scatterpolar(
            r=vals + [vals[0]], theta=closed, fill="toself",
            fillcolor=hex_rgba(color, .16),
            line=dict(color=color, width=2.5), name=name))
    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(range=[0, 20], tickfont=dict(color="#8B93A7"),
                            gridcolor="rgba(245,239,230,.08)"),
            angularaxis=dict(gridcolor="rgba(245,239,230,.08)",
                             tickfont=dict(color="#F5EFE6", size=12))),
        showlegend=True,
        legend=dict(font=dict(color="#F5EFE6"), orientation="h", y=-0.08),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=50, r=50, t=20, b=20),
        height=380, font=dict(family="Manrope"))
    return fig

def breakdown(scores):
    fig = go.Figure(go.Bar(
        x=[scores[p] for p in PARAM_ORDER],
        y=[PARAMS[p]["short"] for p in PARAM_ORDER],
        orientation="h",
        marker_color=[PARAMS[p]["color"] for p in PARAM_ORDER],
        text=[scores[p] for p in PARAM_ORDER],
        textposition="outside",
        textfont=dict(color="#F5EFE6")))
    fig.update_layout(
        xaxis=dict(range=[0, 21], gridcolor="rgba(245,239,230,.08)",
                   tickfont=dict(color="#8B93A7")),
        yaxis=dict(tickfont=dict(color="#F5EFE6")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=30, t=10, b=10),
        height=280, font=dict(family="Manrope"))
    return fig

PLOT_CFG = dict(displayModeBar=False)

# --------------------------------------------------------------------------- #
#  NAVIGATION
# --------------------------------------------------------------------------- #
PAGES = [
    ("calculator", "🧮 Калькулятор"),
    ("quiz", "📝 Глобальный тест"),
    ("recommendations", "💡 Рекомендации"),
    ("models", "🎭 Модели"),
    ("women", "👩 Женщины"),
    ("method", "📚 Методика"),
]

def render_nav():
    cols = st.columns(len(PAGES))
    for i, (key, label) in enumerate(PAGES):
        with cols[i]:
            if st.button(label, key=f"nav_{key}", width='stretch'):
                st.session_state.active_page = key
                st.rerun()

# --------------------------------------------------------------------------- #
#  PAGE: CALCULATOR
# --------------------------------------------------------------------------- #
def page_calculator():
    st.markdown(
        '<div class="hero"><h1>🧮 Калькулятор</h1>'
        '<p>Оцени каждый параметр. Бегунок сразу под вкладкой.</p></div>',
        unsafe_allow_html=True)
    rate = get_usd_rate()
    st.markdown(
        f'<div class="usd-rate">💱 Курс USD/RUB: <b>{rate:.2f} ₽</b> '
        f'(обновляется каждый час)</div>',
        unsafe_allow_html=True)

    tabs = st.tabs([f"{PARAMS[p]['icon']} {PARAMS[p]['name']}" for p in PARAM_ORDER])

    for tab, param_key in zip(tabs, PARAM_ORDER):
        with tab:
            meta = PARAMS[param_key]
            slider_key = f"sc_{param_key}"
            
            # ИСПРАВЛЕНО: не передаем value, только key
            current_score = st.session_state[slider_key]
            
            st.markdown(f"### {meta['icon']} {meta['name']}")
            st.markdown(f'<div class="note">{meta["focus"]}</div>', unsafe_allow_html=True)

            new_score = st.slider(
                f"Уровень {meta['name']}", 1, 20,
                key=slider_key,
                label_visibility="collapsed"
            )

            st.markdown(
                f'<div class="p-label">'
                f'<span class="p-dot" style="color:{meta["color"]};background:{meta["color"]}"></span>'
                f'Текущий уровень: '
                f'<span class="p-score" style="color:{meta["color"]}">{new_score}/20</span></div>',
                unsafe_allow_html=True)

            current_level = meta["levels"][new_score - 1]
            st.markdown(
                f'<div class="p-desc" style="border-color:{meta["color"]}">'
                f'<b>📋 Описание:</b> {current_level["desc"]}</div>',
                unsafe_allow_html=True)
            st.markdown(
                f'<div class="p-desc" style="border-color:{meta["color"]}">'
                f'<b>🎯 Действия:</b> {current_level["action"]}</div>',
                unsafe_allow_html=True)
            st.markdown(
                f'<div class="p-desc" style="border-color:{meta["color"]}">'
                f'<b>💰 Стоимость:</b> {fmt_usd(current_level["cost_usd"])}</div>',
                unsafe_allow_html=True)

            st.markdown("#### 📊 Детальные подпараметры")
            table_html = "<table><tr><th>Параметр</th><th>Состояние</th></tr>"
            for sp in meta["subparams"]:
                table_html += (
                    f"<tr><td style='color:{meta['color']};font-weight:700'>{sp}</td>"
                    f"<td>{current_level['details'].get(sp, '—')}</td></tr>")
            table_html += "</table>"
            st.markdown(table_html, unsafe_allow_html=True)

            if new_score > current_score:
                st.markdown(f"### 🚀 Прокачка с {current_score} до {new_score}")
                for level_num in range(current_score, new_score):
                    level = meta["levels"][level_num]
                    st.markdown(
                        f'<div class="p-desc" style="border-color:{meta["color"]}">'
                        f'<b>Уровень {level_num + 1}:</b> {level["action"]}</div>',
                        unsafe_allow_html=True)
                st.markdown(
                    '<div class="note">💡 Следуй действиям для каждого уровня.</div>',
                    unsafe_allow_html=True)
            elif new_score < current_score:
                st.markdown(f"### ⚠️ Снижение с {current_score} до {new_score}")
                st.markdown(
                    '<div class="note">Вы снизили уровень. Это может быть временно.</div>',
                    unsafe_allow_html=True)

    # =========================================================================
    #  ИТОГОВЫЙ БЛОК
    # =========================================================================
    st.markdown("---")
    st.markdown("## 📊 Итоговый результат")

    scores = current_scores()
    raw, final, wfinal, veto_params, weakest = apply_rules(scores)
    band_name, band_color, advice = band_of(final)

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(f'<div class="big-total">{final}</div>', unsafe_allow_html=True)
        st.markdown(
            f'<span class="band-pill" style="background:{band_color}">{band_name}</span>',
            unsafe_allow_html=True)
        st.markdown(
            f'<div class="note">Сумма: <b>{raw}</b> · '
            f'Взвешенный: <b>{wfinal:.0f}</b></div>',
            unsafe_allow_html=True)
    with col2:
        st.plotly_chart(
            radar([scores], ["Оценка"], ["#FF3D9A"]),
            width='stretch', config=PLOT_CFG)

    if veto_params and st.session_state.veto_on:
        names = ", ".join(PARAMS[p]["name"] for p in veto_params)
        st.markdown(
            f'<div class="warn">⛔ Вето: {names} ≤ 4. Итог обрушен до {final}.</div>',
            unsafe_allow_html=True)
    if st.session_state.weakest_on:
        st.markdown(
            f'<div class="warn" style="border-color:rgba(255,159,28,.5);'
            f'background:rgba(255,159,28,.1);color:#FFD9A0">'
            f'Слабое звено: {PARAMS[weakest]["name"]} ({scores[weakest]}). '
            f'Потолок = {scores[weakest] * 5}.</div>',
            unsafe_allow_html=True)

    man_desc = get_man_description(final)
    with st.container(border=True):
        st.markdown(f"### 🎩 Полное описание ({final} баллов)")
        st.markdown(f"**Тип:** {man_desc['title']}")
        st.markdown(f"**Автомобиль:** {man_desc['car']}")
        st.markdown(f"**Жильё:** {man_desc['housing']}")
        st.markdown(f"**Одежда:** {man_desc['clothing']}")
        st.markdown(f"**Аксессуары:** {man_desc['accessories']}")
        st.markdown(f"**Образ жизни:** {man_desc['lifestyle']}")
        st.markdown(f"**Доступные женщины:** {man_desc['women']}")
        st.markdown(f"**Восприятие мужчинами:** {man_desc['men_perception']}")
        st.markdown(f"**Что улучшить:** {man_desc['improvement']}")

    with st.container(border=True):
        st.markdown("### 🎯 Пороги успеха (РМЭС)")
        for key, threshold in SUCCESS_THRESHOLDS.items():
            status = "✅" if final >= threshold["score"] else "❌"
            st.markdown(
                f"**{status} {threshold['label']}:** {threshold['score']} баллов "
                f"(по {threshold['per_param']}) → женщины {threshold['women']}")

    with st.container(border=True):
        st.markdown("### 🔧 Что улучшить")
        weakest = min(scores, key=scores.get)
        st.markdown(f"**Слабое звено:** {PARAMS[weakest]['name']} ({scores[weakest]}/20)")
        for p in PARAM_ORDER:
            if scores[p] < 15:
                st.markdown(f"- **{PARAMS[p]['name']}** ({scores[p]}/20): требуется прокачка")

    with st.container(border=True):
        st.markdown("### ⚙️ Контекст")
        st.selectbox(
            "Цель", list(WEIGHTS.keys()),
            format_func=lambda k: WEIGHTS[k]["label"], key="mode")
        st.selectbox(
            "Регион", list(REGIONS.keys()),
            format_func=lambda k: REGIONS[k]["label"], key="region")
        st.toggle("Вето-фильтр", key="veto_on")
        st.toggle("Правило слабого звена", key="weakest_on")
        c1, c2 = st.columns(2)
        if c1.button("Сбросить", width='stretch', on_click=reset_scores):
            pass
        if c2.button("Случайный", width='stretch', on_click=random_scores):
            pass

    st.markdown("### ℹ️ Справочные материалы")
    for key, item in GLOSSARY.items():
        with st.expander(f"{item['title']}", expanded=False):
            st.markdown(f'<div class="note">{item["text"]}</div>', unsafe_allow_html=True)

# --------------------------------------------------------------------------- #
#  PAGE: QUIZ
# --------------------------------------------------------------------------- #
def page_quiz():
    st.markdown(
        '<div class="hero"><h1>📝 Глобальный тест</h1>'
        '<p>50 вопросов для объективной оценки (по 10 на параметр).</p></div>',
        unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        region = st.selectbox(
            "Регион", ["moscow", "rf"],
            format_func=lambda x: "Москва" if x == "moscow" else "Регионы РФ",
            key="quiz_region")
    with col2:
        age = st.number_input("Возраст", 18, 70, st.session_state.age, key="quiz_age")
        st.session_state.age = age
    with col3:
        income = st.number_input(
            "Доход (₽/мес)", 0, 10000000, st.session_state.income,
            step=10000, key="quiz_income")
        st.session_state.income = income

    benchmark = get_age_income_benchmark(region, age)
    st.markdown(
        f'<div class="note">💰 Бенчмарк ({age} лет, {benchmark["desc"]}): '
        f'{benchmark["min"]:,} – {benchmark["max"]:,} ₽ '
        f'(медиана: {benchmark["median"]:,} ₽)</div>',
        unsafe_allow_html=True)

    # Кнопка применения всех результатов
    st.markdown("---")
    if st.button("🎯 Применить все результаты теста к калькулятору", width='stretch', on_click=apply_all_quiz_results):
        pass

    tabs = st.tabs([f"{PARAMS[p]['icon']} {PARAMS[p]['name']}" for p in PARAM_ORDER]
                   + ["📊 Результаты"])

    for tab, param_key in zip(tabs[:5], PARAM_ORDER):
        with tab:
            meta = PARAMS[param_key]
            st.markdown(f"### {meta['icon']} {meta['name']}")
            st.markdown(f'<div class="note">{meta["focus"]}</div>', unsafe_allow_html=True)
            questions = QUIZ_QUESTIONS[param_key]
            answers = st.session_state.quiz_answers[param_key]

            # Прогресс-бар
            answered = sum(1 for a in answers if a is not None)
            st.markdown(f"**Прогресс:** {answered}/{len(questions)}")
            st.markdown(f'<div class="progress-bar"><div class="progress-fill" style="width:{answered/len(questions)*100}%"></div></div>', unsafe_allow_html=True)

            for i, q in enumerate(questions):
                st.markdown(f"**{i + 1}. {q['q']}**")
                selected = st.radio(
                    "Выберите:", range(len(q['a'])),
                    format_func=lambda x: f"{q['a'][x]['t']} ({q['a'][x]['s']} б.)",
                    key=f"quiz_{param_key}_{i}",
                    index=answers[i] if answers[i] is not None else 0,
                    horizontal=True)
                answers[i] = selected

            scores = [q['a'][a]['s'] for a, q in zip(answers, questions) if a is not None]
            if scores:
                quiz_score = calculate_quiz_score(scores)
                st.session_state.quiz_scores[param_key] = quiz_score
                st.markdown(f"### Текущий балл: {quiz_score}/20")
                # ИСПРАВЛЕНО: используем callback с rerun
                if st.button(
                        f"Применить {PARAMS[param_key]['name']} ({quiz_score})",
                        key=f"apply_{param_key}",
                        on_click=apply_single_quiz_score,
                        args=(param_key,)):
                    pass

    with tabs[5]:
        st.markdown("### 📊 Результаты теста")
        total_quiz = sum(st.session_state.quiz_scores.values())
        st.markdown(f'<div class="big-total">{total_quiz}</div>', unsafe_allow_html=True)
        
        # Разбивка по параметрам с прогресс-барами
        for p in PARAM_ORDER:
            score = st.session_state.quiz_scores[p]
            st.markdown(f"**{PARAMS[p]['icon']} {PARAMS[p]['name']}:** {score}/20")
            st.markdown(f'<div class="progress-bar"><div class="progress-fill" style="width:{score/20*100}%;background:{PARAMS[p]["color"]}"></div></div>', unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### Сравнение с основной оценкой")
        main_scores = current_scores()
        st.markdown(
            "<table><tr><th>Параметр</th><th>Основная</th>"
            "<th>Тест</th><th>Разница</th></tr>")
        for p in PARAM_ORDER:
            diff = st.session_state.quiz_scores[p] - main_scores[p]
            color = "#2EE6A6" if diff >= 0 else "#FF4D5E"
            st.markdown(
                f"<tr><td>{PARAMS[p]['name']}</td>"
                f"<td>{main_scores[p]}</td>"
                f"<td>{st.session_state.quiz_scores[p]}</td>"
                f"<td style='color:{color}'>{diff:+d}</td></tr>")
        st.markdown("</table>", unsafe_allow_html=True)

        # Кнопка применения всех результатов
        st.markdown("---")
        if st.button("🎯 Применить все результаты к калькулятору", width='stretch', on_click=apply_all_quiz_results):
            pass

# --------------------------------------------------------------------------- #
#  PAGE: RECOMMENDATIONS
# --------------------------------------------------------------------------- #
def page_recommendations():
    st.markdown(
        '<div class="hero"><h1>💡 Рекомендации</h1>'
        '<p>Персональный план прокачки.</p></div>',
        unsafe_allow_html=True)

    scores = current_scores()
    total = sum(scores.values())

    with st.container(border=True):
        st.markdown("### 📋 Общий план")
        st.markdown(f"**Текущий уровень:** {total}/100")
        band_name, band_color, _ = band_of(total)
        st.markdown(
            f'<span class="band-pill" style="background:{band_color}">{band_name}</span>',
            unsafe_allow_html=True)

    for p in PARAM_ORDER:
        meta = PARAMS[p]
        score = scores[p]
        rec = get_recommendations(p, score)
        with st.container(border=True):
            st.markdown(f"### {meta['icon']} {meta['name']} ({score}/20)")
            st.markdown(f"**{rec['title']}**")
            st.markdown("**Действия:**")
            for action in rec['actions']:
                st.markdown(f"- {action}")
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"**Бюджет:** {rec['budget']}")
            with c2:
                st.markdown(f"**Срок:** {rec['timeline']}")
            with c3:
                st.markdown(f"**Приоритет:** {rec['priority']}")

    with st.container(border=True):
        st.markdown("### 🎯 Приоритеты")
        sorted_params = sorted(scores.items(), key=lambda x: x[1])
        st.markdown("Начните с самых слабых:")
        for i, (p, score) in enumerate(sorted_params[:3], 1):
            st.markdown(
                f"{i}. **{PARAMS[p]['name']}** ({score}/20) — "
                f"{get_recommendations(p, score)['title']}")

    with st.container(border=True):
        st.markdown("### 📊 Сравнение с бенчмарками")
        region = st.session_state.get("region", "moscow")
        age = st.session_state.get("age", 28)
        income = st.session_state.get("income", 150000)
        benchmark = get_age_income_benchmark(region, age)
        st.markdown(f"**Ваш возраст:** {age} лет")
        st.markdown(f"**Ваш регион:** {'Москва' if region == 'moscow' else 'Регионы РФ'}")
        st.markdown(f"**Ваш доход:** {income:,} ₽")
        st.markdown(f"**Бенчмарк для вашего возраста:** {benchmark['min']:,} – {benchmark['max']:,} ₽")
        if income < benchmark["min"]:
            st.markdown("⚠️ Ваш доход ниже минимального бенчмарка. Рекомендуется прокачать параметр **Статус**.")
        elif income > benchmark["max"]:
            st.markdown("✅ Ваш доход выше максимального бенчмарка. Отличный результат!")
        else:
            st.markdown("✓ Ваш доход в пределах нормы для вашего возраста.")

# --------------------------------------------------------------------------- #
#  PAGE: MODELS
# --------------------------------------------------------------------------- #
def page_models():
    st.markdown(
        '<div class="hero"><h1>🎭 Модели поведения</h1>'
        '<p>Модели из РМЭС (гл. 22).</p></div>',
        unsafe_allow_html=True)

    for key, model in BEHAVIOR_MODELS.items():
        with st.expander(f"{model['name']} ({model['score_range']} баллов)"):
            st.markdown(f"**Описание:** {model['desc']}")
            st.markdown(f"**Лучше для:** {model['best_for']}")
            st.markdown(f"**Сильные стороны:** {', '.join(model['strengths'])}")
            st.markdown(f"**Слабые стороны:** {', '.join(model['weaknesses'])}")
            st.markdown("**Типичные баллы:**")
            for p in PARAM_ORDER:
                st.markdown(f"- {PARAMS[p]['name']}: {model['typical'][p]}/20")

# --------------------------------------------------------------------------- #
#  PAGE: WOMEN
# --------------------------------------------------------------------------- #
def page_women():
    st.markdown(
        '<div class="hero"><h1>👩 Классификация женщин</h1>'
        '<p>По РМЭС.</p></div>',
        unsafe_allow_html=True)

    for key, woman in WOMEN_CLASSIFICATION.items():
        with st.container(border=True):
            st.markdown(f"### Уровень {woman['level']}")
            st.markdown(f"**Описание:** {woman['desc']}")
            st.markdown(f"**Требования:** {woman['req']}")
            st.markdown(f"**Примечание:** {woman['note']}")

    st.markdown("### Ваш текущий уровень доступа")
    scores = current_scores()
    _, final, _, _, _ = apply_rules(scores)
    if final < 40:
        acc = "1–3"
    elif final < 60:
        acc = "4–5"
    elif final < 75:
        acc = "6–7"
    elif final < 85:
        acc = "8"
    elif final < 95:
        acc = "9"
    else:
        acc = "10"
    st.markdown(f"**При {final} баллах доступны женщины уровня:** {acc}")

# --------------------------------------------------------------------------- #
#  PAGE: METHOD
# --------------------------------------------------------------------------- #
def page_method():
    st.markdown(
        '<div class="hero"><h1>📚 Методика</h1>'
        '<p>Правила, якоря, веса.</p></div>',
        unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### Якоря шкалы")
        st.markdown(
            " ".join(
                f'<span class="chip" style="border-color:{c}66;color:{c}">'
                f'{lo}–{hi} · {name}</span> '
                for lo, hi, name, c in ANCHORS),
            unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### Интерпретация суммы")
        st.markdown(
            "<table><tr><th>Сумма</th><th>Зона</th><th>Что делать</th></tr>"
            + "".join(
                f"<tr><td>{lo}–{hi}</td>"
                f"<td style='color:{c};font-weight:800'>{n}</td>"
                f"<td>{a}</td></tr>"
                for lo, hi, n, c, a in BANDS)
            + "</table>",
            unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### Вето и потолки")
        for p in PARAM_ORDER:
            st.markdown(
                f'<div class="p-desc" style="border-color:{PARAMS[p]["color"]}">'
                f'<b style="color:{PARAMS[p]["color"]}">{PARAMS[p]["name"]}:</b> '
                f'{PARAMS[p]["veto"]}</div>',
                unsafe_allow_html=True)

    st.markdown("### Полная шкала: 100 уровней")
    for p in PARAM_ORDER:
        meta = PARAMS[p]
        with st.expander(f"{meta['icon']} {meta['name']} — 20 уровней"):
            for i, lvl in enumerate(meta["levels"], 1):
                st.markdown(
                    f'<div class="p-desc" style="border-color:{meta["color"]}">'
                    f'<b style="color:{meta["color"]}">{i}</b> — {lvl["desc"]}</div>',
                    unsafe_allow_html=True)
                st.markdown(
                    f'<div class="p-desc" style="border-color:{meta["color"]}">'
                    f'<b>Действия:</b> {lvl["action"]}</div>',
                    unsafe_allow_html=True)
                st.markdown(
                    f'<div class="p-desc" style="border-color:{meta["color"]}">'
                    f'<b>Стоимость:</b> {fmt_usd(lvl["cost_usd"])}</div>',
                    unsafe_allow_html=True)

    st.markdown(
        '<hr><div class="note">Модель 100 баллов · калибровка РФ-2026 · '
        'оценка субъективна и служит инструментом саморазвития, а не диагнозом.</div>',
        unsafe_allow_html=True)

# --------------------------------------------------------------------------- #
#  MAIN
# --------------------------------------------------------------------------- #
render_nav()

if st.session_state.active_page == "calculator":
    page_calculator()
elif st.session_state.active_page == "quiz":
    page_quiz()
elif st.session_state.active_page == "recommendations":
    page_recommendations()
elif st.session_state.active_page == "models":
    page_models()
elif st.session_state.active_page == "women":
    page_women()
elif st.session_state.active_page == "method":
    page_method()
