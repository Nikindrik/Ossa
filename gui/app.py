import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

import requests


class CodeAnalyzerApp:
    """Графическое приложение для тестирования анализатора кода.

    Позволяет вводить код, отправлять его на анализ
    через API и просматривать результаты.
    """

    def __init__(self, root):
        """Инициализация главного окна приложения.

        Args:
            root (tk.Tk): Корневое окно Tkinter.
        """
        self.root = root
        self.root.title("Анализатор кода")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        self._setup_ui()
        self.api_url = "http://localhost:5000/analyze"

    def _setup_ui(self):
        """Настройка пользовательского интерфейса."""
        self._create_menu()
        self._create_input_section()
        self._create_output_section()
        self._create_status_bar()

    def _create_menu(self):
        """Создание меню приложения."""
        menubar = tk.Menu(self.root)

        # Меню "Файл"
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Очистить", command=self.clear_all)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)

        # Меню "Помощь"
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="О программе", command=self.show_about)
        menubar.add_cascade(label="Помощь", menu=help_menu)

        self.root.config(menu=menubar)

    def _create_input_section(self):
        """Создание секции для ввода кода."""
        input_frame = ttk.LabelFrame(
            self.root, text="Исходный код", padding=10
        )
        input_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.code_input = scrolledtext.ScrolledText(
            input_frame, wrap=tk.WORD, font=("Courier New", 10), height=15
        )
        self.code_input.pack(fill=tk.BOTH, expand=True)

        # Кнопки управления
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill=tk.X, pady=(5, 0))

        analyze_btn = ttk.Button(
            button_frame, text="Анализировать код", command=self.analyze_code
        )
        analyze_btn.pack(side=tk.LEFT, padx=(0, 5))

        clear_btn = ttk.Button(
            button_frame, text="Очистить", command=self.clear_input
        )
        clear_btn.pack(side=tk.LEFT)

    def _create_output_section(self):
        """Создание секции для вывода результатов."""
        output_frame = ttk.LabelFrame(
            self.root, text="Результаты анализа", padding=10
        )
        output_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Notebook для вкладок с результатами
        self.notebook = ttk.Notebook(output_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        # Вкладка с токенами
        tokens_tab = ttk.Frame(self.notebook)
        self.tokens_output = scrolledtext.ScrolledText(
            tokens_tab,
            wrap=tk.WORD,
            font=("Courier New", 10),
            state="disabled",
        )
        self.tokens_output.pack(fill=tk.BOTH, expand=True)
        self.notebook.add(tokens_tab, text="Токены")

        # Вкладка с результатами анализа
        results_tab = ttk.Frame(self.notebook)
        self.results_output = scrolledtext.ScrolledText(
            results_tab,
            wrap=tk.WORD,
            font=("Courier New", 10),
            state="disabled",
        )
        self.results_output.pack(fill=tk.BOTH, expand=True)
        self.notebook.add(results_tab, text="Результаты")

    def _create_status_bar(self):
        """Создание статусной строки."""
        self.status_var = tk.StringVar()
        self.status_var.set("Готово")
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W,
        )
        status_bar.pack(fill=tk.X, padx=5, pady=5)

    def analyze_code(self):
        """Отправка кода на анализ и обработка результатов."""
        code = self.code_input.get("1.0", tk.END).strip()
        if not code:
            messagebox.showwarning(
                "Пустой ввод", "Пожалуйста, введите код для анализа"
            )
            return

        self.status_var.set("Анализ кода...")
        self.root.update()

        try:
            response = requests.post(
                self.api_url, json={"code": code}, timeout=10
            )
            response.raise_for_status()
            self._display_results(response.json())
            self.status_var.set("Анализ завершен")
        except requests.exceptions.RequestException as e:
            messagebox.showerror(
                "Ошибка", f"Не удалось выполнить запрос: {str(e)}"
            )
            self.status_var.set("Ошибка при анализе")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
            self.status_var.set("Ошибка")

    def _display_results(self, results):
        """Отображение результатов анализа.

        Args:
            results (dict): Словарь с результатами анализа.
        """
        # Очищаем предыдущие результаты
        self.tokens_output.config(state="normal")
        self.tokens_output.delete("1.0", tk.END)
        self.results_output.config(state="normal")
        self.results_output.delete("1.0", tk.END)

        # Выводим таблицу токенов
        if "tokens_table" in results:
            self.tokens_output.insert(tk.END, results["tokens_table"])
        else:
            self.tokens_output.insert(tk.END, "Таблица токенов недоступна")

        # Выводим результаты анализа
        output_text = []
        if "lexical" in results:
            output_text.append(f"Лексический анализ: {results['lexical']}\n")
        if "syntax" in results:
            output_text.append(f"Синтаксический анализ: {results['syntax']}\n")
        if "semantic" in results:
            output_text.append(
                f"Семантический анализ: {results['semantic']}\n"
            )

        self.results_output.insert(tk.END, "".join(output_text))

        # Блокируем редактирование
        self.tokens_output.config(state="disabled")
        self.results_output.config(state="disabled")

    def clear_input(self):
        """Очистка поля ввода кода."""
        self.code_input.delete("1.0", tk.END)

    def clear_all(self):
        """Очистка всех полей."""
        self.clear_input()
        self.tokens_output.config(state="normal")
        self.tokens_output.delete("1.0", tk.END)
        self.tokens_output.config(state="disabled")
        self.results_output.config(state="normal")
        self.results_output.delete("1.0", tk.END)
        self.results_output.config(state="disabled")
        self.status_var.set("Готово")

    def show_about(self):
        """Отображение информации о программе."""
        about_text = (
            "Анализатор кода\n\n"
            "Клиентское приложение для тестирования лексического,\n"
            "синтаксического и семантического анализаторов.\n\n"
            "Версия 1.0"
        )
        messagebox.showinfo("О программе", about_text)


def main():
    """Основная функция для запуска приложения."""
    root = tk.Tk()
    CodeAnalyzerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
