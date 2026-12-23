# -*- coding: utf-8 -*-
"""Модель 100 баллов — калькулятор мужской привлекательности (РФ-2026)."""
import json
import random
import uuid
from datetime import datetime, timezone

import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

from data import ANCHORS, BANDS, PARAM_ORDER, PARAMS, REGIONS, SEED_PROFILES, WEIGHTS
from levels_descriptions import (BEHAVIOR_MODELS, SUCCESS_THRESHOLDS,
                                 WOMEN_CLASSIFICATION, get_level_description)

st.set_page_config(page_title="Модель 100 баллов", page_icon="◆", layout="wide",
                   initial_sidebar_state="collapsed")

# --------------------------------------------------------------------------- #
#  CSS
# --------------------------------------------------------------------------- #
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Unbounded:wght@500;700;900&display=swap');
:root{
  --bg:#0B0E14; --surface:#121722; --overlay:#1A2130; --line:#232B3D;
  --text:#F5EFE6; --muted:#8B93A7;
  --red:#FF4D5E; --amber:#FF9F1C; --gold:#F5C542; --green:#2EE6A6; --blue:#3D8BFF; --magenta:#FF3D9A; --violet:#B18CFF;
}
html,body,.stApp{background:var(--bg);color:var(--text);font-family:'Manrope',sans-serif;}
#MainMenu,header[data-testid="stHeader"],footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
.block-container{padding-top:0!important;max-width:1240px;padding-bottom:6rem;}
.stApp::before{content:"";position:fixed;inset:0;z-index:-2;background:
  radial-gradient(60% 50% at 12% 8%, rgba(61,139,255,.16), transparent 60%),
  radial-gradient(50% 45% at 88% 12%, rgba(255,61,154,.14), transparent 60%),
  radial-gradient(55% 55% at 70% 90%, rgba(46,230,166,.10), transparent 60%),
  radial-gradient(45% 45% at 20% 85%, rgba(255,159,28,.10), transparent 60%),
  var(--bg);animation:drift 26s ease-in-out infinite alternate;}
@keyframes drift{0%{transform:translate3d(0,0,0) scale(1)}100%{transform:translate3d(0,-2%,0) scale(1.05)}}
.topnav{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:.4rem;
  padding:.7rem 1rem;margin:0 -1rem 1.2rem;backdrop-filter:blur(14px);
  background:rgba(11,14,20,.78);border-bottom:1px solid var(--line);overflow-x:auto;}
.topnav .brand{font-family:'Unbounded';font-weight:900;font-size:1rem;margin-right:.8rem;white-space:nowrap;
  background:linear-gradient(90deg,var(--blue),var(--magenta),var(--gold));-webkit-background-clip:text;background-clip:text;color:transparent;}
