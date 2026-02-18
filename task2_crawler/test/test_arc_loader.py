"""
test_crawler.py - Тестирование краулера
Создает тестовые файлы всех форматов и запускает краулер
"""

import os
import json
import csv
import zipfile
from pathlib import Path
from datetime import datetime

def create_test_files():
    """Создает тестовые файлы всех форматов"""
    
    test_dir = Path('test_data')
    test_dir.mkdir(exist_ok=True)
    
    print("📁 Создаем тестовые файлы в папке test_data/")
    
    # 1. CSV файл
    with open(test_dir / 'test.csv', 'w', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'name', 'age', 'date'])
        writer.writerow([1, 'Иван', 25, '2024-01-15'])
        writer.writerow([2, 'Мария', 30, '2024-02-20'])
        writer.writerow([3, 'Петр', 35, '2024-03-10'])
    print("  ✅ test.csv")
    
    # 2. JSON файл (простой)
    json_data = [
        {'id': 1, 'product': 'ноутбук', 'price': 75000},
        {'id': 2, 'product': 'мышка', 'price': 1500},
        {'id': 3, 'product': 'клавиатура', 'price': 3500}
    ]
    with open(test_dir / 'test.json', 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)
    print("  ✅ test.json")
    
    # 3. JSON со вложенностью (проверка flatten_json)
    nested_json = {
        "users": [
            {
                "name": "Анна",
                "contacts": {
                    "email": "anna@mail.ru",
                    "phone": "123-456"
                },
                "addresses": [
                    {"city": "Москва", "street": "Ленина"},
                    {"city": "СПб", "street": "Невский"}
                ]
            },
            {
                "name": "Борис",
                "contacts": {
                    "email": "boris@mail.ru",
                    "phone": "789-012"
                },
                "addresses": [
                    {"city": "Казань", "street": "Баумана"}
                ]
            }
        ]
    }
    with open(test_dir / 'nested.json', 'w', encoding='utf-8') as f:
        json.dump(nested_json, f, ensure_ascii=False, indent=2)
    print("  ✅ nested.json (вложенный)")
    
    # 4. Текстовый файл
    with open(test_dir / 'test.txt', 'w', encoding='utf-8') as f:
        f.write("Это тестовый текстовый файл.\n")
        f.write("Он содержит несколько строк.\n")
        f.write("Для проверки извлечения текста.\n")
        f.write("Важное слово: КРАУЛЕР\n")
        f.write("Дата теста: 2024-03-15\n")
    print("  ✅ test.txt")
    
    # 5. SQL файл
    with open(test_dir / 'test.sql', 'w', encoding='utf-8') as f:
        f.write("-- Тестовый SQL\n")
        f.write("CREATE TABLE IF NOT EXISTS test (id INT, name TEXT);\n")
        f.write("INSERT INTO test VALUES (1, 'test');\n")
    print("  ✅ test.sql")
    
    # 6. Создаем вложенную структуру папок
    nested_dir = test_dir / 'docs' / '2024' / 'reports'
    nested_dir.mkdir(parents=True, exist_ok=True)
    
    with open(nested_dir / 'report.txt', 'w', encoding='utf-8') as f:
        f.write("Отчет за 2024 год\n")
        f.write("Прибыль: 1000000\n")
        f.write("Расходы: 750000\n")
    print("  ✅ docs/2024/reports/report.txt (во вложенной папке)")
    
    # 7. Создаем ZIP архив с файлами
    with zipfile.ZipFile(test_dir / 'archive.zip', 'w') as zf:
        zf.write(test_dir / 'test.txt', 'files/test.txt')
        zf.write(test_dir / 'test.csv', 'data/table.csv')
        zf.write(test_dir / 'nested.json', 'config/settings.json')
        
        # Добавляем еще один текстовый файл прямо в архив
        zf.writestr('readme.txt', 'Это файл внутри архива\nС важной информацией')
    print("  ✅ archive.zip (содержит файлы)")
    
    # 8. Создаем RAR архив (если есть rarfile)
    try:
        import rarfile
        with rarfile.RarFile(test_dir / 'archive.rar', 'w') as rf:
            rf.write(test_dir / 'test.txt', 'test.txt')
        print("  ✅ archive.rar")
    except:
        print("  ⚠️ archive.rar (пропущен, нет rarfile)")
    
    # 9. Создаем Excel файл (если есть pandas)
    try:
        import pandas as pd
        df = pd.DataFrame({
            'city': ['Москва', 'СПб', 'Казань'],
            'population': [12000000, 5000000, 1200000],
            'founded': [1147, 1703, 1005]
        })
        df.to_excel(test_dir / 'cities.xlsx', index=False)
        print("  ✅ cities.xlsx")
    except:
        print("  ⚠️ cities.xlsx (пропущен, нет pandas)")
    
    # 10. Создаем файл с неизвестным расширением (должен быть пропущен)
    with open(test_dir / 'unknown.xyz', 'w') as f:
        f.write('этот файл должен быть пропущен')
    print("  ✅ unknown.xyz (будет пропущен)")
    
    print(f"\n📊 Всего создано файлов: {len(list(test_dir.rglob('*')))}")
    return test_dir

def run_test():
    """Запускает тест"""
    print("="*70)
    print("🧪 ТЕСТИРОВАНИЕ КРАУЛЕРА")
    print("="*70)
    
    # Создаем тестовые файлы
    test_dir = create_test_files()
    
    # Запускаем краулер
    print("\n" + "="*70)
    print("🚀 ЗАПУСК КРАУЛЕРА")
    print("="*70)
    
    # Импортируем краулер
    import load_to_postgres as crawler
    
    # Сбрасываем CSV_DATA
    crawler.CSV_DATA = []
    
    # Запускаем обработку тестовой папки
    results = crawler.load_all_from_folder('test_data')
    
    # Сохраняем результаты
    crawler.save_all_to_csv('test_results.csv')
    
    # Выводим статистику
    print("\n" + "="*70)
    print("📊 РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ")
    print("="*70)
    
    print(f"\nОбработано файлов: {len(results)}")
    print(f"Сохранено записей в CSV: {len(crawler.CSV_DATA)}")
    
    # Показываем примеры из CSV
    if crawler.CSV_DATA:
        print("\n📄 Первые 3 записи в CSV:")
        for i, item in enumerate(crawler.CSV_DATA[:3]):
            print(f"  {i+1}. {item['filename']} ({item['file_type']}) - {item['content'][:50]}...")
    
    # Проверяем загрузку в PostgreSQL (опционально)
    print("\n" + "="*70)
    print("🔍 ПРОВЕРКА ЗАГРУЗКИ В POSTGRESQL")
    print("="*70)
    print("""
    Чтобы проверить загрузку в БД:
    1. Убедитесь, что PostgreSQL запущен
    2. Проверьте .env файл с настройками
    3. Загрузите test_results.csv в любую таблицу
    """)
    
    print("\n✅ Тест завершен!")

if __name__ == '__main__':
    run_test()