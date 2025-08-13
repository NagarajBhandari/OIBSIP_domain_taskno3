# main_tk.py
import tkinter as tk
from tkinter import ttk, messagebox
from password_utils import Options, generate_password, estimate_strength

def on_generate():
    try:
        length = int(length_var.get())
        count = int(count_var.get())
        opts = Options(
            length=length,
            use_lower=var_lower.get(),
            use_upper=var_upper.get(),
            use_digits=var_digits.get(),
            use_symbols=var_symbols.get(),
            exclude_chars=entry_exclude.get(),
            avoid_ambiguous=var_ambiguous.get(),
            ensure_each_selected_type=var_ensure.get(),
            count=count
        )
        passwords = generate_password(opts)
        listbox.delete(0, tk.END)
        for pw in passwords:
            listbox.insert(tk.END, f"{pw}    [{estimate_strength(pw)}]")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def copy_selected():
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Copy", "Select a password to copy.")
        return
    pw_with_meta = listbox.get(sel[0])
    pw = pw_with_meta.split()[0]
    root.clipboard_clear()
    root.clipboard_append(pw)
    messagebox.showinfo("Copied", "Password copied to clipboard.")

root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("640x480")
root.resizable(False, False)
frm = ttk.Frame(root, padding=16)
frm.pack(fill=tk.BOTH, expand=True)

# Options frame
opt_frame = ttk.LabelFrame(frm, text="Options", padding=12)
opt_frame.grid(row=0, column=0, sticky="nw", padx=8, pady=8)

length_var = tk.StringVar(value="16")
count_var = tk.StringVar(value="3")
var_lower = tk.BooleanVar(value=True)
var_upper = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)
var_ambiguous = tk.BooleanVar(value=True)
var_ensure = tk.BooleanVar(value=True)

ttk.Label(opt_frame, text="Length:").grid(row=0, column=0, sticky="w")
ttk.Entry(opt_frame, textvariable=length_var, width=6).grid(row=0, column=1, sticky="w", padx=6)
ttk.Label(opt_frame, text="Count:").grid(row=0, column=2, sticky="w")
ttk.Entry(opt_frame, textvariable=count_var, width=6).grid(row=0, column=3, sticky="w", padx=6)

ttk.Checkbutton(opt_frame, text="Lowercase", variable=var_lower).grid(row=1, column=0, sticky="w")
ttk.Checkbutton(opt_frame, text="Uppercase", variable=var_upper).grid(row=1, column=1, sticky="w")
ttk.Checkbutton(opt_frame, text="Digits", variable=var_digits).grid(row=1, column=2, sticky="w")
ttk.Checkbutton(opt_frame, text="Symbols", variable=var_symbols).grid(row=1, column=3, sticky="w")
ttk.Checkbutton(opt_frame, text="Avoid ambiguous (i l 1 O 0)", variable=var_ambiguous).grid(row=2, column=0, columnspan=2, sticky="w")
ttk.Checkbutton(opt_frame, text="Ensure each selected type present", variable=var_ensure).grid(row=2, column=2, columnspan=2, sticky="w")

ttk.Label(opt_frame, text="Exclude characters:").grid(row=3, column=0, sticky="w", pady=(8,0))
entry_exclude = ttk.Entry(opt_frame, width=28)
entry_exclude.grid(row=3, column=1, columnspan=3, sticky="w", pady=(8,0))

# Buttons
btn_frame = ttk.Frame(frm)
btn_frame.grid(row=1, column=0, sticky="w", padx=8)
ttk.Button(btn_frame, text="Generate", command=on_generate).grid(row=0, column=0, padx=6, pady=8)
ttk.Button(btn_frame, text="Copy Selected", command=copy_selected).grid(row=0, column=1, padx=6, pady=8)

# Results frame
res_frame = ttk.LabelFrame(frm, text="Generated Passwords", padding=12)
res_frame.grid(row=0, column=1, rowspan=3, sticky="nsew", padx=8, pady=8)
frm.columnconfigure(1, weight=1)
listbox = tk.Listbox(res_frame, font=("Consolas", 11), width=36, height=18)
listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scroll = ttk.Scrollbar(res_frame, orient=tk.VERTICAL, command=listbox.yview)
scroll.pack(side=tk.RIGHT, fill=tk.Y)
listbox.config(yscrollcommand=scroll.set)

root.mainloop()