.topnav a{color:var(--muted);text-decoration:none;font-weight:700;font-size:.86rem;padding:.45rem .8rem;border-radius:10px;white-space:nowrap;transition:.2s;}
.topnav a:hover{color:var(--text);background:var(--overlay);}
.topnav a.active{color:#0B0E14;background:linear-gradient(90deg,var(--magenta),var(--violet));}
.sec-anchor{scroll-margin-top:84px;}
.hero{padding:3.2rem 0 2rem;animation:fadeUp .7s ease both;}
.hero h1{font-family:'Unbounded';font-weight:900;font-size:clamp(2.2rem,5.4vw,4rem);line-height:1.04;margin:0 0 .8rem;
  background:linear-gradient(100deg,var(--text) 10%,var(--blue) 45%,var(--magenta) 70%,var(--gold) 95%);-webkit-background-clip:text;background-clip:text;color:transparent;}
.hero p{color:var(--muted);max-width:64ch;font-size:1.02rem;}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.1rem;}
.chip{border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:.35rem .8rem;font-size:.8rem;font-weight:700;color:var(--text);}
.chip b{color:var(--magenta);}
@keyframes fadeUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
[data-testid="stVerticalBlockBorderWrapper"]{background:linear-gradient(160deg,var(--surface),var(--overlay));border:1px solid var(--line)!important;border-radius:16px!important;box-shadow:0 10px 30px rgba(0,0,0,.35);}
.stButton>button,.stDownloadButton>button{border-radius:12px;font-weight:800;font-family:'Manrope';border:1px solid var(--line);transition:.18s;}
.stButton>button:hover,.stDownloadButton>button:hover{transform:translateY(-2px);filter:brightness(1.1);}
[data-testid="stSlider"] [role="slider"]{background:var(--magenta);box-shadow:0 0 0 4px rgba(255,61,154,.2);}
[data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea,[data-baseweb="select"]>div{background:var(--overlay)!important;border-color:var(--line)!important;color:var(--text)!important;border-radius:10px!important;}
label,[data-testid="stWidgetLabel"]{color:var(--text)!important;font-weight:700;}
.p-label{display:flex;align-items:center;gap:.55rem;font-weight:800;font-size:1rem;margin:.2rem 0 .1rem;}
.p-dot{width:12px;height:12px;border-radius:4px;box-shadow:0 0 12px currentColor;}
.p-score{margin-left:auto;font-family:'Unbounded';font-weight:700;}
.p-desc{color:var(--muted);font-size:.86rem;line-height:1.45;border-left:3px solid var(--line);padding-left:.7rem;margin:.3rem 0 .6rem;}
.big-total{font-family:'Unbounded';font-weight:900;font-size:clamp(3rem,7vw,4.6rem);line-height:1;
  background:linear-gradient(90deg,var(--green),var(--blue));-webkit-background-clip:text;background-clip:text;color:transparent;}
.band-pill{display:inline-block;border-radius:999px;padding:.4rem 1rem;font-weight:800;font-size:.9rem;color:#0B0E14;}
.warn{border:1px solid rgba(255,77,94,.5);background:rgba(255,77,94,.12);color:#FFB3BB;border-radius:12px;padding:.7rem 1rem;font-weight:700;margin:.4rem 0;}
.note{color:var(--muted);font-size:.85rem;}
h2,h3{font-family:'Unbounded';}
h2{font-size:1.5rem;margin:2.4rem 0 .8rem;}
h3{font-size:1.05rem;}
table{border-collapse:collapse;width:100%;font-size:.88rem;}
th,td{border:1px solid var(--line);padding:.5rem .7rem;text-align:left;}
th{background:var(--overlay);font-family:'Unbounded';font-size:.78rem;}
[data-testid="stExpander"]{background:var(--surface);border:1px solid var(--line);border-radius:14px;}
[data-testid="stExpander"] summary{font-weight:800;}
hr{border-color:var(--line);}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

NAV = """
<nav class="topnav">
  <span class="brand">◆ МОДЕЛЬ 100</span>
  <a href="#calc" data-link="calc" class="active">Калькулятор</a>
  <a href="#models" data-link="models">Модели поведения</a>
  <a href="#women" data-link="women">Классификация женщин</a>
  <a href="#method" data-link="method">Методика</a>
</nav>
"""
st.markdown(NAV, unsafe_allow_html=True)

JS = """
<script>
const doc = window.parent.document;
const links = doc.querySelectorAll('.topnav a[data-link]');
const secs = doc.querySelectorAll('.sec-anchor');
const so = new IntersectionObserver(es=>{
  es.forEach(e=>{ if(e.isIntersecting){
    links.forEach(l=>l.classList.toggle('active', l.dataset.link===e.target.id));
  }});
},{rootMargin:'-40% 0px -55% 0px'});
secs.forEach(s=>so.observe(s));
links.forEach(l=>l.addEventListener('click',ev=>{
  ev.preventDefault();
  const t = doc.getElementById(l.dataset.link);
  if(t) t.scrollIntoView({behavior:'smooth',block:'start'});
}));
</script>
"""
components.html(JS, height=0)

# --------------------------------------------------------------------------- #
#  STATE
# --------------------------------------------------------------------------- #
def init_state():
    for p in PARAM_ORDER:
        st.session_state.setdefault(f"sc_{p}", 10)
    st.session_state.setdefault("mode", "long")
    st.session_state.setdefault("region", "moscow")
    st.session_state.setdefault("veto_on", True)
    st.session_state.setdefault("weakest_on", True)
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
    fig.add_trace(go.Scatterpolar(r=[10]*6, theta=closed, mode="lines",
                  line=dict(color="rgba(139,147,167,.5)", dash="dot", width=1), name="Медиана"))
    for scores, name, color in zip(scores_list, names_list, colors_list):
        vals = [scores[p] for p in PARAM_ORDER]
        fig.add_trace(go.Scatterpolar(r=vals+[vals[0]], theta=closed, fill="toself",
                      fillcolor=hex_rgba(color, .16),
                      line=dict(color=color, width=2.5), name=name))
        fig.add_trace(go.Scatterpolar(r=vals, theta=theta, mode="markers",
                      marker=dict(color=[PARAMS[p]["color"] for p in PARAM_ORDER],
                                  size=9, line=dict(color="#0B0E14", width=1)),
                      showlegend=False, name=name))
    fig.update_layout(polar=dict(bgcolor="rgba(0,0,0,0)",
                      radialaxis=dict(range=[0, 20], tickfont=dict(color="#8B93A7"), gridcolor="rgba(245,239,230,.08)"),
                      angularaxis=dict(gridcolor="rgba(245,239,230,.08)", tickfont=dict(color="#F5EFE6", size=12))),
                      showlegend=True, legend=dict(font=dict(color="#F5EFE6"), orientation="h", y=-0.08),
                      paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=50, r=50, t=20, b=20),
                      height=380, font=dict(family="Manrope"))
    return fig

def gauge(value, veto):
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=value,
        number=dict(font=dict(size=52, color="#F5EFE6", family="Unbounded"), suffix=" / 100"),
        gauge=dict(axis=dict(range=[0, 100], tickfont=dict(color="#8B93A7"), tickwidth=0),
                   bar=dict(color="#FF3D9A", thickness=.28), bgcolor="rgba(0,0,0,0)", borderwidth=0,
                   steps=[dict(range=[b[0], b[1]+1], color=hex_rgba(b[3], .22)) for b in BANDS],
                   threshold=dict(line=dict(color="#FF4D5E", width=3), thickness=.8, value=value) if veto else None)))
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=20, r=20, t=10, b=10),
                      height=260, font=dict(family="Manrope"))
    return fig

