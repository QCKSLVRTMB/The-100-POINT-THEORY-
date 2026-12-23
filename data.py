# -*- coding: utf-8 -*-
"""Описания для каждого уровня 1-100 с аналитикой по РФ 2024"""

LEVEL_DESCRIPTIONS = {
    # КРАСНАЯ ЗОНА (1-35)
    1: {
        "band": "Красная зона",
        "women_level": "Недоступны даже 1-3",
        "car": "Отсутствует / общественный транспорт",
        "clothing": "Рваная одежда, секонд-хенд",
        "clothing_cost": "0-500 ₽",
        "accessories": "Отсутствуют",
        "accessories_cost": "0 ₽",
        "housing": "Общежитие / бомжевание",
        "skills": "Отсутствуют базовые навыки гигиены",
        "income": "0 ₽/мес",
        "improvement": "СРОЧНО: душ, чистка зубов, базовая одежда"
    },
    5: {
        "band": "Красная зона",
        "women_level": "Недоступны",
        "car": "Старая Лада / маршрутка",
        "clothing": "Секонд-хенд, рынки",
        "clothing_cost": "500-2000 ₽",
        "accessories": "Дешевые подделки",
        "accessories_cost": "100-500 ₽",
        "housing": "Съёмная комната в коммуналке",
        "skills": "Минимальная гигиена",
        "income": "10-20 тыс. ₽/мес",
        "improvement": "Стоматолог, базовый уход за собой"
    },
    10: {
        "band": "Красная зона",
        "women_level": "1-3 (с трудом)",
        "car": "Старая иномарка (10+ лет)",
        "clothing": "Масс-маркет (Gloria Jeans, Твое)",
        "clothing_cost": "2000-5000 ₽",
        "accessories": "Минимальные",
        "accessories_cost": "500-1000 ₽",
        "housing": "Съёмная студия на окраине",
        "skills": "Базовая коммуникация",
        "income": "20-35 тыс. ₽/мес",
        "improvement": "Спорт, стиль, повышение дохода"
    },
    15: {
        "band": "Красная зона",
        "women_level": "2-4",
        "car": "Kia Rio / Hyundai Solaris (б/у)",
        "clothing": "H&M, Zara (распродажи)",
        "clothing_cost": "5000-10000 ₽",
        "accessories": "Casio, базовые",
        "accessories_cost": "3000-8000 ₽",
        "housing": "Съёмная 1-комн. квартира",
        "skills": "Уверенность растёт",
        "income": "35-50 тыс. ₽/мес",
        "improvement": "Качественная одежда, спортзал"
    },
    20: {
        "band": "Ниже среднего",
        "women_level": "3-5",
        "car": "Kia Rio / VW Polo (новый)",
        "clothing": "Uniqlo, Massimo Dutti (базовое)",
        "clothing_cost": "10000-20000 ₽",
        "accessories": "Casio Edifice, Fossil",
        "accessories_cost": "10000-20000 ₽",
        "housing": "Съёмная 1-комн. в спальном районе",
        "skills": "Раппорт, базовая калибровка",
        "income": "50-70 тыс. ₽/мес",
        "improvement": "Бренды среднего сегмента, нетворкинг"
    },
    25: {
        "band": "Ниже среднего",
        "women_level": "4-5",
        "car": "Skoda Octavia / Toyota Corolla",
        "clothing": "COS, Arket, Massimo Dutti",
        "clothing_cost": "20000-40000 ₽",
        "accessories": "Tissot, Seiko",
        "accessories_cost": "30000-60000 ₽",
        "housing": "Съёмная 2-комн. квартира",
        "skills": "Уверенное общение, юмор",
        "income": "70-100 тыс. ₽/мес",
        "improvement": "Премиум аксессуары, спорт"
    },
    30: {
        "band": "Ниже среднего",
        "women_level": "4-6",
        "car": "Mazda 6 / Volkswagen Passat",
        "clothing": "Hugo Boss (outlet), Ralph Lauren",
        "clothing_cost": "40000-80000 ₽",
        "accessories": "Tissot, Longines (базовые)",
        "accessories_cost": "60000-150000 ₽",
        "housing": "Своя студия (ипотека)",
        "skills": "Рефрейминг, калибровка",
        "income": "100-150 тыс. ₽/мес",
        "improvement": "Люксовые бренды, расширение круга"
    },
    35: {
        "band": "Норма",
        "women_level": "5-6",
        "car": "BMW 3 / Mercedes C-class (б/у)",
        "clothing": "Hugo Boss, Armani (outlet)",
        "clothing_cost": "80000-150000 ₽",
        "accessories": "Longines, TAG Heuer (б/у)",
        "accessories_cost": "150000-300000 ₽",
        "housing": "Своя 1-комн. квартира",
        "skills": "Трансовые техники, якорение",
        "income": "150-250 тыс. ₽/мес",
        "improvement": "Новый премиум авто, люкс одежда"
    },
    40: {
        "band": "Норма",
        "women_level": "5-7",
        "car": "BMW 3 / Mercedes C-class (новый)",
        "clothing": "Hugo Boss, Armani, Zegna",
        "clothing_cost": "150000-300000 ₽",
        "accessories": "TAG Heuer, Breitling",
        "accessories_cost": "300000-600000 ₽",
        "housing": "Своя 2-комн. квартира",
        "skills": "Метафоры, бредогенератор",
        "income": "250-400 тыс. ₽/мес",
        "improvement": "Бизнес, инвестиции, нетворкинг"
    },
    45: {
        "band": "Норма",
        "women_level": "6-7",
        "car": "BMW 5 / Mercedes E-class",
        "clothing": "Zegna, Canali, Brioni",
        "clothing_cost": "300000-600000 ₽",
        "accessories": "Omega, IWC",
        "accessories_cost": "600000-1200000 ₽",
        "housing": "Своя 3-комн. квартира",
        "skills": "Кокон, альтернативные реальности",
        "income": "400-600 тыс. ₽/мес",
        "improvement": "Бизнес-класс авто, люкс часы"
    },
    50: {
        "band": "Норма",
        "women_level": "6-7",
        "car": "BMW 5 / Mercedes E-class (топ)",
        "clothing": "Brioni, Kiton, Loro Piana (базовое)",
        "clothing_cost": "600000-1200000 ₽",
        "accessories": "Omega, IWC, Cartier",
        "accessories_cost": "1200000-2500000 ₽",
        "housing": "Своя 3-комн. в центре",
        "skills": "Мастерство РМЭС",
        "income": "600 тыс. - 1 млн ₽/мес",
        "improvement": "Суперкар, haute couture"
    },
    55: {
        "band": "Сильный профиль",
        "women_level": "7-8",
        "car": "Porsche Cayenne / BMW X5",
        "clothing": "Loro Piana, Brunello Cucinelli",
        "clothing_cost": "1200000-2500000 ₽",
        "accessories": "Cartier, Jaeger-LeCoultre",
        "accessories_cost": "2500000-5000000 ₽",
        "housing": "Пентхаус / загородный дом",
        "skills": "Полное мастерство",
        "income": "1-2 млн ₽/мес",
        "improvement": "Суперкар, эксклюзивные бренды"
    },
    60: {
        "band": "Сильный профиль",
        "women_level": "7-8",
        "car": "Porsche 911 / Mercedes S-class",
        "clothing": "Loro Piana, Brunello Cucinelli (топ)",
        "clothing_cost": "2500000-5000000 ₽",
        "accessories": "Jaeger-LeCoultre, Vacheron Constantin",
        "accessories_cost": "5000000-10000000 ₽",
        "housing": "Пентхаус в центре Москвы",
        "skills": "Мастер + обучение других",
        "income": "2-4 млн ₽/мес",
        "improvement": "Суперкар, яхта, частный самолёт"
    },
    65: {
        "band": "Сильный профиль",
        "women_level": "7-8",
        "car": "Porsche 911 Turbo / Lamborghini Urus",
        "clothing": "Haute couture, индивидуальный пошив",
        "clothing_cost": "5000000-10000000 ₽",
        "accessories": "Vacheron Constantin, Audemars Piguet",
        "accessories_cost": "10000000-20000000 ₽",
        "housing": "Особняк / несколько квартир",
        "skills": "Влияние в отрасли",
        "income": "4-8 млн ₽/мес",
        "improvement": "Суперкар, остров, частный самолёт"
    },
    70: {
        "band": "Сильный профиль",
        "women_level": "8",
        "car": "Lamborghini Huracan / Ferrari Roma",
        "clothing": "Haute couture, эксклюзив",
        "clothing_cost": "10000000-20000000 ₽",
        "accessories": "Audemars Piguet, Patek Philippe (базовые)",
        "accessories_cost": "20000000-40000000 ₽",
        "housing": "Особняк в Барвихе / Рублёвке",
        "skills": "Публичное влияние",
        "income": "8-15 млн ₽/мес",
        "improvement": "Коллекция суперкаров, яхта"
    },
    75: {
        "band": "Топовый профиль",
        "women_level": "8-9",
        "car": "Ferrari F8 / Lamborghini Aventador",
        "clothing": "Эксклюзив,限量版",
        "clothing_cost": "20000000-50000000 ₽",
        "accessories": "Patek Philippe, Richard Mille",
        "accessories_cost": "40000000-100000000 ₽",
        "housing": "Вилла / несколько особняков",
        "skills": "Национальное влияние",
        "income": "15-30 млн ₽/мес",
        "improvement": "Коллекция, благотворительность"
    },
    80: {
        "band": "Топовый профиль",
        "women_level": "8-9",
        "car": "Bugatti Chiron / Koenigsegg",
        "clothing": "Полный эксклюзив,限量版",
        "clothing_cost": "50000000-100000000 ₽",
        "accessories": "Richard Mille, Patek Philippe (топ)",
        "accessories_cost": "100000000-300000000 ₽",
        "housing": "Остров / несколько вилл",
        "skills": "Международное влияние",
        "income": "30-60 млн ₽/мес",
        "improvement": "Космический туризм, мега-яхта"
    },
    85: {
        "band": "Топовый профиль",
        "women_level": "9",
        "car": "Коллекция суперкаров (10+)",
        "clothing": "Полный эксклюзив,限量版",
        "clothing_cost": "100000000+ ₽",
        "accessories": "Коллекция часов (50+ млн $)",
        "accessories_cost": "300000000+ ₽",
        "housing": "Острова, замки",
        "skills": "Глобальное влияние",
        "income": "60-120 млн ₽/мес",
        "improvement": "Космические программы"
    },
    90: {
        "band": "Теоретическая территория",
        "women_level": "9-10",
        "car": "Коллекция (50+ суперкаров)",
        "clothing": "Полный эксклюзив",
        "clothing_cost": "Не имеет значения",
        "accessories": "Коллекция (100+ млн $)",
        "accessories_cost": "Не имеет значения",
        "housing": "Страна / острова",
        "skills": "Историческое влияние",
        "income": "120+ млн ₽/мес",
        "improvement": "Наследие"
    },
    95: {
        "band": "Теоретическая территория",
        "women_level": "10",
        "car": "Коллекция (100+)",
        "clothing": "Не имеет значения",
        "clothing_cost": "Не имеет значения",
        "accessories": "Коллекция (500+ млн $)",
        "accessories_cost": "Не имеет значения",
        "housing": "Континенты",
        "skills": "Мировое господство",
        "income": "500+ млн ₽/мес",
        "improvement": "Бессмертие"
    },
    100: {
        "band": "Эталон",
        "women_level": "10+",
        "car": "Всё",
        "clothing": "Всё",
        "clothing_cost": "∞",
        "accessories": "Всё",
        "accessories_cost": "∞",
        "housing": "Вселенная",
        "skills": "Бог",
        "income": "∞",
        "improvement": "Недостижимо"
    }
}

