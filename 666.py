import tkinter as tk
from tkinter import messagebox

# 创建主窗口
root = tk.Tk()
root.withdraw()  # 隐藏主窗口

# 弹出消息框显示 hello
messagebox.showinfo("提示", "hello")

# 销毁窗口
root.destroy()
