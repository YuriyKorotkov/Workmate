# Developer Performance Report

Скрипт формирует отчёт performance по CSV-файлам сотрудников.

## Запуск
python main.py --files data1.csv data2.csv --report performance

## Добавление нового отчёта
Создайте новый класс в папке reports, реализуйте метод generate() и добавьте проверку в main.py

![Запуск скрипта и Отчёт в консоли](screenshots/run.jpg)

![Тесты](screenshots/test.jpg)