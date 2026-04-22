# Company Records Lab 📊

A Python data analysis project that processes a company dataset and generates a **4-chart analytics dashboard**.

---

## 📁 Project Structure

```
company's record/
├── Companies_dataset.csv       # Source dataset
├── company_analysis.py         # Standalone Python script (generates PNG dashboard)
├── company_analysis.ipynb      # Jupyter Notebook (interactive, scrollable charts)
└── company_dashboard.png       # Exported dashboard image
```

---

## 📊 Dashboard Charts

| Chart | Description |
|-------|-------------|
| 🔽 **Funnel Chart** | Top 10 companies ranked by review count |
| 📊 **Bar Chart** | Companies ranked by age (years in operation) |
| 📈 **Line Chart** | Companies ranked by employee rating |
| 🥧 **Pie Chart** | Companies by employee size (each company = one slice) |

---

## 🏢 Top 10 Companies & Headquarters

| # | Company | Headquarters |
|---|---------|-------------|
| 1 | TCS | Mumbai |
| 2 | Accenture | Dublin |
| 3 | Cognizant | Teaneck, New Jersey |
| 4 | ICICI Bank | Mumbai |
| 5 | Wipro | Bangalore/Bengaluru |
| 6 | HDFC Bank | Mumbai |
| 7 | Infosys | Bengaluru/Bangalore |
| 8 | Capgemini | Paris |
| 9 | Tech Mahindra | Pune |
| 10 | Genpact | New York |

---

## 🚀 Getting Started

### Requirements

```bash
pip install pandas matplotlib numpy jupyter
```

### Run as Python Script

```bash
python company_analysis.py
```

Generates `company_dashboard.png` in the same folder.

### Run as Jupyter Notebook

```bash
jupyter notebook company_analysis.ipynb
```

Each chart appears in its own cell as you scroll — fully interactive.

---

## 🎨 Design

- **Dark theme** with vibrant colour palette
- Each chart uses a unique colour per company
- Clean grid layout with value labels on every bar/point

---

## 📦 Dependencies

| Library | Purpose |
|---------|---------|
| `pandas` | CSV loading & data cleaning |
| `matplotlib` | All chart rendering |
| `numpy` | Numerical helpers |
| `re` | Parsing review counts, years, employee strings |
