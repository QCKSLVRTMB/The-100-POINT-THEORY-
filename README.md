# Модель 100 баллов — калькулятор

Streamlit-приложение: 5 параметров × 20 уровней, правило слабого звена, вето-фильтры,
контекстные веса, профили (CRUD + поиск/сортировка/фильтр + отмена удаления), сравнение, экспорт/импорт JSON.

## Локальный запуск
pip install -r requirements.txt
streamlit run app.py

## Деплой на Streamlit Community Cloud
1. Создай репозиторий на GitHub и запушь файлы: app.py, data.py, requirements.txt, .streamlit/config.toml, README.md.
2. На share.streamlit.io → New app → выбери репозиторий, ветку и файл app.py.
3. Deploy. Тема и палитра подхватятся из .streamlit/config.toml.