# Интерполяция для промежуточных значений
def get_level_description(score):
    """Получить описание для любого уровня 1-100"""
    if score in LEVEL_DESCRIPTIONS:
        return LEVEL_DESCRIPTIONS[score]
    
    # Найти ближайшие уровни
    levels = sorted(LEVEL_DESCRIPTIONS.keys())
    lower = max([l for l in levels if l <= score], default=1)
    upper = min([l for l in levels if l >= score], default=100)
    
    if lower == upper:
        return LEVEL_DESCRIPTIONS[lower]
    
    # Интерполяция
    lower_desc = LEVEL_DESCRIPTIONS[lower]
    upper_desc = LEVEL_DESCRIPTIONS[upper]
    
    # Для числовых значений - интерполяция
    result = {}
    for key in lower_desc:
        if key in ['income', 'clothing_cost', 'accessories_cost']:
            # Парсинг чисел из строк
            lower_val = parse_cost(lower_desc[key])
            upper_val = parse_cost(upper_desc[key])
            interpolated = lower_val + (upper_val - lower_val) * (score - lower) / (upper - lower)
            result[key] = format_cost(interpolated)
        else:
            result[key] = lower_desc[key]
    
    return result

def parse_cost(cost_str):
    """Парсинг стоимости из строки"""
    if '∞' in cost_str:
        return 1000000000
    if 'Не имеет' in cost_str:
        return 500000000
    
    # Удалить пробелы и ₽
    clean = cost_str.replace(' ', '').replace('₽', '').replace('млн', '000000').replace('тыс', '000')
    
    # Обработка диапазонов
    if '-' in clean:
        parts = clean.split('-')
        return (int(parts[0]) + int(parts[1])) / 2
    
    try:
        return int(clean)
    except:
        return 0

