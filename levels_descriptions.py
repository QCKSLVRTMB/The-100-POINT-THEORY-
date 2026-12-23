# -*- coding: utf-8 -*-
"""Описания уровней 1-100, модели поведения из РМЭС, классификация женщин, пороги успеха."""

# --------------------------------------------------------------------------- #
#  ОПИСАНИЯ УРОВНЕЙ (ключевые точки + интерполяция)
# --------------------------------------------------------------------------- #
LEVEL_DESCRIPTIONS = {
    1: {"band": "Красная зона", "women": "Недоступны", "car": "Нет", "clothing": "Рваная, секонд-хенд",
        "clothing_cost": "0–500 ₽", "accessories": "Нет", "accessories_cost": "0 ₽",
        "housing": "Бомжевание / общежитие", "skills": "Нет базовой гигиены", "income": "0 ₽/мес",
        "improvement": "СРОЧНО: душ, зубы, чистая одежда"},
    5: {"band": "Красная зона", "women": "1–3 (с трудом)", "car": "Старая Лада / маршрутка",
        "clothing": "Рынки, секонд", "clothing_cost": "500–2000 ₽", "accessories": "Дешёвые подделки",
        "accessories_cost": "100–500 ₽", "housing": "Комната в коммуналке", "skills": "Минимальная гигиена",
        "income": "10–20 тыс. ₽/мес", "improvement": "Стоматолог, базовый уход"},
    10: {"band": "Красная зона", "women": "2–4", "car": "Старая иномарка 10+ лет",
         "clothing": "Gloria Jeans, Твое", "clothing_cost": "2–5 тыс. ₽", "accessories": "Минимальные",
         "accessories_cost": "500–1000 ₽", "housing": "Студия на окраине (съём)", "skills": "Базовая коммуникация",
         "income": "20–35 тыс. ₽/мес", "improvement": "Спорт, стиль, доход"},
    15: {"band": "Красная зона", "women": "3–5", "car": "Kia Rio / Solaris б/у",
         "clothing": "H&M, Zara распродажи", "clothing_cost": "5–10 тыс. ₽",
         "accessories": "Casio базовые", "accessories_cost": "3–8 тыс. ₽",
         "housing": "1-комн. съём", "skills": "Уверенность растёт", "income": "35–50 тыс. ₽/мес",
         "improvement": "Качественная одежда, зал"},
    20: {"band": "Ниже среднего", "women": "4–5", "car": "Kia Rio / VW Polo новый",
         "clothing": "Uniqlo, Massimo Dutti база", "clothing_cost": "10–20 тыс. ₽",
         "accessories": "Casio Edifice, Fossil", "accessories_cost": "10–20 тыс. ₽",
         "housing": "1-комн. спальник (съём)", "skills": "Раппорт, базовая калибровка",
         "income": "50–70 тыс. ₽/мес", "improvement": "Бренды среднего сегмента"},
    25: {"band": "Ниже среднего", "women": "4–6", "car": "Skoda Octavia / Toyota Corolla",
         "clothing": "COS, Arket", "clothing_cost": "20–40 тыс. ₽",
         "accessories": "Tissot, Seiko", "accessories_cost": "30–60 тыс. ₽",
         "housing": "2-комн. съём", "skills": "Уверенное общение, юмор",
         "income": "70–100 тыс. ₽/мес", "improvement": "Премиум аксессуары"},
    30: {"band": "Ниже среднего", "women": "5–6", "car": "Mazda 6 / Passat",
         "clothing": "Hugo Boss outlet, Ralph Lauren", "clothing_cost": "40–80 тыс. ₽",
         "accessories": "Longines база", "accessories_cost": "60–150 тыс. ₽",
         "housing": "Студия (ипотека)", "skills": "Рефрейминг, калибровка",
         "income": "100–150 тыс. ₽/мес", "improvement": "Люкс одежда"},
    35: {"band": "Норма", "women": "5–7", "car": "BMW 3 / C-class б/у",
         "clothing": "Hugo Boss, Armani outlet", "clothing_cost": "80–150 тыс. ₽",
         "accessories": "TAG Heuer б/у", "accessories_cost": "150–300 тыс. ₽",
         "housing": "1-комн. своя", "skills": "Трансовые техники, якорение",
         "income": "150–250 тыс. ₽/мес", "improvement": "Новый премиум авто"},
    40: {"band": "Норма", "women": "6–7", "car": "BMW 3 / C-class новый",
         "clothing": "Hugo Boss, Armani, Zegna", "clothing_cost": "150–300 тыс. ₽",
         "accessories": "TAG Heuer, Breitling", "accessories_cost": "300–600 тыс. ₽",
         "housing": "2-комн. своя", "skills": "Метафоры, бредогенератор",
         "income": "250–400 тыс. ₽/мес", "improvement": "Бизнес, нетворкинг"},
    45: {"band": "Норма", "women": "6–7", "car": "BMW 5 / E-class",
         "clothing": "Zegna, Canali, Brioni", "clothing_cost": "300–600 тыс. ₽",
         "accessories": "Omega, IWC", "accessories_cost": "600 тыс.–1,2 млн ₽",
         "housing": "3-комн. своя", "skills": "Кокон, альтернативные реальности",
         "income": "400–600 тыс. ₽/мес", "improvement": "Люкс часы"},
    50: {"band": "Норма", "women": "6–7", "car": "BMW 5 / E-class топ",
         "clothing": "Brioni, Kiton, Loro Piana база", "clothing_cost": "600 тыс.–1,2 млн ₽",
         "accessories": "Omega, IWC, Cartier", "accessories_cost": "1,2–2,5 млн ₽",
         "housing": "3-комн. центр", "skills": "Мастерство РМЭС",
         "income": "600 тыс.–1 млн ₽/мес", "improvement": "Суперкар"},
    55: {"band": "Сильный профиль", "women": "7–8", "car": "Porsche Cayenne / BMW X5",
         "clothing": "Loro Piana, Brunello Cucinelli", "clothing_cost": "1,2–2,5 млн ₽",
         "accessories": "Cartier, Jaeger-LeCoultre", "accessories_cost": "2,5–5 млн ₽",
         "housing": "Пентхаус / загородный дом", "skills": "Полное мастерство",
         "income": "1–2 млн ₽/мес", "improvement": "Суперкар, эксклюзив"},
    60: {"band": "Сильный профиль", "women": "7–8", "car": "Porsche 911 / S-class",
         "clothing": "Loro Piana топ", "clothing_cost": "2,5–5 млн ₽",
         "accessories": "Jaeger-LeCoultre, Vacheron Constantin", "accessories_cost": "5–10 млн ₽",
         "housing": "Пентхаус центр Москвы", "skills": "Мастер + обучение других",
         "income": "2–4 млн ₽/мес", "improvement": "Яхта, самолёт"},
    65: {"band": "Сильный профиль", "women": "7–8", "car": "Porsche 911 Turbo / Urus",
         "clothing": "Haute couture, инд. пошив", "clothing_cost": "5–10 млн ₽",
         "accessories": "Vacheron Constantin, AP", "accessories_cost": "10–20 млн ₽",
         "housing": "Особняк / несколько квартир", "skills": "Влияние в отрасли",
         "income": "4–8 млн ₽/мес", "improvement": "Остров"},
    70: {"band": "Сильный профиль", "women": "8", "car": "Lamborghini Huracan / Ferrari Roma",
         "clothing": "Haute couture эксклюзив", "clothing_cost": "10–20 млн ₽",
         "accessories": "AP, Patek Philippe база", "accessories_cost": "20–40 млн ₽",
         "housing": "Особняк Барвиха / Рублёвка", "skills": "Публичное влияние",
         "income": "8–15 млн ₽/мес", "improvement": "Коллекция суперкаров"},
    75: {"band": "Топовый профиль", "women": "8–9", "car": "Ferrari F8 / Aventador",
         "clothing": "Эксклюзив, лимитки", "clothing_cost": "20–50 млн ₽",
         "accessories": "Patek Philippe, Richard Mille", "accessories_cost": "40–100 млн ₽",
         "housing": "Вилла / несколько особняков", "skills": "Национальное влияние",
         "income": "15–30 млн ₽/мес", "improvement": "Благотворительность"},
    80: {"band": "Топовый профиль", "women": "8–9", "car": "Bugatti Chiron / Koenigsegg",
         "clothing": "Полный эксклюзив", "clothing_cost": "50–100 млн ₽",
         "accessories": "Richard Mille, Patek топ", "accessories_cost": "100–300 млн ₽",
         "housing": "Остров / несколько вилл", "skills": "Международное влияние",
         "income": "30–60 млн ₽/мес", "improvement": "Мега-яхта"},
    85: {"band": "Топовый профиль", "women": "9", "car": "Коллекция 10+ суперкаров",
         "clothing": "Полный эксклюзив", "clothing_cost": "100+ млн ₽",
         "accessories": "Коллекция часов", "accessories_cost": "300+ млн ₽",
         "housing": "Острова, замки", "skills": "Глобальное влияние",
         "income": "60–120 млн ₽/мес", "improvement": "Космические программы"},
    90: {"band": "Теоретическая территория", "women": "9–10", "car": "Коллекция 50+",
         "clothing": "Не имеет значения", "clothing_cost": "∞",
         "accessories": "Коллекция", "accessories_cost": "∞",
         "housing": "Страна / острова", "skills": "Историческое влияние",
         "income": "120+ млн ₽/мес", "improvement": "Наследие"},
    95: {"band": "Теоретическая территория", "women": "10", "car": "Коллекция 100+",
         "clothing": "Не имеет значения", "clothing_cost": "∞",
         "accessories": "Коллекция", "accessories_cost": "∞",
         "housing": "Континенты", "skills": "Мировое господство",
         "income": "500+ млн ₽/мес", "improvement": "Бессмертие"},
    100: {"band": "Эталон", "women": "10+", "car": "Всё", "clothing": "Всё",
          "clothing_cost": "∞", "accessories": "Всё", "accessories_cost": "∞",
          "housing": "Вселенная", "skills": "Бог", "income": "∞", "improvement": "Недостижимо"},
}


