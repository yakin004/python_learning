import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import wikipedia
import wikipedia.exceptions
import itertools

PYTHON_CONCEPTS = {
    'list': "In Python, a list is a collection of items that is ordered and changeable. Example: my_list = [1, 2, 3]",
    'tuple': "A tuple is similar to a list but is immutable (cannot be changed). Example: my_tuple = (1, 2, 3)",
    'dictionary': "A Python dictionary is a collection of key-value pairs. Example: my_dict = {'a': 1, 'b': 2}",
    'function': "A function is a block of code that performs a specific task. Example:\ndef greet(name):\n    print('Hello,', name)",
    'for loop': "A 'for' loop is used to iterate over a sequence.\nExample:\nfor i in [1, 2, 3]:\n    print(i)",
    'if statement': "An 'if' statement is used for conditional execution.\nExample:\nif x > 0:\n    print('Positive')",
    'input': "Use input() to get user input. Example:\nname = input('Enter your name: ')",
    'class': "A class is used for Object-Oriented programming in Python. Example:\nclass Dog:\n    def _init_(self, name):\n        self.name = name",
    'exception': "Exceptions are errors detected during execution. Use try-except to handle them.\nExample:\ntry:\n    x = 1 / 0\nexcept ZeroDivisionError:\n    print('Cannot divide by zero!')",
}

def concept_explanation(query):
    q = query.lower()
    for key, expl in PYTHON_CONCEPTS.items():
        if key in q:
            return expl
    return None

def get_answer():
    query = entry.get().strip()
    output_box.config(state='normal')
    output_box.delete('1.0', tk.END)
    if not query:
        messagebox.showwarning("No input", "Please enter a Python question or concept.")
        output_box.config(state='disabled')
        return
    expl = concept_explanation(query)
    if expl:
        output_box.insert(tk.END, f"📝 Explanation:\n{expl}\n")
        output_box.config(state='disabled')
        return
    try:
        result = wikipedia.summary(query, sentences=2)
        output_box.insert(tk.END, "🌐 Wikipedia Says:\n")
        output_box.insert(tk.END, result)
    except wikipedia.exceptions.DisambiguationError as e:
        output_box.insert(tk.END, f"Ambiguous query. Choose one of these:\n{', '.join(e.options[:5])}")
    except wikipedia.exceptions.PageError:
        output_box.insert(tk.END, "Sorry, no information found for your query.")
    except Exception as error:
        output_box.insert(tk.END, f"An error occurred: {error}")
    output_box.config(state='disabled')

def clear_text():
    entry.delete(0, tk.END)
    output_box.config(state='normal')
    output_box.delete('1.0', tk.END)
    output_box.config(state='disabled')

def show_help():
    help_text = (
        "💡 Type a Python concept (e.g., 'list', 'for loop', 'class'),\n"
        "or ask a question like:\n"
        "- 'How do I make a list in Python?'\n"
        "- 'What is a function in Python?'\n"
        "- 'Explain tuple'\n\n"
        "The assistant will give an easy explanation. For other topics, it will try Wikipedia."
    )
    messagebox.showinfo("How to Use the Assistant", help_text)

# ---- Animated Dark Gradient Background ----
root = tk.Tk()
root.title("Python Learning Assistant")
root.geometry("670x560")
root.resizable(False, False)

# Multi-stop dark gradient palette for animation
gradient_palette = [
    ("#232526", "#0f2027"),
    ("#0f2027", "#2c5364"),
    ("#232526", "#414345"),
    ("#28313b", "#485563"),
    ("#232526", "#134e5e"),
    ("#000428", "#004e92"),
    ("#232526", "#2b5876"),
    ("#232526", "#1e3c72"),
]
palette_cycle = itertools.cycle(gradient_palette)

canvas_bg = tk.Canvas(root, width=670, height=560, highlightthickness=0)
canvas_bg.place(x=0, y=0, relwidth=1, relheight=1)

def animate_bg():
    color1, color2 = next(palette_cycle)
    for i in range(560):
        blend = i/559
        r = int(int(color1[1:3],16)*(1-blend) + int(color2[1:3],16)*blend)
        g = int(int(color1[3:5],16)*(1-blend) + int(color2[3:5],16)*blend)
        b = int(int(color1[5:7],16)*(1-blend) + int(color2[5:7],16)*blend)
        line_color = f'#{r:02x}{g:02x}{b:02x}'
        canvas_bg.create_line(0, i, 670, i, fill=line_color)
    root.after(1150, animate_bg)
animate_bg()

# -- Dark Card Layout (centered) --
main_frame = tk.Frame(root, bg="#181c22", bd=3, relief="ridge")
main_frame.place(relx=0.5, rely=0.5, anchor="center", width=520, height=420)

title_label = tk.Label(main_frame, text="🐍 Python Learning Assistant", font=('Segoe UI', 20, 'bold'),
                       fg="#f5ba79", bg="#181c22")
title_label.pack(pady=18)

entry_label = tk.Label(main_frame, text="Your question or concept:", font=("Arial", 13),
                       bg="#181c22", fg="#bde5f8", anchor="w")
entry_label.pack(fill="x", padx=30)

entry = ttk.Entry(main_frame, width=38, font=('Consolas', 13))
entry.pack(pady=(2,6), padx=30)

help_btn = ttk.Button(main_frame, text="?", width=2, command=show_help)
help_btn.place(x=450, y=61)

btn_frame = tk.Frame(main_frame, bg="#181c22")
btn_frame.pack(pady=6)
ask_btn = ttk.Button(btn_frame, text="Get Answer", command=get_answer)
ask_btn.grid(row=0, column=0, padx=11)
clear_btn = ttk.Button(btn_frame, text="Clear", command=clear_text)
clear_btn.grid(row=0, column=1, padx=11)
exit_btn = ttk.Button(btn_frame, text="Exit", command=root.quit)
exit_btn.grid(row=0, column=2, padx=11)

output_label = tk.Label(main_frame, text="Assistant Output:", font=('Arial', 12, 'bold'),
                        anchor="w", bg="#181c22", fg="#ffe099")
output_label.pack(fill="x", padx=30, pady=(6,0))

output_box = scrolledtext.ScrolledText(main_frame, font=('Consolas', 12), wrap="word",
                height=10, width=56, bg="#242934", fg="#fcfffa",
                state='disabled', relief='ridge', borderwidth=2)
output_box.pack(padx=18, pady=10)

root.mainloop()
