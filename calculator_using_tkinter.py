
import tkinter
#in time try and implement a system that makes it so you can only input
#one equation at a time.

#SPECIAL OPERATIONS FUNCTIONS
def square_root_prep():
    problem_operation.config(text="find the square root of...")
    calc_button.config(command=square_root)
    
def squared_value_prep():
    problem_operation.config(text="find the squared value of...")
    calc_button.config(command=squared_value)
    
#SPECIAL OPS EXECUTION:
def square_root():
    num=problem_entry.get()
    num=float(num)
    result=num **0.5
    problem_entry.delete(0, "end") # clear it
    problem_entry.insert(0, result) # add new text
    problem_operation.config(text="please enter your equation")
    calc_button.config(text="=",command=calculate)
    
def squared_value():
    num=problem_entry.get()
    num=float(num)
    result=num**2
    problem_entry.delete(0, "end") 
    problem_entry.insert(0, result)
    problem_operation.config(text="please enter your equation")
    calc_button.config(text="=",command=calculate)

#CLEAR BUTTON:
def clear_function():
    problem_entry.delete(0, "end")
    
# MAIN WINDOW
main_window=tkinter.Tk()
main_window.title("my calculator")
#TOP FRAME
problem_frame= tkinter.Frame(main_window,padx=5)
problem_frame.pack(fill="both", expand=True)
#creates and places the frame inside main_window a frame is like a box
#i.e you can seperate the pages by frames.
problem_frame.grid_columnconfigure(0, weight=1)
problem_frame.grid_columnconfigure(1, weight=1)

#TOP FRAME TEXT:
problem_operation=tkinter.Label(problem_frame, text="please input your equation")
problem_operation.grid(row=0, column=0, columnspan=2)

#USER ENTER FRAME:
problem_entry=tkinter.Entry(problem_frame)
problem_entry.grid(row=1,column=0,columnspan=4, sticky="we")
#columnspan as it sounds is pretty self explanatory but makes it go across 2 columns not
#just the defualt of one sticky="we" tells it to go from left to right i.e. west to east

#CHECK INPUT FUNCTION:
#note: check_input only works for buttons right now not when the user types it in
def check_input():#check input is used so thta only one operation can be done at a time removes the risk of errors from multiple operations
    text=problem_entry.get()
    if "+" in text or "-" in text or "/" in text or "X" in text or "x" in text or "*" in text:
        button_add.config(command=calculate)
        button_subtract.config(command=calculate)
        button_divide.config(command=calculate)
        button_multiply.config(command=calculate)
        
    else:
        button_add.config(command=lambda:problem_entry.insert("end","+"))
        button_subtract.config(command=lambda:problem_entry.insert("end","-"))
        button_divide.config(command=lambda:problem_entry.insert("end","/"))
        button_multiply.config(command=lambda:problem_entry.insert("end","*"))
    main_window.after(50, check_input)
        
#CLEAR BUTTON PLACEMENT:
clear_button=tkinter.Button(problem_frame, bg="darkgrey", text="C",
    command=clear_function)
clear_button.grid(row=3, column=0, sticky="nsew")

#SPECIAL OPERATIONS BUTTON PLACEMENT:
squared_value_button = tkinter.Button(
    problem_frame,
    bg="darkgrey",
    text="X^2",
    command=squared_value_prep
)
squared_value_button.grid(row=2, column=0, sticky="nsew")

square_root_button = tkinter.Button(
    problem_frame,
    bg="darkgrey",
    text="square root",
    command=square_root_prep
)
square_root_button.grid(row=2, column=1, sticky="nsew")

#PERCENTAGE FUNCTION:
def percentage_entry():
    if len(problem_entry.get())>1:
        problem_entry.insert("end", "%")
    else:
        error_label.config(text="error number and operation \n required before %")

#PERCENTAGE BUTTON
percentage_button = tkinter.Button(
    problem_frame,
    bg="darkgrey",
    text="%",
    command = percentage_entry
    )
percentage_button.grid(row=3, column=1, sticky="nsew")


#BUTTON FRAME:
button_frame=tkinter.Frame(main_window,padx=1)
button_frame.pack(fill="both", expand=True)

for i in range(4):  # number of columns
    button_frame.grid_columnconfigure(i, weight=1)

for i in range(4):  # number of rows
    button_frame.grid_rowconfigure(i, weight=1)
button_frame.grid_columnconfigure(i, weight=1, uniform="buttons")
button_frame.grid_rowconfigure(i, weight=1, uniform="buttons")


#BUTTON AND BUTTON OPERATIONS:
#numbers go in the following order 7,8,9,4,5,6,1,2,3,0 from top to bottom
#7
button_7=tkinter.Button(button_frame,text="7",
    command=lambda: problem_entry.insert("end","7"))