def _parse_cost(s):
    """Парсит строку стоимости в число."""
    if "∞" in s or "Не имеет" in s:
        return 1_000_000_000
    s = s.replace(" ", "").replace("₽", "").replace("млн", "000000").replace("тыс", "000")
    if "-" in s:
        parts = s.split("-")
        try:
            return (int(parts[0]) + int(parts[1])) / 2
        except ValueError:
            return 0
    try:
        return int(s)
    except ValueError:
        return 0


def _format_cost(v):
    if v >= 1_000_000_000:
        return "∞"
    if v >= 1_000_000:
        return f"{int(v/1_000_000)}+ млн ₽"
    if v >= 1000:
        return f"{int(v/1000)}+ тыс. ₽"
    return f"{int(v)} ₽"


def get_level_description(score):
    """Возвращает описание для любого уровня 1–100 с интерполяцией."""
    score = max(1, min(100, int(score)))
    if score in LEVEL_DESCRIPTIONS:
        return LEVEL_DESCRIPTIONS[score]
    keys = sorted(LEVEL_DESCRIPTIONS.keys())
    lower = max(k for k in keys if k <= score)
    upper = min(k for k in keys if k >= score)
    if lower == upper:
        return LEVEL_DESCRIPTIONS[lower]
    t = (score - lower) / (upper - lower)
    lo = LEVEL_DESCRIPTIONS[lower]
    hi = LEVEL_DESCRIPTIONS[upper]
    out = {}
    for k in lo:
        if k in ("clothing_cost", "accessories_cost", "income"):
            out[k] = _format_cost(_parse_cost(lo[k]) * (1 - t) + _parse_cost(hi[k]) * t)
        else:
            out[k] = lo[k] if t < 0.5 else hi[k]
    return out


