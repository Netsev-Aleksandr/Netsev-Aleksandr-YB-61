import json
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

from logic import find_records
from storage import load_records


def main() -> None:
    data_path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(data_path)
    except FileNotFoundError:
        records = []
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError, OSError) as exc:
        root_err = tk.Tk()
        root_err.withdraw()
        messagebox.showerror("Ошибка загрузки", str(exc))
        return

    root = tk.Tk()
    root.title("План посадки растений — Поиск")
    root.geometry("620x360")

    query_var = tk.StringVar()

    top_frame = ttk.Frame(root, padding=10)
    top_frame.pack(fill=tk.X)

    ttk.Label(top_frame, text="Поиск по названию:").pack(side=tk.LEFT)
    entry = ttk.Entry(top_frame, textvariable=query_var, width=32)
    entry.pack(side=tk.LEFT, padx=8)

    listbox = tk.Listbox(root, font=("TkDefaultFont", 10))
    listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

    def render_list(items: list[dict]) -> None:
        listbox.delete(0, tk.END)
        if not items:
            listbox.insert(tk.END, "Записей не найдено.")
            return
        for rec in sorted(items, key=lambda r: r["id"]):
            status = "Выполнена" if rec["completed"] else "Не выполнена"
            line = f"[{rec['id']}] {rec['title']} ({rec['category']}) — {rec['amount']} шт. [{status}]"
            listbox.insert(tk.END, line)

    def on_search() -> None:
        raw_query = query_var.get().strip()
        if not raw_query:
            render_list(records)
            return
        found = find_records(records, raw_query)
        render_list(found)

    ttk.Button(top_frame, text="Найти", command=on_search).pack(side=tk.LEFT)
    ttk.Button(top_frame, text="Показать все", command=lambda: render_list(records)).pack(side=tk.LEFT, padx=6)

    render_list(records)
    root.mainloop()


if __name__ == "__main__":
    main()
