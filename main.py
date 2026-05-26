import json
import os
import tkinter as tk
from tkinter import messagebox, ttk


class BookTrackerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Book Tracker (Трекер прочитанных книг)")
        self.root.geometry("650x500")

        # Имя файла для сохранения данных (Пункт 4)
        self.file_name = "books.json"
        self.books = self.load_data()

        # Создание элементов интерфейса
        self.create_widgets()
        # Показ начальных данных в таблице
        self.update_table(self.books)

    def create_widgets(self):
        # --- Блок формы для ввода (Пункт 1) ---
        form_frame = tk.LabelFrame(self.root, text="Добавить новую книгу")
        form_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(form_frame, text="Название книги:").grid(
            row=0, column=0, padx=5, pady=5, sticky="e"
        )
        self.title_entry = tk.Entry(form_frame, width=30)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Автор:").grid(
            row=0, column=2, padx=5, pady=5, sticky="e"
        )
        self.author_entry = tk.Entry(form_frame, width=30)
        self.author_entry.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Жанр:").grid(
            row=1, column=0, padx=5, pady=5, sticky="e"
        )
        self.genre_entry = tk.Entry(form_frame, width=30)
        self.genre_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Кол-во страниц:").grid(
            row=1, column=2, padx=5, pady=5, sticky="e"
        )
        self.pages_entry = tk.Entry(form_frame, width=30)
        self.pages_entry.grid(row=1, column=3, padx=5, pady=5)

        # Кнопка добавления (Пункт 2)
        add_btn = tk.Button(
            form_frame, text="Добавить книгу", command=self.add_book
        )
        add_btn.grid(row=2, column=0, columnspan=4, pady=10)

        # --- Блок фильтрации (Пункт 3) ---
        filter_frame = tk.LabelFrame(self.root, text="Фильтрация")
        filter_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(filter_frame, text="Жанр:").grid(row=0, column=0, padx=5, pady=5)
        self.filter_genre_entry = tk.Entry(filter_frame, width=15)
        self.filter_genre_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(filter_frame, text="Страниц больше чем:").grid(
            row=0, column=2, padx=5, pady=5
        )
        self.filter_pages_entry = tk.Entry(filter_frame, width=10)
        self.filter_pages_entry.grid(row=0, column=3, padx=5, pady=5)

        filter_btn = tk.Button(
            filter_frame, text="Применить фильтр", command=self.apply_filter
        )
        filter_btn.grid(row=0, column=4, padx=5, pady=5)

        reset_btn = tk.Button(
            filter_frame, text="Сбросить", command=self.reset_filter
        )
        reset_btn.grid(row=0, column=5, padx=5, pady=5)

        # --- Таблица вывода списка книг (Пункт 2) ---
        table_frame = tk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columns = ("title", "author", "genre", "pages")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")

        self.tree.heading("title", text="Название")
        self.tree.heading("author", text="Автор")
        self.tree.heading("genre", text="Жанр")
        self.tree.heading("pages", text="Страницы")

        self.tree.column("title", width=200)
        self.tree.column("author", width=150)
        self.tree.column("genre", width=100)
        self.tree.column("pages", width=80)

        self.tree.pack(fill="both", expand=True)

    # --- Работа с JSON файлом (Пункт 4) ---
    def load_data(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r", encoding="utf-8") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def save_data(self):
        with open(self.file_name, "w", encoding="utf-8") as f:
            json.dump(self.books, f, ensure_ascii=False, indent=4)

    # --- Добавление книги и валидация (Пункт 5) ---
    def add_book(self):
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        genre = self.genre_entry.get().strip()
        pages_raw = self.pages_entry.get().strip()

        # Проверка: поля не должны быть пустыми
        if not title or not author or not genre or not pages_raw:
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
            return

        # Проверка: количество страниц должно быть числом
        if not pages_raw.isdigit():
            messagebox.showerror(
                "Ошибка", "Количество страниц должно быть целым числом!"
            )
            return

        # Создание структуры новой книги
        new_book = {
            "title": title,
            "author": author,
            "genre": genre,
            "pages": int(pages_raw),
        }
        self.books.append(new_book)

        # Сохранение данных и обновление таблицы
        self.save_data()
        self.update_table(self.books)

        # Очистка текстовых полей ввода
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.pages_entry.delete(0, tk.END)

    def update_table(self, data_list):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for book in data_list:
            self.tree.insert(
                "",
                tk.END,
                values=(book["title"], book["author"], book["genre"], book["pages"]),
            )

    # --- Реализация фильтрации (Пункт 3) ---
    def apply_filter(self):
        f_genre = self.filter_genre_entry.get().strip().lower()
        f_pages = self.filter_pages_entry.get().strip()

        filtered_list = self.books

        # Фильтр по жанру
        if f_genre:
            filtered_list = [
                b for b in filtered_list if f_genre in b["genre"].lower()
            ]

        # Фильтр по количеству страниц (например, больше 200)
        if f_pages:
            if f_pages.isdigit():
                filtered_list = [
                    b for b in filtered_list if b["pages"] > int(f_pages)
                ]
            else:
                messagebox.showwarning(
                    "Внимание", "Фильтр страниц должен быть числом!"
                )
                return

        self.update_table(filtered_list)

    def reset_filter(self):
        self.filter_genre_entry.delete(0, tk.END)
        self.filter_pages_entry.delete(0, tk.END)
        self.update_table(self.books)


if __name__ == "__main__":
    root = tk.Tk()
    app = BookTrackerApp(root)
    root.mainloop()
