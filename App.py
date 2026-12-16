import tkinter as tk
from tkinter import messagebox
import pandas as pd
import joblib
import os
import sys

# ----------------- Load Model -----------------
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "random_forest_model.joblib")
model = joblib.load(model_path)


# ----------------- Prediction Function -----------------
def predict():
    try:
        age = int(entry_age.get())
        gender = int(entry_gender.get())
        
        blood_sugar_mg = float(entry_bs.get())
        blood_sugar = blood_sugar_mg / 18.0  # convert to mmol/L

        ckmb = float(entry_ckmb.get())
        troponin = float(entry_trop.get())
        systolic = float(entry_sys.get())
        diastolic = float(entry_dia.get())

        # -------- Validation --------
        if age <= 0:
            raise ValueError("Age must be greater than 0")

        if gender not in (0, 1):
            raise ValueError("Gender must be 0 (Female) or 1 (Male)")

        if any(v < 0 for v in [blood_sugar, ckmb, troponin, systolic, diastolic]):
            raise ValueError("Medical values cannot be negative")

        if systolic <= diastolic:
            raise ValueError("Systolic pressure must be higher than Diastolic")
        
        if blood_sugar_mg < 40 or blood_sugar_mg > 600:
            raise ValueError("Blood Sugar value is not realistic (mg/dL)")


        # -------- Calculate Pulse Pressure --------
        pulse_pressure = systolic - diastolic

        # -------- Prepare Data --------
        patient_data = {
            "Age": age,
            "Gender": gender,
            "Blood sugar": blood_sugar,
            "CK-MB": ckmb,
            "Troponin": troponin,
            "Pulse_pressure": pulse_pressure
        }

        patient_df = pd.DataFrame([patient_data])

        # -------- Prediction --------
        prediction = model.predict(patient_df)
        probability = model.predict_proba(patient_df)[0][1]

        # -------- Display Result --------
        if prediction[0] == 1:
            lbl_result.config(
                text=f"⚠️ Heart Attack Risk",
                fg="red"
            )
        else:
            lbl_result.config(
                text=f"✅ No Heart Attack\nProbability: {probability * 100:.1f}%",
                fg="green"
            )

    except Exception as e:
        messagebox.showerror("Input Error", str(e))


# ----------------- UI Design -----------------
root = tk.Tk()
root.title("Heart Attack Prediction")
root.geometry("420x720")

entry_font = ("Arial", 14)
label_font = ("Arial", 14)
button_font = ("Arial", 16, "bold")
result_font = ("Arial", 16, "bold")

def add_field(text):
    tk.Label(root, text=text, font=label_font).pack(pady=(10, 0))
    entry = tk.Entry(root, font=entry_font, width=18)
    entry.pack(pady=5)
    return entry

entry_age = add_field("Age")
entry_gender = add_field("Gender (1 = Male, 0 = Female)")
entry_bs = add_field("Blood Sugar (mg/dL)")
entry_ckmb = add_field("CK-MB (ng/mL)")
entry_trop = add_field("Troponin (ng/mL)")
entry_sys = add_field("Systolic Blood Pressure (mmHg)")
entry_dia = add_field("Diastolic Blood Pressure (mmHg)")


tk.Button(
    root,
    text="Predict",
    font=button_font,
    bg="#4CAF50",
    fg="white",
    command=predict
).pack(pady=25)

lbl_result = tk.Label(root, text="", font=result_font)
lbl_result.pack(pady=15)

root.mainloop()