button_7.grid(row=0,column=0,sticky="nsew")
#8
button_8 = tkinter.Button(button_frame,text="8",
    command=lambda: problem_entry.insert("end", "8"))
button_8.grid(row=0,column=1,sticky="nsew")
#9
button_9 = tkinter.Button(button_frame,text="9",
    command=lambda: problem_entry.insert("end", "9"))
button_9.grid(row=0,column=2,sticky="nsew")
#4
button_4 = tkinter.Button(button_frame,text="4",
    command=lambda: problem_entry.insert("end", "4"))
button_4.grid(row=1,column=0,sticky="nsew")
#5
button_5 = tkinter.Button(button_frame,text="5",
    command=lambda: problem_entry.insert("end","5"))
button_5.grid(row=1,column=1,sticky="nsew")
#6
button_6 = tkinter.Button(button_frame,text="6",
    command=lambda: problem_entry.insert("end", "6"))
button_6.grid(row=1,column=2,sticky="nsew")
#1
button_1 = tkinter.Button(button_frame,text="1",
    command=lambda: problem_entry.insert("end", "1"))
button_1.grid(row=2,column=0,sticky="nsew")
#2
button_2 = tkinter.Button(button_frame,text="2",
    command=lambda: problem_entry.insert("end", "2"))
button_2.grid(row=2,column=1,sticky="nsew")
#3
button_3 = tkinter.Button(button_frame,text="3",
    command=lambda: problem_entry.insert("end","3"))
button_3.grid(row=2,column=2,sticky="nsew")
#0
button_0 = tkinter.Button(button_frame,text="0",
    command=lambda: problem_entry.insert("end","0"))
button_0.grid(row=3,column=0,sticky="nsew")
#dot
button_dot=tkinter.Button(button_frame,text=".",
    command=lambda: problem_entry.insert("end","."))
button_dot.grid(row=3,column=1,sticky="nsew")

#= button further below

#OPERATIONS BUTTONS:

#divide 
button_divide=tkinter.Button(button_frame,text="/",
    command=lambda: problem_entry.insert("end","/"))
button_divide.grid(row=0,column=3, sticky="nsew")

#multiply
button_multiply=tkinter.Button(button_frame,text="X",
    command=lambda: problem_entry.insert("end","*"))
button_multiply.grid(row=1,column=3, sticky="nsew")

#subtract
button_subtract=tkinter.Button(button_frame,text="-",
    command=lambda: problem_entry.insert("end","-"))
button_subtract.grid(row=2,column=3, sticky="nsew")

#add
button_add=tkinter.Button(button_frame,text="+",
    command=lambda: problem_entry.insert("end","+"))
button_add.grid(row=3,column=3, sticky="nsew")

#CALCULATE FUNCTION:


check_input()

def calculate():
    error_label.config(text="") #this will clear any errors from prev equations
    per="nothing"
    math=problem_entry.get()
    if "%" in math:
        per="%"
        math=math.replace("%","")
    if "," in math:
        math=math.replace(",","")
    
    if "+" in math:
        X="+"
        
    elif "-" in math:
        X="-"
        
    elif "/" in math:
        X="/"
        
    elif "x" in math:
        X="x"
    elif "*" in math:
        X="*"
    elif "X" in math:
        X="X"
        
    else:
        error_label.config(text="error please enter \n a valid operation (+,-,*,/)")
    
    try:
        num1,num2=math.split(X)
    except ValueError:
        error_label.config(text="error please only enter \n one equation at a time")

    try:
        value1 = float(num1)
        value2 = float(num2)
    except ValueError:
        error_label.config(text="error please enter a number")
        
    #OPERATIONS:
    if X == "+":
        if per=="%":
            value2=value2*0.01
            result=value1+value1*value2
        else:
            result = value1+value2
            
    elif X == "-":
        if per=="%":
            value2=value2*0.01
            result=value1-value1*value2
        else:
            result = value1-value2
            
    elif X in ["X","x","*"]:
        if per=="%":
            value2=value2*0.01
            result=value1*value2
        else:
            result = value1*value2
            
    elif X == "/":
        try:
            if per=="%":
                value2=value2*0.01
                result=value1/value2
            else:
                result = value1/value2
                
        except ZeroDivisionError:
            error_label.config(text="you cannot divide by zero")
            
    problem_entry.delete(0, "end") 
    problem_entry.insert(0, result)
#END OF CALCULATE FUNCTION

# BUTTON TO CALCULATE:
calc_button = tkinter.Button(button_frame, text="=", command=calculate)
calc_button.grid(row=3,column=2,sticky="nsew")
#removes any errors from past ops
error_label=tkinter.Label(main_window, text="")
error_label.pack()

# KEEPS WINDOW OPEN:
main_window.mainloop()
