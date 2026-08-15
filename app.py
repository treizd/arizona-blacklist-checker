import tkinter as tk
from tkinter import ttk, messagebox
import asyncio
from config import APP_NAME, VERSION, AUTHOR
from blacklist_parser import main

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

def start():
    global root
    root = tk.Tk()
    root.title(f"{APP_NAME} [v{VERSION}] | {AUTHOR}")
    root.resizable(False, False)
    
    width = 400
    height = 200
    
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    
    root.geometry(f"{width}x{height}+{x}+{y}")

def main_page():
    global xfuser_entry, xftfatrust_entry, status_label, get_actual_button

    frame = ttk.Frame(root)
    frame.pack(fill="both", expand=True)
    
    xfuser_label = ttk.Label(
        frame,
        text="Введите xf_user:",
        font=("Arial", 11)
    )
    xfuser_label.pack(pady=7)
    
    xfuser_entry = ttk.Entry(frame)
    xfuser_entry.pack(pady=7)
    
    xftfatrust_label = ttk.Label(
        frame,
        text="Введите xf_tfa_trust:",
        font=("Arial", 11)
    )
    xftfatrust_label.pack(pady=7)
    
    xftfatrust_entry = ttk.Entry(frame)
    xftfatrust_entry.pack(pady=7)

    status_label = ttk.Label(
        frame,
        text="Ожидание...",
        font=("Arial", 8)
    )
    status_label.pack(pady=3)
    
    get_actual_button = ttk.Button(
        frame,
        command=on_click,
        text="Обновить базу ЧС"
    )
    get_actual_button.pack(pady=7)

def on_click():
    asyncio.ensure_future(get_actual(), loop=loop)

async def get_actual():
    messagebox.showinfo("Ожидайте", "🕒 Процесс запущен")

    get_actual_button.config(state=tk.DISABLED)
    status_label.config(text="🕒 Процесс запущен")

    result = await main(xfuser_entry.get(), xftfatrust_entry.get())

    if result[0] is True:
        status_label.config(text="✅ База успешно обновлена.")
        messagebox.showinfo("Успешно.", "✅ База успешно обновлена")
        get_actual_button.config(state=tk.NORMAL)
    else:
        status_label.config(text="❌ Ошибка")
        messagebox.showerror("Ошибка", f"❌ {result[1]}")
        get_actual_button.config(state=tk.NORMAL)

def CopyPaste(e):
    if e.keycode == 86 and e.keysym != 'v':
        e.widget.event_generate('<<Paste>>')
    elif e.keycode == 67 and e.keysym != 'c':
        e.widget.event_generate('<<Copy>>')
    elif e.keycode == 88 and e.keysym != 'x':
        e.widget.event_generate('<<Cut>>')
    elif e.keycode == 67 and e.keysym == 'с':
        e.widget.event_generate('<<Copy>>')
    elif e.keycode == 77 and e.keysym == 'м':
        e.widget.event_generate('<<Paste>>')
    elif e.keycode == 65 and e.keysym != 'a':
        e.widget.event_generate('<<SelectAll>>')
    elif e.keycode == 65 and e.keysym == 'ф':
        e.widget.event_generate('<<SelectAll>>')

def _run_tasks():
    try: loop.run_until_complete(asyncio.sleep(0)) 
    except: pass
    root.after(10, _run_tasks)

start()
main_page()
root.bind("<Control-Key>", CopyPaste)
root.after(10, _run_tasks)
root.mainloop()