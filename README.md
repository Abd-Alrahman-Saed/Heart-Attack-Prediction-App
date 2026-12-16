# Heart Attack Prediction App

A machine learning classification project and standalone Python desktop application for predicting heart attack risk from patient demographics, hemodynamic vitals, and cardiac biomarkers.

> [!WARNING]
> **Medical Disclaimer:** This project is built strictly for educational and research purposes. It is **not** a certified medical device and must not be used for clinical diagnosis or treatment decisions.

---

## Overview

This repository covers the complete end-to-end machine learning workflow — from raw clinical data exploration and feature engineering to model benchmarking and desktop deployment:

- **Exploratory Data Analysis (EDA):** Distribution analysis (histograms, KDE, box/violin plots), target balance checks, scatter separation, and correlation heatmaps.
- **Data Preprocessing & Feature Engineering:** Skewness handling with log transformations, outlier capping for extreme cardiac biomarker values without discarding critical patient cases, and multicollinearity reduction via engineered `Pulse_pressure`.
- **Model Comparison:** Benchmarking a linear baseline (**Logistic Regression**) against a non-linear ensemble (**Random Forest Classifier**) using `scikit-learn` pipelines.
- **Desktop Application:** A lightweight `tkinter` GUI (`App.py`) powered by the trained Random Forest model (`random_forest_model.joblib`), with input validation and PyInstaller packaging (`App.spec`).

---

## Dataset

The raw dataset (`Data Before Preprocessing/Medicaldataset.csv`) contains **1,319 patient records** with **8 input features** and a binary target (`Result`):

| Feature | Type | Description |
| :--- | :--- | :--- |
| `Age` | Numeric | Patient age in years |
| `Gender` | Binary | `1` = Male, `0` = Female |
| `Heart rate` | Numeric | Beats per minute (bpm) |
| `Systolic blood pressure` | Numeric | Upper blood pressure reading (mmHg) |
| `Diastolic blood pressure` | Numeric | Lower blood pressure reading (mmHg) |
| `Blood sugar` | Numeric | Blood glucose level |
| `CK-MB` | Numeric | Creatine Kinase-MB cardiac enzyme (ng/mL) |
| `Troponin` | Numeric | Cardiac Troponin protein level (ng/mL) |
| `Result` *(Target)* | Binary | `1` = Positive (Heart Attack Risk), `0` = Negative (Healthy) |

### Preprocessing & Feature Engineering

Documented in `Medical dataset - Preprocessing.ipynb` (outputs `Final_Medical_Preprocessed_data.csv`):

1. **Outlier Preservation & Capping:** Extreme `CK-MB` and `Troponin` values represent genuine high-risk clinical cases rather than noise, so quantile capping is used instead of dropping rows.
2. **Skewness Reduction:** Applied log transformation to right-skewed biomarkers (`Blood sugar`, `CK-MB`, `Troponin`).
3. **Multicollinearity Handling:** Engineered `Pulse_pressure = Systolic blood pressure - Diastolic blood pressure` and removed redundant raw blood pressure columns and `Heart rate`, leaving **6 final modeling features**:
   `Age`, `Gender`, `Blood sugar`, `CK-MB`, `Troponin`, `Pulse_pressure`.

---

## Model Evaluation

Both models were evaluated on the same 80/20 train/test split (**264 test samples**: 102 negative, 162 positive) using `scikit-learn` pipelines:

| Model | Accuracy | ROC-AUC | Precision (Class 1) | Recall (Class 1) | F1-Score (Class 1) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression** | 83.71% | 0.9153 | 0.93 | 0.79 | 0.86 |
| **Random Forest Classifier** *(Deployed)* | **98.48%** | **0.9980** | **0.99** | **0.99** | **0.99** |

The **Random Forest Classifier** significantly outperformed Logistic Regression by capturing non-linear interactions between cardiac biomarkers (`Troponin`, `CK-MB`) and patient risk factors, and was serialized to `random_forest_model.joblib` for the desktop application.

---

## Desktop Application

The GUI (`App.py`) provides a simple form to enter patient measurements and receive an instant risk prediction:

<p align="center">
  <img src="assets/app-screenshot.png" alt="Heart Attack Prediction Desktop App" width="320" />
</p>

- **Inputs:** Age, Gender (`1` = Male / `0` = Female), Blood Sugar (`mg/dL`), CK-MB (`ng/mL`), Troponin (`ng/mL`), Systolic BP (`mmHg`), and Diastolic BP (`mmHg`).
- **Built-in Validation:** Rejects non-positive ages, invalid gender codes, negative medical values, unrealistic blood sugar values (`< 40` or `> 600 mg/dL`), and `Systolic <= Diastolic`.
- **Automatic Feature Computation:** Converts blood sugar units and computes `Pulse_pressure = Systolic - Diastolic` before running inference.

### Download Pre-built Windows Executable

If you are on Windows and want to run the app without installing Python, download `App.exe` from the [**Releases**](https://github.com/Abd-Alrahman-Saed/Heart-Attack-Prediction-App/releases) page.

---

## Getting Started

### Prerequisites

- Python 3.9+ (with `tkinter`, included in standard Windows/macOS Python installers)

### 1. Clone the Repository

```bash
git clone https://github.com/Abd-Alrahman-Saed/Heart-Attack-Prediction-App.git
cd Heart-Attack-Prediction-App
```

### 2. Create a Virtual Environment & Install Dependencies

```bash
python -m venv .venv
```

Activate the virtual environment:

- **Windows (PowerShell):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 3. Run the Desktop App

```bash
python App.py
```

### 4. Build the Standalone Executable (Optional)

To package `App.py` and `random_forest_model.joblib` into a single Windows `.exe` using the included PyInstaller spec file:

```bash
pyinstaller App.spec
```

The compiled executable will be generated at `dist/App.exe`.

---

## Project Structure

```text
Heart-Attack-Prediction-App/
├── App.py                                  # Tkinter desktop application
├── App.spec                                # PyInstaller build configuration
├── random_forest_model.joblib              # Trained Random Forest pipeline
├── Final_Medical_Preprocessed_data.csv     # Preprocessed dataset used for modeling
├── Medical dataset - Preprocessing.ipynb   # Data cleaning & feature engineering
├── Medical Dataset - Visualization.ipynb   # Exploratory data analysis & plots
├── Logistic Regression - Model.ipynb       # Baseline Logistic Regression model
├── Random Forest - Model.ipynb             # Random Forest model training & evaluation
├── User Test Data.docx                     # Sample patient test cases
├── Data Before Preprocessing/
│   ├── Medicaldataset.csv                  # Raw clinical dataset (1,319 rows)
│   └── Medical dataset Info.docx           # Feature reference notes
├── Presentation/
│   └── Heart Attack Prediction.pptx        # Project presentation slides
├── assets/
│   └── app-screenshot.png                  # Desktop app preview screenshot
├── requirements.txt                        # Python dependencies
├── .gitignore
└── README.md
```

---

## Tech Stack

- **Language:** Python
- **Data & ML:** `pandas`, `numpy`, `scikit-learn`, `joblib`
- **Visualization:** `matplotlib`, `seaborn`, Jupyter Notebook
- **Desktop GUI & Packaging:** `tkinter`, PyInstaller