def format_cost(value):
    """Форматирование стоимости"""
    if value >= 1000000000:
        return "∞"
    if value >= 1000000:
        return f"{int(value/1000000)}+ млн ₽"
    if value >= 1000:
        return f"{int(value/1000)}+ тыс. ₽"
    return f"{int(value)} ₽"

# Модели поведения из РМЭС
BEHAVIOR_MODELS = {
    "botanik": {
        "name": "Ботаник",
        "description": "Высокий интеллект, низкая социальная адаптация",
        "strengths": ["Логика", "Надёжность", "Предсказуемость"],
        "weaknesses": ["Низкая харизма", "Зависимость от женщины", "Излишнее обобщение"],
        "best_for": "Долгосрочные отношения",
        "score_range": "30-50",
        "typical_scores": {"appearance": 8, "state": 12, "status": 10, "speech": 14, "delivery": 10}
    },
    "bratishka": {
        "name": "Братишка",
        "description": "Реалист, уверен, нагл (в хорошем смысле)",
        "strengths": ["Защита женщин", "Доминирование", "Отсутствие внутреннего диалога"],
        "weaknesses": ["Опасность", "Скучность", "Низкая ценность женщины"],
        "best_for": "Краткосрочные отношения",
        "score_range": "50-70",
        "typical_scores": {"appearance": 12, "state": 14, "status": 14, "speech": 12, "delivery": 12}
    },
    "macho": {
        "name": "Мачо",
        "description": "Уверенность, сексуальность, активность",
        "strengths": ["Женщина чувствует себя желанной", "Повышенное внимание", "Интерес"],
        "weaknesses": ["Непостоянство"],
        "best_for": "Отношения на одну ночь",
        "score_range": "60-80",
        "typical_scores": {"appearance": 16, "state": 12, "status": 12, "speech": 14, "delivery": 16}
    },
    "romantik": {
        "name": "Романтик",
        "description": "Мечтатель, непредсказуемость, эмоциональность",
        "strengths": ["Интерес", "Другая реальность", "Непредсказуемость"],
        "weaknesses": ["Непостоянство", "Не думает о завтра"],
        "best_for": "Быстрое соблазнение",
        "score_range": "55-75",
        "typical_scores": {"appearance": 12, "state": 14, "status": 10, "speech": 16, "delivery": 14}
    },
    "alien": {
        "name": "Инопланетянин",
        "description": "Фильтры восприятия отсутствуют, всё новое",
        "strengths": ["Уникальность", "Любопытство"],
        "weaknesses": ["Неадекватность"],
        "best_for": "Экспериментальные отношения",
        "score_range": "40-60",
        "typical_scores": {"appearance": 10, "state": 12, "status": 8, "speech": 14, "delivery": 12}
    },
    "star": {
        "name": "Звезда",
        "description": "Активность, творческая самовлюбленность, эгоизм",
        "strengths": ["Элитный мир", "Социальный статус", "Повышенное внимание"],
        "weaknesses": ["Ранимость", "Зависимость от окружения", "Непостоянство"],
        "best_for": "Выход в свет",
        "score_range": "70-90",
        "typical_scores": {"appearance": 16, "state": 14, "status": 18, "speech": 16, "delivery": 18}
    },
    "millionaire": {
        "name": "Миллионер",
        "description": "Расчетливость, пассивность в поиске, живёт завтрашним днём",
        "strengths": ["Стабильность", "Финансовая состоятельность"],
        "weaknesses": ["Предсказуемость", "Значимость дела", "Значимость женщины"],
        "best_for": "Долгосрочные отношения",
        "score_range": "75-95",
        "typical_scores": {"appearance": 16, "state": 16, "status": 20, "speech": 14, "delivery": 14}
    },
    "pofigist": {
        "name": "Пофигист",
        "description": "Наплевать на общественное мнение, живёт здесь и сейчас",
        "strengths": ["Независимость", "Жесткость"],
        "weaknesses": ["Ненадежен", "Необязателен"],
        "best_for": "Соблазнение «не от мира сего»",
        "score_range": "35-55",
        "typical_scores": {"appearance": 8, "state": 14, "status": 8, "speech": 12, "delivery": 10}
    }
}

