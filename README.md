# Titanic EDA

Анализ данных о пассажирах Титаника: исследование факторов, влияющих на выживаемость пассажиров.

## Задача

Изучить датасет Titanic (Kaggle) и определить, какие факторы (пол, класс каюты, возраст, размер семьи) связаны с выживаемостью пассажиров.

## Используемые инструменты

- Python
- pandas — обработка данных
- matplotlib, seaborn — визуализация

## Структура анализа

1. Загрузка и первичный обзор данных
2. Очистка пропущенных значений (Age, Embarked, Cabin)
3. Визуализация распределений и зависимостей
4. Feature engineering (FamilySize, Title)

## Графики

### Выживаемость по полу
![survival by sex](images/survival_by_sex.png)

### Выживаемость по классу каюты
![survival by class](images/survival_by_class.png)

### Распределение возраста
![age distribution](images/age_distribution.png)

### Корреляция признаков
![correlation heatmap](images/correlation_heatmap.png)

## Главные выводы

- Женщины выживали значительно чаще мужчин
- Пассажиры 1 класса имели больше шансов выжить, чем 2 и 3 класса
- Большая часть пассажиров была в возрасте 20-40 лет

## Как запустить

\`\`\`bash
pip install -r requirements.txt
python eda.py
\`\`\`

## Структура проекта

\`\`\`
titanic-eda/
├── data/           # исходный датасет
├── images/         # сохранённые графики
├── eda.py          # основной скрипт
├── requirements.txt
└── README.md
\`\`\`
