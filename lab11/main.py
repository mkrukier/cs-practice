import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# Задание 1: Линия с маркерами
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker='o', linestyle='-', color='b')
plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True)
plt.savefig(charts / "01_library.png")
plt.close()

# Задание 2: Столбцы с числами над ними
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

plt.figure(figsize=(8, 5))
bars = plt.bar(courses, students, color='skyblue')
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.5, yval, ha='center', va='bottom')
plt.title("Запись на факультативы")
plt.xlabel("Факультатив")
plt.ylabel("Студенты, чел.")
plt.ylim(0, 40)
plt.savefig(charts / "02_courses.png")
plt.close()

# Задание 3: Гистограмма, 6 интервалов, горизонтальная сетка
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.figure(figsize=(8, 5))
plt.hist(travel_minutes, bins=6, color='lightgreen', edgecolor='black')
plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин")
plt.ylabel("Число студентов")
plt.grid(axis='y')
plt.savefig(charts / "03_travel_time.png")
plt.close()

# Задание 4: Диаграмма рассеяния
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.figure(figsize=(8, 5))
plt.scatter(study_hours, test_score, s=70, alpha=0.7, color='purple')
plt.title("Подготовка и результат теста")
plt.xlabel("Подготовка, часы")
plt.ylabel("Баллы")
plt.savefig(charts / "04_study_score.png")
plt.close()

# Задание 5: Две панели
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot(days, visitors, marker='o', linestyle='-', color='b')
axes[0].set_title("Посещения библиотеки")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True)

bars2 = axes[1].bar(courses, students, color='skyblue')
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)
for bar in bars2:
    yval = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2, yval + 0.5, yval, ha='center', va='bottom')

fig.suptitle("Данные студенческого кампуса", fontsize=14)
plt.tight_layout()
plt.savefig(charts / "05_two_panels.png")
plt.close()

print("Все графики созданы!")
