from tkinter import *
# comobox is defined in ttk module
from tkinter.ttk import *

window = Tk()
window.title("Mathematical Table Generator")

title = Label(window, text = "Mathematical Table")
caption = Label(window, text = "Number and Range: ")

title.grid(column = 0, row = 0, columnspan = 3, pady = 25)
caption.grid(column = 0, row = 1, padx = 10)

# Comobox creation
theNum = IntVar()
numbers = Combobox(window, width = 5, textvariable = theNum)
# The values of the comobox are set to a tuple of numbers from 1 to 100
numbers["values"] = tuple(range(101))

endval = IntVar()
x10 = Radiobutton(window, text = "10", variable = endval, value = 10)
x20 = Radiobutton(window, text = "20", variable = endval, value = 20)
x30 = Radiobutton(window, text = "30", variable = endval, value = 30)
endval.set(10)

numbers.grid(column = 1, row = 1)
x10.grid(column = 2, row = 2)
x20.grid(column = 2, row = 3, padx = 20)
x30.grid(column = 2, row = 4, padx = 20)

def generateMulTable():
    tables = ""
    for i in range(1, endval.get() + 1):
        tables += str(theNum.get()) + " x " + str(i) + " = " + str(theNum.get() * i) + "\n"       
    table.config(text = tables)

generateButton = Button(window, text = "Generate", command = generateMulTable)
table = Label(window, anchor = "center")

generateButton.grid(row = 4, column = 1)
table.grid(row = 5, column = 1, pady = 25)

window.mainloop()