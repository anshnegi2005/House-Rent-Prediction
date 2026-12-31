# 🏠 House Rent Prediction System

An intelligent Machine Learning-based House Rent Prediction System that estimates monthly rental prices based on property details such as BHK, area, bathrooms, location, furnishing status, parking, and property type.

This project integrates a Machine Learning model with a **FastAPI backend and Streamlit frontend** to provide an interactive and user-friendly rental price prediction experience.

## 🚀 Features

- **Rent Prediction:** Predict estimated monthly rent using property details.
- **Interactive Dashboard:** View prediction statistics and key insights.
- **Prediction Analytics:** Analyze rental predictions through visualizations.
- **Prediction History:** Store and review previous predictions.
- **Advanced Filtering:** Filter records by location, property type, and furnishing status.
- **CSV Export:** Download prediction history for further analysis.
- **Delete All Records:** Delete stored prediction history with Yes/No confirmation.
- **FastAPI Integration:** Connect frontend with the backend prediction API.
- **User-Friendly Interface:** Clean and interactive Streamlit dashboard.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Communication | Requests |
| Data Storage | CSV |
| Model Serialization | Joblib |

## 📂 Project Structure

```text
House-Rent-Prediction/
│
├── backend/
│   ├── main.py
│   ├── model/
│   └── data/
│
├── frontend/
│   ├── app.py
│   ├── dashboard.py
│   ├── predict.py
│   ├── analytics.py
│   ├── history.py
│   └── style.css
│
├── data/
│   └── predictions.csv
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/anshnegi2005/House-Rent-Prediction.git
```

### 2. Navigate to Project Directory

```bash
cd House-Rent-Prediction
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

### Start FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### Start Streamlit Frontend

Open another terminal and execute:

```bash
streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

## 📊 Application Modules

### 1. Dashboard
Provides an overview of prediction records and important rental statistics.

### 2. Rent Prediction
Allows users to enter property details and receive an estimated monthly rental price.

### 3. Prediction Analytics
Displays visual insights and statistical analysis of historical prediction records.

### 4. Prediction History
Maintains previously generated predictions with filtering, CSV downloading, and deletion functionality.

## 📸 Screenshots

Add screenshots of the following application modules:

- Dashboard
- Rent Prediction
- Prediction Analytics
- Prediction History

## 🎯 Project Objective

The main objective of this project is to demonstrate the practical implementation of Machine Learning by integrating predictive modeling with backend API development and frontend application development.

It showcases how Python, Machine Learning, FastAPI, and Streamlit can work together to build an end-to-end real-world application.

## 👨‍💻 Author

**Ansh Negi**

BCA Graduate (2026) | Python | Machine Learning | Data Science | FastAPI

- **GitHub:** [anshnegi2005](https://github.com/anshnegi2005)
- **LinkedIn:** [Ansh Negi](https://www.linkedin.com/in/ansh-negi-160198290/)

---

⭐ If you find this project useful, consider giving it a star!