# --------------------------------------------------------------------------- #
#  МОДЕЛИ ПОВЕДЕНИЯ (РМЭС, гл. 22)
# --------------------------------------------------------------------------- #
BEHAVIOR_MODELS = {
    "botanik": {
        "name": "Ботаник",
        "desc": "Высокий интеллект, низкая социальная адаптация. Склонен к внутреннему диалогу.",
        "strengths": ["Логика", "Надёжность", "Предсказуемость", "Большая значимость женщины"],
        "weaknesses": ["Низкая харизма", "Зависимость от женщины", "Излишнее обобщение", "Малый круг контактов"],
        "best_for": "Долгосрочные отношения",
        "score_range": "30–50",
        "typical": {"appearance": 8, "state": 12, "status": 10, "speech": 14, "delivery": 10},
    },
    "bratishka": {
        "name": "Братишка",
        "desc": "Реалист, уверен, нагл (в хорошем смысле). Нет внутреннего диалога.",
        "strengths": ["Защита женщин", "Доминирование", "Отсутствие внутреннего диалога", "Берёт то, что нужно"],
        "weaknesses": ["Опасность", "Скучность", "Низкая ценность женщины"],
        "best_for": "Краткосрочные отношения",
        "score_range": "50–70",
        "typical": {"appearance": 12, "state": 14, "status": 14, "speech": 12, "delivery": 12},
    },
    "macho": {
        "name": "Мачо",
        "desc": "Уверенность, сексуальность, активность. Живёт настоящим.",
        "strengths": ["Женщина чувствует себя желанной", "Повышенное внимание", "Интерес"],
        "weaknesses": ["Непостоянство"],
        "best_for": "Отношения на одну ночь",
        "score_range": "60–80",
        "typical": {"appearance": 16, "state": 12, "status": 12, "speech": 14, "delivery": 16},
    },
    "romantik": {
        "name": "Романтик",
        "desc": "Мечтатель, непредсказуемость, эмоциональность. Живёт сейчас.",
        "strengths": ["Интерес", "Другая реальность", "Непредсказуемость", "Высокая насыщенность жизни"],
        "weaknesses": ["Непостоянство", "Не думает о завтра"],
        "best_for": "Быстрое соблазнение",
        "score_range": "55–75",
        "typical": {"appearance": 12, "state": 14, "status": 10, "speech": 16, "delivery": 14},
    },
    "alien": {
        "name": "Инопланетянин",
        "desc": "Фильтры восприятия отсутствуют, всё новое. Экспериментальная модель.",
        "strengths": ["Уникальность", "Любопытство", "Открытость миру"],
        "weaknesses": ["Неадекватность", "Непредсказуемость"],
        "best_for": "Экспериментальные отношения",
        "score_range": "40–60",
        "typical": {"appearance": 10, "state": 12, "status": 8, "speech": 14, "delivery": 12},
    },
    "star": {
        "name": "Звезда",
        "desc": "Активность, творческая самовлюблённость, эгоизм. Купается в лучах славы.",
        "strengths": ["Элитный мир", "Социальный статус", "Повышенное внимание", "Широкий круг общения"],
        "weaknesses": ["Ранимость", "Зависимость от окружения", "Непостоянство"],
        "best_for": "Выход в свет",
        "score_range": "70–90",
        "typical": {"appearance": 16, "state": 14, "status": 18, "speech": 16, "delivery": 18},
    },
    "millionaire": {
        "name": "Миллионер",
        "desc": "Расчётливость, пассивность в поиске, живёт завтрашним днём.",
        "strengths": ["Стабильность", "Финансовая состоятельность", "Целеустремлённость"],
        "weaknesses": ["Предсказуемость", "Значимость дела > значимость женщины"],
        "best_for": "Долгосрочные отношения",
        "score_range": "75–95",
        "typical": {"appearance": 16, "state": 16, "status": 20, "speech": 14, "delivery": 14},
    },
    "pofigist": {
        "name": "Пофигист",
        "desc": "Наплевать на общественное мнение, живёт здесь и сейчас.",
        "strengths": ["Независимость", "Жёсткость", "Необычность"],
        "weaknesses": ["Ненадёжен", "Необязателен", "Пассивность"],
        "best_for": "Соблазнение «не от мира сего»",
        "score_range": "35–55",
        "typical": {"appearance": 8, "state": 14, "status": 8, "speech": 12, "delivery": 10},
    },
}

