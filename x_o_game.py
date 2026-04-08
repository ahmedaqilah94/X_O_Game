import tkinter as tk
import glob
import random

def load_game_assets(button, category):
    if button not in btns:
        return
    else:
        files = glob.glob(f'characters/{category}.png')
        file = files[0]
        img = tk.PhotoImage(file=file)
        button.config(image=img,height=125,width=130,relief="flat",bg="cyan")
        button.image = img

def pc_choice():
    user_win()
    rand_btn = random.choice(btns)
    load_game_assets(rand_btn, "o")
    pc_trys.append(rand_btn)
    pc_win()
    btns.remove(rand_btn)
    
def press_bt1():
    load_game_assets(bt1, "x")
    btns.remove(bt1)
    user_trys.append(bt1)
    pc_choice()

def press_bt2():
    load_game_assets(bt2, "x")
    btns.remove(bt2)
    user_trys.append(bt2)
    pc_choice()

def press_bt3():
    load_game_assets(bt3, "x")
    btns.remove(bt3)
    user_trys.append(bt3)
    pc_choice()

def press_bt4():
    load_game_assets(bt4, "x")
    btns.remove(bt4)
    user_trys.append(bt4)
    pc_choice()

def press_bt5():
    load_game_assets(bt5, "x")
    btns.remove(bt5)
    user_trys.append(bt5)
    pc_choice()

def press_bt6():
    load_game_assets(bt6, "x")
    btns.remove(bt6)
    user_trys.append(bt6)
    pc_choice()

def press_bt7():
    load_game_assets(bt7, "x")
    btns.remove(bt7)
    user_trys.append(bt7)
    pc_choice()

def press_bt8():
    load_game_assets(bt8, "x")
    btns.remove(bt8)
    user_trys.append(bt8)
    pc_choice()

def press_bt9():
    load_game_assets(bt9, "x")
    btns.remove(bt9)
    user_trys.append(bt9)
    pc_choice()

def add_pc_score():
  global pc_score
  pc_score +=1
  lbl_score.config(text=f"Your score: {user_score} Computer score: {pc_score}")
  lbl_result.config(text="O wins")
  
def add_user_score():
  global user_score
  user_score +=1
  lbl_score.config(text=f"Your score: {user_score} Computer score: {pc_score}")
  lbl_result.config(text="X wins")

def pc_win():
    if all(b in pc_trys for b in (bt1, bt5,bt9)):
        add_pc_score()
        bt1.config(bg="yellow")
        bt5.config(bg="yellow")
        bt9.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt3, bt5,bt7)):
        add_pc_score()
        bt3.config(bg="yellow")
        bt5.config(bg="yellow")
        bt7.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt1, bt2,bt3)):
        add_pc_score()
        bt1.config(bg="yellow")
        bt2.config(bg="yellow")
        bt3.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt4, bt5,bt6)):
        add_pc_score()
        bt4.config(bg="yellow")
        bt5.config(bg="yellow")
        bt6.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt7, bt8,bt9)):
        add_pc_score()
        bt7.config(bg="yellow")
        bt8.config(bg="yellow")
        bt9.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt1, bt4,bt7)):
        add_pc_score()
        bt1.config(bg="yellow")
        bt4.config(bg="yellow")
        bt7.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt2, bt5,bt8)):
        add_pc_score()
        bt2.config(bg="yellow")
        bt5.config(bg="yellow")
        bt8.config(bg="yellow")
        btns.clear()
    elif all(b in pc_trys for b in (bt3, bt6,bt9)):
        add_pc_score()
        bt3.config(bg="yellow")
        bt6.config(bg="yellow")
        bt9.config(bg="yellow")
        btns.clear()

