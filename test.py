from tkinter import *


# hello mohamadreza

# salam
import random

# متغیر وضعیت بازی
# ---------------------
game_started = False
user_score = 0
computer_score = 0
# ---------------------
# تابع شروع بازی
# ---------------------
def start_game():
    global game_started
    game_started = True
    label_result.config(text="بازی شروع شد! انتخاب کن 🎮")


    



def bazi(entekhab_user):
        global game_started, user_score, computer_score

        if not game_started:
            label_result.config(text="لطفاً اول روی  ( شروع ) بزن!")
            return
        # انتخاب تصادفی کامپیوتر
        N = random.randint(1, 3)
        if N == 1:
            computer = "سنگ"
        elif N == 2:
            computer = "کاغذ"
        else:
            computer = "قیچی"

        # نمایش انتخاب‌ها
        lable.config(text=f"انتخاب شما: {entekhab_user}")
        lable2.config(text=f"انتخاب حریف: {computer}")

        if entekhab_user == computer:
            natije = "مساوی!"
        elif entekhab_user == "سنگ":
            if computer == "قیچی":
                natije = "بردی!"
                user_score += 1
            else:
                natije = "باختی!"
                computer_score += 1
        elif entekhab_user == "کاغذ":
            if computer == "سنگ":
                natije = "بردی!"
                user_score += 1
            else:
                natije = "باختی!"
                computer_score += 1
        elif entekhab_user == "قیچی":
            if computer == "کاغذ":
                natije = "بردی!"
                user_score += 1
            else:
                natije = "باختی!"
                computer_score += 1

        # بروزرسانی نمایش امتیاز
        label_user_score.config(text=str(user_score))
        label_computer_score.config(text=str(computer_score))

        label_result.config(text=natije)





win=Tk()
win.title("python app")
win.maxsize(500,510)
win.minsize(500,510)
# win.geometry("500x500")
# win.resizable(0,0)
win.config(bg="#3cd4cc")



lable2=Label(win,text="انتخاب حریف",bg="white",font="tahoma 16 bold",width=17,height=3)
lable2.place(x=269,y=10)

lable1=Label(win,text="VS",bg="white",fg="black",font="tahoma 16 bold",width=3,height=3)
lable1.place(x=230,y=10)

b=Button(win,text="سنگ",bd=5,bg="white",width=12,height=3,font="tahoma 14 bold",command=lambda: bazi("سنگ"))
b.place(x=337,y=100)

lable=Label(win,text="انتخاب شما",bg="white",font="tahoma 16 bold",width=17,height=3)
lable.place(x=5,y=10)

a=Button(win,text="کاغذ",bd=5,bg="white",width=12,height=3,font="tahoma 14 bold",command=lambda: bazi("کاغذ"))
a.place(x=170,y=100)

d=Button(win,text="قیچی",bd=5,bg="white",width=12,height=3,font="tahoma 14 bold",command=lambda: bazi("قیچی"))
d.place(x=4,y=100)



b=Frame(bg="white",width=250,height=150)
b.place(x=249,y=300)

lable1=Label(b,bg="#d92b2b",fg="black",font="tahoma 16 bold",width=18,height=5)
lable1.pack(padx=5,pady=5)

label_user_score = Label(b, text="0", bg="#d92b2b", fg="white", font="tahoma 26 bold")
label_user_score.place(x=115,y=45)

s=Frame(bg="white",width=250,height=150)
s.place(x=1,y=300)

lable5=Label(s,bg="#2b22db",fg="black",font="tahoma 16 bold",width=18,height=5)
lable5.pack(padx=5,pady=5)

label_computer_score = Label(s, text="0", bg="#2b22db", fg="white", font="tahoma 26 bold")
label_computer_score.place(x=115,y=45)




# برچسب نتیجه
label_result = Label(win, text="", bg="white", fg="black", font="tahoma 14 bold", width=41, height=2)
label_result.place(x=3, y=400)




e=Frame(bg="white",width=250,height=150)
e.place(x=249,y=200)

lable3=Label(e,text="امتیاز شما",bg="#d92b2b",fg="white",font="tahoma 16 bold",width=18,height=3)
lable3.pack(padx=5,pady=5)

f=Frame(win,bg="white",width=238,height=83)
f.place(x=1,y=200)



lable4=Label(f,text="امتیاز حریف",bg="#2b22db",fg="white",font="tahoma 16 bold",width=18,height=3)
lable4.pack(padx=5,pady=5)



t=Button(win,text="شروع",bd=5,bg="white",width=40,height=1,font="tahoma 14 bold",command=start_game)
t.place(x=3 ,y=450)


mainloop()
