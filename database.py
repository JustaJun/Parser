import csv
import os

class CSVManager:
    def __init__(self, filename):
        self.filename = filename
        self.fieldnames = self._get_fieldnames()

    def _get_fieldnames(self):
        """Получает заголовки из CSV-файла, если он существует."""
        if os.path.exists(self.filename):
            with open(self.filename, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')
                return reader.fieldnames
        return None

    def create_file(self, fieldnames):
        """Создает новый CSV-файл с указанными заголовками."""
        if os.path.exists(self.filename):
            raise FileExistsError(f"Файл {self.filename} уже существует.")

        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=';')
            writer.writeheader()
        self.fieldnames = fieldnames

    def read_rows(self):
        """Читает все строки из CSV-файла."""
        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"Файл {self.filename} не найден.")

        with open(self.filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            return list(reader)

    def add_row(self, row):
        """Добавляет новую строку в CSV-файл."""
        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"Файл {self.filename} не найден.")

        # Если передан список, преобразуем его в словарь
        if isinstance(row, list):
            if not self.fieldnames:
                raise ValueError("Заголовки не определены. Сначала создайте файл с заголовками.")
            row = dict(zip(self.fieldnames, row))

        with open(self.filename, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames, delimiter=';')
            writer.writerow(row)

    def update_row(self, condition, new_data):
        """Обновляет строки, удовлетворяющие условию."""
        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"Файл {self.filename} не найден.")

        rows = self.read_rows()
        updated_rows = []
        for row in rows:
            if condition(row):
                row.update(new_data)
            updated_rows.append(row)

        self._write_all_rows(updated_rows)

    def delete_row(self, condition):
        """Удаляет строки, удовлетворяющие условию."""
        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"Файл {self.filename} не найден.")

        rows = self.read_rows()
        filtered_rows = [row for row in rows if not condition(row)]
        self._write_all_rows(filtered_rows)

    def _write_all_rows(self, rows):
        """Записывает все строки в CSV-файл."""
        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames, delimiter=';')
            writer.writeheader()
            writer.writerows(rows)

    def append_to_table(self, data):
        """
        Добавляет данные в существующую таблицу.
        Если файл не существует, создает его с заголовками на основе ключей данных.
        """
        if not os.path.exists(self.filename):
            # Если файл не существует, создаем его с заголовками
            if isinstance(data[0], dict):
                self.create_file(list(data[0].keys()))
            else:
                raise ValueError("Для создания файла данные должны быть переданы как словарь.")

        # Определяем заголовки, если они еще не определены
        if not self.fieldnames:
            self.fieldnames = list(data[0].keys()) if isinstance(data[0], dict) else None

        # Открываем файл для добавления данных
        with open(self.filename, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames, delimiter=';')
            if isinstance(data, dict):
                writer.writerow(data)
            elif isinstance(data, list):
                # Если данные переданы как список, преобразуем их в словарь
                writer.writerow(dict(zip(self.fieldnames, data)))
            else:
                raise ValueError("Данные должны быть либо словарем, либо списком.")

# Пример использования:

# csv_manager = CSVManager("example.csv")
#
# # Создание файла с заголовками (если файл не существует)
# if not os.path.exists("example.csv"):
#     csv_manager.create_file(["id", "name", "age"])
#
# # Добавление данных в таблицу
# data_to_add = [
#     {"id": "1", "name": "Alice", "age": "25"},
#     {"id": "2", "name": "Bob", "age": "30"},
#     ["3", "Charlie", "35"]  # Можно добавлять и списки
# ]
# csv_manager.append_to_table(data_to_add)
#
# # Чтение всех строк (для проверки)
# print(csv_manager.read_rows())
#
# # Обновление строки
# csv_manager.update_row(lambda row: row["id"] == "1", {"age": "26"})
#
# # Удаление строки
# csv_manager.delete_row(lambda row: row["id"] == "2")
#
# # Чтение всех строк после изменений
# print(csv_manager.read_rows())