# --------------------------------------------------------------------------- #
#  КЛАССИФИКАЦИЯ ЖЕНЩИН (РМЭС)
# --------------------------------------------------------------------------- #
WOMEN_CLASSIFICATION = {
    1: {"level": "1–3", "desc": "Недоступны", "req": "Минимум 60 баллов", "note": "Даже не пытаются"},
    2: {"level": "4–5", "desc": "Доступны легко", "req": "40–50 баллов", "note": "Минимальные усилия"},
    3: {"level": "6–7", "desc": "Нужны усилия", "req": "60–75 баллов", "note": "Стандартный уровень"},
    4: {"level": "8", "desc": "Высокий статус", "req": "75–85 баллов", "note": "Нужен сильный профиль"},
    5: {"level": "9", "desc": "Элита", "req": "85–95 баллов", "note": "Топовый профиль"},
    6: {"level": "10", "desc": "Практически недоступны", "req": "95+ баллов", "note": "Теоретическая территория"},
}

# --------------------------------------------------------------------------- #
#  ПОРОГИ УСПЕХА (РМЭС)
# --------------------------------------------------------------------------- #
SUCCESS_THRESHOLDS = {
    "minimum": {
        "score": 60,
        "label": "Минимум для успеха",
        "per_param": 12,
        "women": "6–7",
        "desc": "Базовый уровень: по 12 баллов на параметр. Женщина уровня 6–7 доступна при усилиях.",
    },
    "sufficient": {
        "score": 80,
        "label": "Достаточный уровень",
        "per_param": 16,
        "women": "8–9",
        "desc": "Стабильный успех: по 16 баллов. Женщина уровня 8–9 становится доступной.",
    },
    "excellent": {
        "score": 90,
        "label": "Отличный уровень",
        "per_param": 18,
        "women": "9–10",
        "desc": "Топовый профиль: по 18 баллов. Женщина уровня 9–10 в зоне доступа.",
    },
}
