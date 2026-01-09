# 📊 Automated Report Generator

A Python-based data analysis tool built with **Streamlit**. This application automates the process of cleaning, analyzing, and visualizing complex financial data from Excel files.

## 🚀 Features

*   **Smart Data Parsing**: Automatically detects and extracts transaction data (Date, Amount, Type) even from messy Excel sheets.
*   **Deep Extraction**: Intelligent "look-ahead" logic to capture Reference numbers and Descriptions from subsequent rows.
*   **Interactive Dashboard**:
    *   **KPI Cards**: Total Revenue, Transaction Count, Average.
    *   **Filters**: Sidebar filters for Transaction Type.
    *   **Visualizations**: Interactive Bar Charts (Revenue by Period) and Line Charts (Daily Trends) using Plotly.
*   **PDF Reporting**: Generates a professional PDF summary of the analyis.

## 🛠️ Tech Stack

*   **Python 3.9+**
*   **Streamlit**: Web Interface
*   **Pandas**: Data Manipulation
*   **Plotly**: Interactive Charts
*   **FPDF2**: PDF Generation
*   **OpenPyXL / XLRD**: Excel File Support

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone <your-repo-url>
    cd data-analyze-python
    ```

2.  **Create a virtual environment** (Recommended):
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🏃‍♂️ Usage

1.  Run the application:
    ```bash
    streamlit run app.py
    # OR using venv directly:
    ./venv/Scripts/streamlit run app.py
    ```

2.  Open your browser at `http://localhost:8501`.

3.  Upload your Excel file (e.g., `sample_data.xls`).

## 📂 Project Structure

*   `app.py`: Main application frontend.
*   `utils.py`: Backend logic (Parsing, Summarization, PDF Gen).
*   `requirements.txt`: Project dependencies.
