# Баланс продукции растениеводства

Настольное приложение на Python (PyQt5) для учёта продукции растениеводства.

## Возможности
- Добавление записей о продукции
- Расчёт прибыли на 1 га
- Хранение данных в SQLite (`harvest.db`)
- Построение диаграммы по фильтрам
- Метка разработчика в статус-баре

## Установка и запуск
```bash
git clone https://github.com/kikabuoff-commits/my_app.git
cd my_app
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py