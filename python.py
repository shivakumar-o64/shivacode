import tkinter as tk

root =tk.Tk()
root.title("REPOSITORY")
root.geometry("100x200")
tk.Button(root,text="CLICK ME",command=lambda:print("THIS IS MY FIRST REPOSITORY")).pack()
root.mainloop()