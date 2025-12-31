#CALCULATOR
import math
import tkinter
from tkinter import *
from tkinter import ttk

#-------------------------------------------------------------

def write(x):
    return lambda: t1.insert(END, x)

def clear():
    t1.delete(1.0,END)

def evaluate():
    y = t1.get(1.0,END)
    clear()
    t1.insert(1.0,str(eval(y)))

#-------------------------------------------------------------
    
window1 = Tk()
window1.geometry("260x235")
window1.title("CALCULATOR")
t1 = Text(window1,height=2,width=18,font = ("Trebuchet MS", 20))
t1.pack()
frame = Frame(window1)
frame.pack()

#--------------------------------------------------------------

b1 = Button(frame,text="1",bg='#ADD8E6',height="2",width="6",command = write('1'))
b2 = Button(frame,text="2",bg='#ADD8E6',height="2",width="6",command = write('2'))
b3 = Button(frame,text="3",bg='#ADD8E6',height="2",width="6",command = write('3'))
b4 = Button(frame,text="4",bg='#ADD8E6',height="2",width="6",command = write('4'))
b5 = Button(frame,text="5",bg='#ADD8E6',height="2",width="6",command = write('5'))
b6 = Button(frame,text="6",bg='#ADD8E6',height="2",width="6",command = write('6'))
b7 = Button(frame,text="7",bg='#ADD8E6',height="2",width="6",command = write('7'))
b8 = Button(frame,text="8",bg='#ADD8E6',height="2",width="6",command = write('8'))
b9 = Button(frame,text="9",bg='#ADD8E6',height="2",width="6",command = write('9'))
b0 = Button(frame,text="0",bg='#ADD8E6',height="2",width="6",command = write('0'))
b_decimal_point = Button(frame,text=".",bg='#ADD8E6',height="2",width="6",command = write("."))
b_equal = Button(frame,text="=",bg='#ADD8E6',height="2",width="6",command = evaluate)
b_divide = Button(frame,text="/",bg='#ADD8E6',height="2",width="6",command = write("/"))
b_multiply = Button(frame,text="*",bg='#ADD8E6',height="2",width="6",command = write("*"))
b_subtract = Button(frame,text="-",bg='#ADD8E6',height="2",width="6",command = write("-"))
b_add = Button(frame,text="+",bg='#ADD8E6',height="2",width="6",command = write("+"))
b_exp = Button(frame,text="**",bg='#ADD8E6',height="2",width="6",command = write("**"))
b_clear = Button(frame,text="C",bg='#ADD8E6',height="2",width="6",command = clear)
b_br1 = Button(frame,text="(",bg='#ADD8E6',height="2",width="6",command = write("("))
b_br2 = Button(frame,text=")",bg='#ADD8E6',height="2",width="6",command = write(")"))


b1.grid(row = 0,column = 0)
b2.grid(row = 0,column = 1)
b3.grid(row = 0,column = 2)
b4.grid(row = 1,column = 0)
b5.grid(row = 1,column = 1)
b6.grid(row = 1,column = 2)
b7.grid(row = 2,column = 0)
b8.grid(row = 2,column = 1)
b9.grid(row = 2,column = 2)
b0.grid(row = 3,column = 0)
b_decimal_point.grid(row = 0,column = 3)
b_equal.grid(row = 1,column = 3)
b_divide.grid(row = 2,column = 3)
b_multiply.grid(row = 3,column = 3)
b_subtract.grid(row = 3,column = 1)
b_add.grid(row = 3,column = 2)
b_exp.grid(row =  3, column = 4 )
b_clear.grid(row = 0, column = 4)
b_br1.grid(row = 1, column = 4)
b_br2.grid(row = 2, column = 4)


window1.mainloop()
