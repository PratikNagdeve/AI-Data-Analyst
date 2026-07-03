# 📊 AI Data Analyst

An AI-powered web application that analyzes CSV datasets and generates interactive visualizations and intelligent insights using **Google Gemini**.

Built with **Streamlit**, **Pandas**, **Plotly**, and the **Gemini API**.

---

## 🚀 Features

* 📂 Upload any CSV dataset
* 👀 Preview uploaded data
* 📋 Dataset overview (rows, columns, missing values)
* 🧹 Data quality report

  * Duplicate rows
  * Missing values
  * Memory usage
  * Numeric columns
  * Categorical columns
* 📊 Summary statistics
* 📈 Interactive Histogram
* 📦 Box Plot for outlier visualization
* 🔥 Correlation Heatmap
* 🤖 AI-generated dataset insights using Google Gemini
* 📥 Download the dataset

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* Plotly
* Google Gemini API
* Python-dotenv

---

## 📷 Application Workflow

1. Upload a CSV file.
2. View dataset preview.
3. Explore dataset overview and data quality metrics.
4. Visualize the data using interactive charts.
5. Generate AI-powered insights with Gemini.
6. Download the dataset if needed.

---

## 📁 Project Structure

```text
AI-Data-Analyst/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── data/
├── utils/
│   └── gemini_helper.py
└── venv/
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
cd AI-Data-Analyst
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Gemini API

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Get your API key from Google AI Studio.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

---

## 📸 Screenshots

Add screenshots after deployment.

Example:

* Home Page
* Dataset Preview
* Data Quality Report
* Interactive Charts
* AI Insights

---

## 🌐 Live Demo

Coming Soon

---

## 📌 Future Improvements

* PDF report generation
* Excel export
* Chat with your dataset
* Machine learning recommendations
* Advanced outlier detection
* Time-series analysis
* Interactive dashboard customization

---

## 👨‍💻 Author

**Pratik Nagdeve**

M.Tech in Artificial Intelligence

Maulana Azad National Institute of Technology (MANIT), Bhopal

---

## 📄 License

This project is intended for educational and portfolio purposes.
