# Interactive Dashboard Development
## Virtual Works Internship – Task 5

### Objective
Create an interactive dashboard that presents key insights clearly and effectively using charts and visual elements. This project shows trends over time, regional performance, department performance, and key business metrics.

### Tools
- Python
- Pandas
- Streamlit
- Plotly
- VS Code

### Project files
- `app.py` – interactive dashboard application.
- `business_performance_data.csv` – sample business dataset.
- `requirements.txt` – required Python libraries.

### Run the dashboard
1. Open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Install dependencies:
   `python -m pip install -r requirements.txt`
4. Start the dashboard:
   `python -m streamlit run app.py`
5. A local dashboard URL will appear in the terminal (usually http://localhost:8501). Open it in your browser.

### Interactive features
- Date range filter.
- Region multi-select filter.
- Department multi-select filter.
- KPI cards for revenue, profit, orders and target achievement.
- Monthly revenue/profit trend chart.
- Regional revenue comparison.
- Department revenue vs target comparison.
- Expandable filtered data table.

### Dataset note
The included dataset is generated sample data for educational demonstration. It does not represent a real company or actual business performance.