def breakdown(scores):
    fig = go.Figure(go.Bar(x=[scores[p] for p in PARAM_ORDER],
                 y=[PARAMS[p]["short"] for p in PARAM_ORDER], orientation="h",
                 marker_color=[PARAMS[p]["color"] for p in PARAM_ORDER],
                 text=[scores[p] for p in PARAM_ORDER], textposition="outside",
                 textfont=dict(color="#F5EFE6")))
    fig.update_layout(xaxis=dict(range=[0, 21], gridcolor="rgba(245,239,230,.08)", tickfont=dict(color="#8B93A7")),
                      yaxis=dict(tickfont=dict(color="#F5EFE6")),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      margin=dict(l=10, r=30, t=10, b=10), height=280, font=dict(family="Manrope"))
    return fig

PLOT_CFG = dict(displayModeBar=False)

# --------------------------------------------------------------------------- #
#  HERO
# --------------------------------------------------------------------------- #
st.markdown("""
<div class="hero">
  <h1>Модель 100 баллов</h1>
  <p>Калькулятор мужской привлекательности для современной России: пять параметров по 20 баллов,
     правило слабого звена, вето-фильтры и контекстные веса. Оценивай поведение по умолчанию, а не лучший день.</p>
  <div class="chips">
    <span class="chip"><b>5</b> параметров × <b>20</b> уровней</span>
    <span class="chip">Якорь: <b>10</b> = медиана РФ</span>
    <span class="chip">Минимум для успеха: <b>60</b></span>
    <span class="chip">Достаточно: <b>80</b></span>
  </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------------------------------- #
#  TAB 1: КАЛЬКУЛЯТОР
# --------------------------------------------------------------------------- #
st.markdown('<div id="calc" class="sec-anchor"></div>', unsafe_allow_html=True)
st.markdown("## Калькулятор")

tabs = st.tabs([f"{PARAMS[p]['icon']} {PARAMS[p]['name']}" for p in PARAM_ORDER] + ["📊 Итог"])

for tab, param_key in zip(tabs[:5], PARAM_ORDER):
    with tab:
        meta = PARAMS[param_key]
        current_score = st.session_state[f"sc_{param_key}"]
        st.markdown(f"### {meta['icon']} {meta['name']}")
        st.markdown(f'<div class="note">{meta["focus"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="p-label"><span class="p-dot" style="color:{meta["color"]};background:{meta["color"]}"></span>'
                   f'Текущий уровень: <span class="p-score" style="color:{meta["color"]}">{current_score}/20</span></div>',
                   unsafe_allow_html=True)
        current_level = meta["levels"][current_score - 1]
        st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}"><b>Описание:</b> {current_level["desc"]}</div>',
                   unsafe_allow_html=True)
        st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}"><b>Действия:</b> {current_level["action"]}</div>',
                   unsafe_allow_html=True)
        st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}"><b>Стоимость:</b> {current_level["cost"]}</div>',
                   unsafe_allow_html=True)
        st.markdown("#### Детальные подпараметры")
        subparams = meta["subparams"]
        details = current_level["details"]
        table_html = "<table><tr><th>Параметр</th><th>Текущее состояние</th></tr>"
        for sp in subparams:
            table_html += f"<tr><td style='color:{meta['color']};font-weight:700'>{sp}</td><td>{details.get(sp, '—')}</td></tr>"
        table_html += "</table>"
        st.markdown(table_html, unsafe_allow_html=True)
        new_score = st.slider(f"Уровень {meta['name']}", 1, 20, current_score,
                              key=f"sc_{param_key}", label_visibility="collapsed")
        if new_score > current_score:
            st.markdown(f"### 🚀 Прокачка с {current_score} до {new_score}")
            for level_num in range(current_score, new_score):
                level = meta["levels"][level_num]
                st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}">'
                           f'<b>Уровень {level_num + 1}:</b> {level["action"]}</div>',
                           unsafe_allow_html=True)
                st.markdown(f'<div class="note">Подпараметры уровня {level_num + 1}:</div>', unsafe_allow_html=True)
                details_next = level["details"]
                table_html = "<table><tr><th>Параметр</th><th>Целевое состояние</th></tr>"
                for sp in subparams:
                    table_html += f"<tr><td style='color:{meta['color']};font-weight:700'>{sp}</td><td>{details_next.get(sp, '—')}</td></tr>"
                table_html += "</table>"
                st.markdown(table_html, unsafe_allow_html=True)
            st.markdown('<div class="note">💡 Следуй действиям для каждого уровня. Стоимость указана в описаниях.</div>',
                       unsafe_allow_html=True)
        elif new_score < current_score:
            st.markdown(f"### ⚠️ Снижение с {current_score} до {new_score}")
            st.markdown('<div class="note">Вы снизили уровень. Это может быть временно.</div>', unsafe_allow_html=True)

# Итоговая вкладка
with tabs[5]:
    st.markdown("### 📊 Итоговый счёт")
    scores = current_scores()
    raw, final, wfinal, veto_params, weakest = apply_rules(scores)
    band_name, band_color, advice = band_of(final)
    st.markdown(f'<div class="big-total">{final}</div>', unsafe_allow_html=True)
    st.markdown(f'<span class="band-pill" style="background:{band_color}">{band_name}</span>', unsafe_allow_html=True)
    st.markdown(f'<div class="note">Сумма без правил: <b>{raw}</b> · '
               f'Взвешенный итог ({WEIGHTS[st.session_state.mode]["label"]}): <b>{wfinal:.0f}</b></div>',
               unsafe_allow_html=True)
    if veto_params and st.session_state.veto_on:
        names = ", ".join(PARAMS[p]["name"] for p in veto_params)
        st.markdown(f'<div class="warn">⛔ Вето: {names} ≤ 4. Итог обрушен до {final}.</div>', unsafe_allow_html=True)
    if st.session_state.weakest_on:
        st.markdown(f'<div class="warn" style="border-color:rgba(255,159,28,.5);background:rgba(255,159,28,.1);color:#FFD9A0">'
                   f'Слабое звено: {PARAMS[weakest]["name"]} ({scores[weakest]}). Потолок итога = {scores[weakest]*5}.</div>',
                   unsafe_allow_html=True)
    g1, g2 = st.columns(2)
    with g1:
        with st.container(border=True):
            st.markdown("#### Профиль vs медиана")
            st.plotly_chart(radar([scores], ["Текущая оценка"], ["#FF3D9A"]), use_container_width=True, config=PLOT_CFG)
    with g2:
        with st.container(border=True):
            st.markdown("#### Разбор по параметрам")
            st.plotly_chart(breakdown(scores), use_container_width=True, config=PLOT_CFG)

    # Справка по уровню
    level_desc = get_level_description(final)
    with st.container(border=True):
        st.markdown("### 📋 Справка по уровню")
        st.markdown(f"**Диапазон:** {level_desc['band']}")
        st.markdown(f"**Доступные женщины:** {level_desc['women']}")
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
        st.markdown("### 🎯 Пороги успеха (из РМЭС)")
        for key, threshold in SUCCESS_THRESHOLDS.items():
            status = "✅" if final >= threshold["score"] else "❌"
            st.markdown(f"**{status} {threshold['label']}:** {threshold['score']} баллов (по {threshold['per_param']} на параметр) → женщины {threshold['women']}")
            st.markdown(f'<div class="note">{threshold["desc"]}</div>', unsafe_allow_html=True)

    # Что улучшить
    with st.container(border=True):
        st.markdown("### 🔧 Что улучшить для перехода на следующий уровень")
        weakest = min(scores, key=scores.get)
        st.markdown(f"**Слабое звено:** {PARAMS[weakest]['name']} ({scores[weakest]}/20)")
        st.markdown(f"Рекомендация: поднять {PARAMS[weakest]['name']} до {min(scores[weakest]+2, 20)} баллов")
        for p in PARAM_ORDER:
            if scores[p] < 15:
                st.markdown(f"- **{PARAMS[p]['name']}** ({scores[p]}/20): требуется прокачка")

    # Контекст и правила
    with st.container(border=True):
        st.markdown("### ⚙️ Контекст и правила")
        st.selectbox("Цель оценки", list(WEIGHTS.keys()), format_func=lambda k: WEIGHTS[k]["label"], key="mode")
        st.selectbox("Регион калибровки", list(REGIONS.keys()), format_func=lambda k: REGIONS[k]["label"], key="region")
        st.toggle("Вето-фильтр (любой параметр ≤ 4 обрушает итог)", key="veto_on")
        st.toggle("Правило слабого звена (итог ≤ 5× слабейшего)", key="weakest_on")
        c1, c2 = st.columns(2)
        if c1.button("Сбросить", use_container_width=True):
            for p in PARAM_ORDER:
                st.session_state[f"sc_{p}"] = 10
            st.toast("Оценка сброшена к медиане")
        if c2.button("Случайный профиль", use_container_width=True):
            for p in PARAM_ORDER:
                st.session_state[f"sc_{p}"] = random.randint(1, 20)
            st.toast("Сгенерирован случайный профиль")
        st.download_button("↓ Экспорт оценки JSON",
                           json.dumps({"scores": current_scores(), "mode": st.session_state.mode,
                                       "region": st.session_state.region}, ensure_ascii=False, indent=2),
                           file_name="m100_score.json", mime="application/json", use_container_width=True)

# --------------------------------------------------------------------------- #
#  TAB 2: МОДЕЛИ ПОВЕДЕНИЯ
# --------------------------------------------------------------------------- #
st.markdown('<div id="models" class="sec-anchor"></div>', unsafe_allow_html=True)
st.markdown("## Модели поведения (из РМЭС)")

for key, model in BEHAVIOR_MODELS.items():
    with st.expander(f"{model['name']} (диапазон {model['score_range']} баллов)"):
        st.markdown(f"**Описание:** {model['desc']}")
        st.markdown(f"**Лучше для:** {model['best_for']}")
        st.markdown(f"**Сильные стороны:** {', '.join(model['strengths'])}")
        st.markdown(f"**Слабые стороны:** {', '.join(model['weaknesses'])}")
        st.markdown("**Типичные баллы по параметрам:**")
        for p in PARAM_ORDER:
            st.markdown(f"- {PARAMS[p]['name']}: {model['typical'][p]}/20")

# --------------------------------------------------------------------------- #
#  TAB 3: КЛАССИФИКАЦИЯ ЖЕНЩИН
# --------------------------------------------------------------------------- #
st.markdown('<div id="women" class="sec-anchor"></div>', unsafe_allow_html=True)
st.markdown("## Классификация женщин по РМЭС")

for key, woman in WOMEN_CLASSIFICATION.items():
    with st.container(border=True):
        st.markdown(f"### Уровень {woman['level']}")
        st.markdown(f"**Описание:** {woman['desc']}")
        st.markdown(f"**Требования:** {woman['req']}")
        st.markdown(f"**Примечание:** {woman['note']}")

st.markdown("### Ваш текущий уровень доступа")
total = raw_total(current_scores())
if total < 40:
    accessible = "1–3 (практически недоступны)"
elif total < 60:
    accessible = "4–5 (доступны легко)"
elif total < 75:
    accessible = "6–7 (нужны усилия)"
elif total < 85:
    accessible = "8 (высокий статус)"
elif total < 95:
    accessible = "9 (элита)"
else:
    accessible = "10 (практически недоступны)"
st.markdown(f"**При {total} баллах вам доступны женщины уровня:** {accessible}")

# --------------------------------------------------------------------------- #
#  TAB 4: МЕТОДИКА
# --------------------------------------------------------------------------- #
st.markdown('<div id="method" class="sec-anchor"></div>', unsafe_allow_html=True)
st.markdown("## Методика")

with st.container(border=True):
    st.markdown("### Якоря шкалы")
    st.markdown(" ".join(
        f'<span class="chip" style="border-color:{c}66;color:{c}">{lo}–{hi} · {name}</span> '
        for lo, hi, name, c in ANCHORS), unsafe_allow_html=True)
    st.markdown("""
**Правила.** Кумулятивность: уровень N = все маркеры 1…N−1 плюс новые; балл ставится только за поведение по умолчанию.
Слабое звено внутри параметра уже учтён в выборе уровня; кросс-правило ограничивает итог сверху 5× слабейшего параметра.
Вето: любой параметр ≤ 4 обрушает итог независимо от суммы. Оценивай наблюдаемое поведение, а не самооценку — идеально сверять с видеозаписью и слепой оценкой 2–3 женщинами.
""")

with st.container(border=True):
    st.markdown("### Интерпретация суммы")
    st.markdown("<table><tr><th>Сумма</th><th>Зона</th><th>Что делать</th></tr>"
                + "".join(f"<tr><td>{lo}–{hi}</td><td style='color:{c};font-weight:800'>{n}</td><td>{a}</td></tr>"
                          for lo, hi, n, c, a in BANDS) + "</table>", unsafe_allow_html=True)

with st.container(border=True):
    st.markdown("### Контекстные веса")
    st.markdown("<table><tr><th>Параметр</th>"
                + "".join(f"<th>{WEIGHTS[m]['label']}</th>" for m in WEIGHTS) + "</tr>"
                + "".join(f"<tr><td style='color:{PARAMS[p]['color']};font-weight:800'>{PARAMS[p]['name']}</td>"
                          + "".join(f"<td>×{WEIGHTS[m]['w'][p]:.1f}</td>" for m in WEIGHTS) + "</tr>"
                          for p in PARAM_ORDER) + "</table>", unsafe_allow_html=True)
    st.markdown('<div class="note">Взвешенный итог = Σ(балл×вес)/Σвесов × 5, затем те же правила вето и слабого звена.</div>',
                unsafe_allow_html=True)

with st.container(border=True):
    st.markdown("### Вето и потолки по параметрам")
    for p in PARAM_ORDER:
        st.markdown(f'<div class="p-desc" style="border-color:{PARAMS[p]["color"]}">'
                   f'<b style="color:{PARAMS[p]["color"]}">{PARAMS[p]["name"]}:</b> {PARAMS[p]["veto"]}</div>',
                   unsafe_allow_html=True)

st.markdown("### Полная шкала: 100 уровней")
for p in PARAM_ORDER:
    meta = PARAMS[p]
    with st.expander(f"{meta['icon']} {meta['name']} — 20 уровней"):
        st.markdown(f'<div class="note">{meta["focus"]}</div>', unsafe_allow_html=True)
        for i, lvl in enumerate(meta["levels"], 1):
            st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}">'
                       f'<b style="color:{meta["color"]}">{i}</b> — {lvl["desc"]}</div>',
                       unsafe_allow_html=True)
            st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}">'
                       f'<b>Действия:</b> {lvl["action"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="p-desc" style="border-color:{meta["color"]}">'
                       f'<b>Стоимость:</b> {lvl["cost"]}</div>', unsafe_allow_html=True)

st.markdown('<hr><div class="note">Модель 100 баллов · калибровка РФ-2026 · '
            'оценка субъективна и служит инструментом саморазвития, а не диагнозом.</div>',
            unsafe_allow_html=True)
