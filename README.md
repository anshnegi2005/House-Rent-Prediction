# 🏠 House Rent Prediction System

A Machine Learning-based House Rent Prediction System that predicts estimated house rent based on property details. The project uses **Scikit-learn** for machine learning, **FastAPI** for the backend API, and **Streamlit** for an interactive frontend dashboard.

## 🚀 Features

- **Rent Prediction:** Predict estimated house rent using property details.
- **Interactive Dashboard:** View project statistics and prediction summaries.
- **Prediction Analytics:** Analyze rent predictions using charts and visualizations.
- **Prediction History:** View previously generated predictions.
- **Filters:** Filter prediction records by location, property type, and furnishing.
- **CSV Export:** Download prediction history.
- **Delete Records:** Delete prediction history with confirmation.
- **FastAPI Integration:** Connect the Streamlit frontend with the ML backend.

## 🛠️ Tech Stack

- Python
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- FastAPI
- Streamlit
- Requests
- Joblib
- CSV

## 📁 Project Structure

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
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/anshnegi2005/House-Rent-Prediction.git
```

```bash
cd House-Rent-Prediction
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Project

### 1. Start FastAPI Backend

Run the FastAPI backend using:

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

### 2. Start Streamlit Frontend

Open a second terminal in VS Code.

Navigate to the main project directory:

```bash
cd House-Rent-Prediction
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Start the Streamlit application:

```bash
streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

**Important:** Run the Streamlit application from the main project directory (`House-Rent-Prediction`) to avoid file path and module import errors.

## 📊 Project Modules

| Module | Description |
|---|---|
| Dashboard | Displays project overview and statistics |
| Rent Prediction | Predicts rent using property details |
| Analytics | Visualizes prediction data |
| Prediction History | Displays and manages previous predictions |

## 📈 Machine Learning

The project uses a trained Machine Learning model to estimate house rent based on property-related features.

The model is integrated with FastAPI, allowing the Streamlit frontend to send property details and receive predicted rent values through an API.

## 📸 Screenshots

Add your project screenshots here.

## 👨‍💻 Author

**Ansh Negi**

- GitHub: https://github.com/anshnegi2005
- LinkedIn: https://www.linkedin.com/in/ansh-negi-160198290/

---

⭐ If you like this project, consider giving it a star!
