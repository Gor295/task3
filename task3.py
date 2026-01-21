import sys
import json

def fill_values_in_structure(tests_structure, values_dict):
    """
    Рекурсивно заполняет значения в структуре тестов
    """
    if isinstance(tests_structure, dict):
        # Если у элемента есть id, проверяем есть ли для него значение
        if 'id' in tests_structure and tests_structure['id'] in values_dict:
            tests_structure['value'] = values_dict[tests_structure['id']]
        
        # Рекурсивно обрабатываем все ключи
        for key, value in list(tests_structure.items()):
            if isinstance(value, (dict, list)):
                tests_structure[key] = fill_values_in_structure(value, values_dict)
    
    elif isinstance(tests_structure, list):
        # Обрабатываем каждый элемент списка
        for i in range(len(tests_structure)):
            tests_structure[i] = fill_values_in_structure(tests_structure[i], values_dict)
    
    return tests_structure

def main():
    if len(sys.argv) != 4:
        print("Использование: python task3.py <values.json> <tests.json> <report.json>")
        sys.exit(1)
    
    values_file = sys.argv[1]
    tests_file = sys.argv[2]
    report_file = sys.argv[3]
    
    try:
        # Чтение файла с значениями
        with open(values_file, 'r', encoding='utf-8') as f:
            values_data = json.load(f)
        
        # Преобразуем значения в словарь для быстрого поиска
        values_dict = {}
        for item in values_data.get('values', []):
            values_dict[item['id']] = item['value']
        
        # Чтение файла с структурой тестов
        with open(tests_file, 'r', encoding='utf-8') as f:
            tests_data = json.load(f)
        
        # Заполняем значения в структуре
        filled_data = fill_values_in_structure(tests_data, values_dict)
        
        # Записываем результат в report.json
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(filled_data, f, ensure_ascii=False, indent=2)
        
        print(f"Отчет успешно сохранен в {report_file}")
        
    except FileNotFoundError as e:
        print(f"Ошибка: файл не найден - {e}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Ошибка: некорректный JSON в файле - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()