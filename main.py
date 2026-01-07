import tkinter as tk

def multiply():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 * num2
    label_result.config(text="The product is: " + str(result))

root = tk.Tk()
root.title("sUM aDD KORA JAI")
root.geometry("400x450")

label1 = tk.Label(root, text="Enter first number:")
label1.pack(pady=5)
entry1 = tk.Entry(root, width=15, font=("Arial", 14))
entry1.pack(pady=5)

label2 = tk.Label(root, text="Enter second number:")
label2.pack(pady=5)
entry2 = tk.Entry(root, width=15, font=("Arial", 14))
entry2.pack(pady=5)

button = tk.Button(root, text="Calculate", command=multiply, height=2, width=10)
button.pack(pady=20)

label_result = tk.Label(root, text="The product is: ", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

root.mainloop()