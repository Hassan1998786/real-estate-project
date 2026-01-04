import tkinter as tk
from tkinter import ttk
import joblib
import numpy as np

model = joblib.load("house_price_model.pkl")
preprocessor = joblib.load("preprocessor.pkl")

def predict_price():
    try:
        area = float(entry_area.get())
        bedrooms = int(entry_bedrooms.get())
        bathrooms = int(entry_bathrooms.get())
        age = int(entry_age.get())
        city = combo_city.get()

        input_data = np.array([[area, bedrooms, bathrooms, age, city]])
        input_processed = preprocessor.transform(input_data)
        prediction = model.predict(input_processed)[0]

        label_result.config(text=f"السعر المتوقع: {prediction:,.0f} ريال", fg="green")

    except:
        label_result.config(text="تأكد من إدخال القيم بشكل صحيح", fg="red")

root = tk.Tk()
root.title("توقع سعر العقار")
root.geometry("420x430")
root.resizable(False, False)

title = tk.Label(root, text="نظام توقع سعر العقار", font=("Arial", 18, "bold"))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="المساحة (م²):", font=("Arial", 12)).grid(row=0, column=0, pady=5)
entry_area = tk.Entry(frame, width=20)
entry_area.grid(row=0, column=1)

tk.Label(frame, text="عدد الغرف:", font=("Arial", 12)).grid(row=1, column=0, pady=5)
entry_bedrooms = tk.Entry(frame, width=20)
entry_bedrooms.grid(row=1, column=1)

tk.Label(frame, text="عدد الحمامات:", font=("Arial", 12)).grid(row=2, column=0, pady=5)
entry_bathrooms = tk.Entry(frame, width=20)
entry_bathrooms.grid(row=2, column=1)

tk.Label(frame, text="عمر العقار:", font=("Arial", 12)).grid(row=3, column=0, pady=5)
entry_age = tk.Entry(frame, width=20)
entry_age.grid(row=3, column=1)

tk.Label(frame, text="المدينة:", font=("Arial", 12)).grid(row=4, column=0, pady=5)
combo_city = ttk.Combobox(frame, values=["Jeddah", "Riyadh", "Dammam"], width=18, state="readonly")
combo_city.grid(row=4, column=1)
combo_city.current(0)

btn_predict = tk.Button(root, text="توقع السعر", font=("Arial", 14), bg="#4CAF50", fg="white",
                        command=predict_price)
btn_predict.pack(pady=20)

label_result = tk.Label(root, text="", font=("Arial", 16, "bold"))
label_result.pack(pady=10)

root.mainloop()
