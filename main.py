import tkinter
from tkinter import messagebox

#window
window = tkinter.Tk()
window.title("BMI Calculator")
window.geometry("300x300")
window.resizable(False, False)

#variables
weight_var = tkinter.DoubleVar()
height_var = tkinter.DoubleVar()
result_var = tkinter.StringVar()
result_var.set("")
resultofbmi = ""

#calculate method
def calculate_bmi():
    try:
        weight = weight_var.get()
        height = height_var.get()

        if height == 0:
            messagebox.showerror("Xəta", "height can't be zero!")
            return

        bmi = weight / (height ** 2)
        if bmi < 18.5:
            resultofbmi = "you are weak"
        elif 18.5 <= bmi < 25:
            resultofbmi = "you are normal"
        elif 25 <= bmi < 30:
            resultofbmi = "you are a bit obese"
        elif bmi >= 30:
            resultofbmi = "you are obese"
        result_text = f"{resultofbmi} \n and your BMI is: {bmi:.2f}"
        result_var.set(result_text)

    except Exception as e:
        messagebox.showerror("ERROR", "Please enter a valid number")

#widgets
label_weight = tkinter.Label(window, text="Enter your weight(kq):")
label_weight.pack(pady=5)
entry_weight = tkinter.Entry(window, textvariable=weight_var)
entry_weight.pack(pady=5)

label_height = tkinter.Label(window, text="Enter your height (ex: 1.75):")
label_height.pack(pady=5)
entry_height = tkinter.Entry(window, textvariable=height_var)
entry_height.pack(pady=5)

button_calculate = tkinter.Button(window, text="Calculate", command=calculate_bmi)
button_calculate.pack(pady=10)

#show result
result_label = tkinter.Label(window, textvariable=result_var, font=("Arial", 12, "bold"))
result_label.pack(pady=10)

window.mainloop()