# Классификация женщин по РМЭС
WOMEN_CLASSIFICATION = {
    1: {"level": "1-3", "description": "Недоступны", "requirements": "Минимум 60 баллов", "notes": "Даже не пытаются"},
    2: {"level": "4-5", "description": "Доступны легко", "requirements": "40-50 баллов", "notes": "Минимальные усилия"},
    3: {"level": "6-7", "description": "Нужны усилия", "requirements": "60-75 баллов", "notes": "Стандартный уровень"},
    4: {"level": "8", "description": "Высокий статус", "requirements": "75-85 баллов", "notes": "Нужен сильный профиль"},
    5: {"level": "9", "description": "Элита", "requirements": "85-95 баллов", "notes": "Топовый профиль"},
    6: {"level": "10", "description": "Недоступны практически", "requirements": "95+ баллов", "notes": "Теоретическая территория"}
}

# Пороги успеха из РМЭС
SUCCESS_THRESHOLDS = {
    "minimum": {
        "score": 60,
        "description": "Минимальный уровень для успеха",
        "per_param": 12,
        "women_access": "6-7"
    },
    "sufficient": {
        "score": 80,
        "description": "Достаточный уровень для стабильного успеха",
        "per_param": 16,
        "women_access": "8-9"
    },
    "excellent": {
        "score": 90,
        "description": "Отличный уровень",
        "per_param": 18,
        "women_access": "9-10"
    }
}
