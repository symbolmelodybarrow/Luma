name='LumaDesk'
accent='#c4afff'
hint='Имя установленной модели Ollama'

import tkinter as tk
from tkinter import filedialog, messagebox
import os, threading, queue, subprocess
from pathlib import Path

root = tk.Tk()
root.title(name)
root.geometry("850x550")
root.minsize(760,440)
bg = "#101421"
root.configure(bg=bg)
def label(value,size,color):
    tk.Label(root,text=value,bg=bg,fg=color,font=("Segoe UI",size,"bold")).pack(anchor="w",padx=24)
tk.Frame(root,height=20,bg=bg).pack()
label(name,23,accent)
label(hint,11,"#bcc8df")
field=tk.Entry(root,bg="#202b41",fg="white",insertbackground="white",relief="flat",font=("Segoe UI",13))
field.pack(fill="x",padx=24,pady=12,ipady=8)
bar=tk.Frame(root,bg=bg)
bar.pack(fill="x",padx=24)
out=tk.Text(root,bg="#171e30",fg="#e2e9ff",wrap="word",font=("Consolas",11),relief="flat",padx=16,pady=14,state="disabled")
out.pack(fill="both",expand=True,padx=24,pady=18)
def show(s,clear=True):
    out.config(state="normal")
    if clear: out.delete("1.0","end")
    out.insert("end",str(s)+"\n")
    out.see("end")
    out.config(state="disabled")
def button(title,fn):
    tk.Button(bar,text=title,command=fn,bg=accent,fg="#101421",font=("Segoe UI",10,"bold"),relief="flat",cursor="hand2",padx=12,pady=6).pack(side="left",padx=(0,8))
def change(s):
    if s:
        field.delete(0,"end")
        field.insert(0,s)
def run(fn,done=show):
    for b in bar.winfo_children(): b.config(state="disabled")
    field.config(state="disabled")
    q=queue.Queue()
    def worker():
        try: q.put((True,fn()))
        except Exception as e: q.put((False,str(e)))
    def poll():
        if q.empty(): return root.after(100,poll)
        ok,result=q.get()
        for b in bar.winfo_children(): b.config(state="normal")
        field.config(state="normal")
        if ok: done(result)
        else: show("Ошибка • "+result,False)
    threading.Thread(target=worker,daemon=True).start()
    poll()

import json,urllib.request
history=[]
change("qwen2.5:3b")
prompt=tk.Text(root,height=3,bg="#202b41",fg="white",insertbackground="white",font=("Segoe UI",11),relief="flat")
prompt.pack(fill="x",padx=24,pady=(0,16))
def ask(model,messages):
    data=json.dumps(dict(model=model,messages=messages,stream=False)).encode()
    with urllib.request.urlopen("http://127.0.0.1:11434/api/chat",data,timeout=180) as r:
        return json.load(r)["message"]["content"]
def send():
    s=prompt.get("1.0","end").strip()
    if not s or str(field["state"])=="disabled": return
    model=field.get().strip()
    user=dict(role="user",content=s)
    show("Вы • "+s,False)
    def finish(reply):
        history.extend([user,dict(role="assistant",content=reply)])
        show("AI • "+reply+"\n",False)
        if prompt.get("1.0","end").strip()==s: prompt.delete("1.0","end")
    run(lambda:ask(model,history[-12:]+[user]),finish)
def save():
    p=filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Text","*.txt")])
    if p: Path(p).write_text(out.get("1.0","end"),encoding="utf8")
button("Отправить",send)
button("Новый чат",lambda:(history.clear(),show("")))
button("Сохранить",save)
prompt.bind("<Control-Return>",lambda e:(send(),"break")[1])
show("Запусти Ollama и загрузи модель командой ollama pull qwen2.5:3b\nВведи вопрос внизу и нажми Ctrl+Enter.")
prompt.focus()

root.mainloop()