def user_win():
    if all(b in user_trys for b in (bt1, bt5,bt9)):
        add_user_score()
        bt1.config(bg="yellow")
        bt5.config(bg="yellow")
        bt9.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt3, bt5,bt7)):
        add_user_score()
        bt3.config(bg="yellow")
        bt5.config(bg="yellow")
        bt7.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt1, bt2,bt3)):
        add_user_score()
        bt1.config(bg="yellow")
        bt2.config(bg="yellow")
        bt3.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt4, bt5,bt6)):
        add_user_score()
        bt4.config(bg="yellow")
        bt5.config(bg="yellow")
        bt6.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt7, bt8,bt9)):
        add_user_score()
        bt7.config(bg="yellow")
        bt8.config(bg="yellow")
        bt9.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt1, bt4,bt7)):
        add_user_score()
        bt1.config(bg="yellow")
        bt4.config(bg="yellow")
        bt7.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt2, bt5,bt8)):
        add_user_score()
        bt2.config(bg="yellow")
        bt5.config(bg="yellow")
        bt8.config(bg="yellow")
        btns.clear()
    elif all(b in user_trys for b in (bt3, bt6,bt9)):
        add_user_score()
        bt3.config(bg="yellow")
        bt6.config(bg="yellow")
        bt9.config(bg="yellow")
        btns.clear()
        
    elif len(user_trys)+ len(pc_trys) == 9:
        lbl_result.config(text="Tie, no Winner")
        for btn in all_btns:
            btn.config(bg="red",state="disabled")

def reset():
    for btn in all_btns:
        btns.append(btn)
        load_game_assets(btn, "non")
        btn.config(bg="white",relief="groove")
        

    pc_trys.clear()
    user_trys.clear()
    lbl_result.config(text=" ")

window = tk.Tk()
window.geometry("500x600")
window.title("X  vs  O")

frame1=tk.Frame(master=window,height=50,width=100,bg="skyblue")
frame1.pack(pady=5)
frame2=tk.Frame(master=window,bg="skyblue")
frame2.pack(pady=5)

btn_reset = tk.Button(master=frame1,command=reset,text="Reset",height=3,width=15,font=("Arial", 10, "bold"))
btn_reset.grid(column=0,row=3,pady=5)

lbl_score=tk.Label(master=frame1,text="Your score: 0 Computer score: 0",bg="skyblue",font=("Arial", 10, "bold"))
lbl_score.grid(column=0,row=0)
lbl_result=tk.Label(master=frame1,text=" ",width=36,bg="skyblue",font=("Arial", 15, "bold"))
lbl_result.grid(column=0,row=1)

bt1 = tk.Button(master=frame2,command=press_bt1,height=8,width=18,bg="white",relief="groove")
bt1.grid(column=0,row=0,padx=5,pady=5)
bt2 = tk.Button(master=frame2,command=press_bt2,height=8,width=18,bg="white",relief="groove")
bt2.grid(column=1,row=0,padx=5,pady=5)
bt3 = tk.Button(master=frame2,command=press_bt3,height=8,width=18,bg="white",relief="groove")
bt3.grid(column=2,row=0,padx=5,pady=5)
bt4 = tk.Button(master=frame2,command=press_bt4,height=8,width=18,bg="white",relief="groove")
bt4.grid(column=0,row=1,padx=5,pady=5)
bt5 = tk.Button(master=frame2,command=press_bt5,height=8,width=18,bg="white",relief="groove")
bt5.grid(column=1,row=1,padx=5,pady=5)
bt6 = tk.Button(master=frame2,command=press_bt6,height=8,width=18,bg="white",relief="groove")
bt6.grid(column=2,row=1,padx=5,pady=5)
bt7 = tk.Button(master=frame2,command=press_bt7,height=8,width=18,bg="white",relief="groove")
bt7.grid(column=0,row=2,padx=5,pady=5)
bt8 = tk.Button(master=frame2,command=press_bt8,height=8,width=18,bg="white",relief="groove")
bt8.grid(column=1,row=2,padx=5,pady=5)
bt9 = tk.Button(master=frame2,command=press_bt9,height=8,width=18,bg="white",relief="groove")
bt9.grid(column=2,row=2,padx=5,pady=5)

pc_score = 0
user_score = 0
all_btns=[bt1,bt2,bt3,bt4,bt5,bt6,bt7,bt8,bt9]
btns = [bt1,bt2,bt3,bt4,bt5,bt6,bt7,bt8,bt9]
pc_trys = []
user_trys = []

window.mainloop()