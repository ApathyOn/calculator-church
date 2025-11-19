import tkinter as tk
from tkinter import ttk, messagebox
from app import church
from app.db import HistoryDB

OPS = ['+', '-', '*', '^', '//', '%']

class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Калькулятор с кодированием Чёрча — расширенная версия')
        self.geometry('700x500')

        self.db = HistoryDB()

        frame = ttk.Frame(self, padding=12)
        frame.pack(fill='both', expand=True)

        row = 0
        ttk.Label(frame, text='Первое целое (например, -3):').grid(column=0, row=row, sticky='w')
        self.a_var = tk.StringVar(value='2')
        ttk.Entry(frame, textvariable=self.a_var, width=12).grid(column=1, row=row)

        row += 1
        ttk.Label(frame, text='Операция:').grid(column=0, row=row, sticky='w')
        self.op_var = tk.StringVar(value=OPS[0])
        ttk.Combobox(frame, values=OPS, textvariable=self.op_var, width=10, state='readonly').grid(column=1, row=row)

        row += 1
        ttk.Label(frame, text='Второе целое (например, -1):').grid(column=0, row=row, sticky='w')
        self.b_var = tk.StringVar(value='3')
        ttk.Entry(frame, textvariable=self.b_var, width=12).grid(column=1, row=row)

        row += 1
        ttk.Button(frame, text='Вычислить', command=self.calculate).grid(column=0, row=row, pady=8)
        

        row += 1
        ttk.Label(frame, text='Результат и шаги вычислений:').grid(column=0, row=row, sticky='nw')
        self.result_text = tk.Text(frame, height=10, width=80)
        self.result_text.grid(column=0, row=row+1, columnspan=4)

        row += 2
        ttk.Label(frame, text='История (последние 50):').grid(column=0, row=row, sticky='w')
        self.history_list = tk.Listbox(frame, width=100, height=10)
        self.history_list.grid(column=0, row=row+1, columnspan=4)

        self.load_history()

    def log(self, msg):
        self.result_text.insert(tk.END, msg + '\n')
        self.result_text.see(tk.END)

    def calculate(self):
        self.result_text.delete('1.0', tk.END)
        try:
            a = int(self.a_var.get())
            b = int(self.b_var.get())
        except ValueError:
            messagebox.showerror('Ошибка ввода', 'Введите корректные целые числа')
            return

        op = self.op_var.get()
        try:
            cres = church.compute_by_symbol(a, op, b, log_callback=self.log)
            result_int = church.to_int(cres)
            expr = f"{a} {op} {b}"
            self.result_text.insert(tk.END, f"\nИтог: {expr} = {result_int}\n")
            self.db.add(expr, str(result_int))
            self.load_history()
        except Exception as e:
            messagebox.showerror('Ошибка вычисления', str(e))

    def load_history(self):
        self.history_list.delete(0, tk.END)
        rows = self.db.last(50)
        for r in rows:
            self.history_list.insert(tk.END, f"[{r[0]}] {r[1]} = {r[2]} @ {r[3]}")

    def on_close(self):
        self.db.close()
        self.destroy()

if __name__ == '__main__':
    app = CalculatorApp()
    app.protocol('WM_DELETE_WINDOW', app.on_close)
    app.mainloop()