# 🏛️ Care Transition Efficiency & Placement Outcome Analytics

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**An interactive analytics dashboard for monitoring the Unaccompanied Alien Children (UAC) care pipeline — from CBP apprehension through HHS care to sponsor placement.**

*Developed for the U.S. Department of Health and Human Services · Office of Refugee Resettlement*

</div>

---

## 📋 Table of Contents

- [Background](#-background)
- [Problem Statement](#-problem-statement)
- [Project Objectives](#-project-objectives)
- [Dataset](#-dataset)
- [Analytical Methodology](#-analytical-methodology)
- [Key Performance Indicators](#-key-performance-indicators-kpis)
- [Dashboard Features](#-dashboard-features)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Screenshots](#-screenshots)
- [Technical Architecture](#-technical-architecture)
- [Key Findings](#-key-findings)
- [Contributing](#-contributing)

---

## 🏗️ Background

The UAC Program operates as a **multi-stage care and reunification pipeline** encompassing:

```
Apprehension  ──►  CBP Custody  ──►  HHS Care  ──►  Sponsor Placement
   (Border)           (DHS)         (ORR/HHS)       (Reunification)
```

From a policy and humanitarian perspective, **speed, continuity, and reliability** of this pipeline are as critical as capacity. Children's welfare depends on minimizing time spent in each stage and ensuring smooth transitions between agencies.

---

## ❗ Problem Statement

While aggregate counts of children in custody are monitored, **process efficiency metrics are largely absent**. Key unanswered questions include:

| Question | Status |
|----------|--------|
| How efficiently are children transferred from CBP to HHS? | ❌ Untracked |
| Are discharges keeping pace with inflows? | ❌ Untracked |
| When and where do care backlogs accumulate? | ❌ Untracked |
| Are placement outcomes improving or deteriorating over time? | ❌ Untracked |

> Without structured transition analytics, system bottlenecks remain hidden and unaddressed.

---

## 🎯 Project Objectives

### Primary Objectives
- 📊 **Measure efficiency** of CBP → HHS transitions
- ✅ **Evaluate discharge** and sponsor placement outcomes
- 🔍 **Identify delays** and process bottlenecks

### Secondary Objectives
- 🤝 Support faster family reunification
- 🗂️ Improve case management workflows
- 📋 Inform policy-level process reforms

---

## 📂 Dataset

**Source File:** `HHS_Unaccompanied_Alien_Children_Program.csv`

| Column | Description |
|--------|-------------|
| `Date` | Reporting date |
| `Children apprehended and placed in CBP custody` | Daily intake volume into CBP |
| `Children in CBP custody` | Active CBP care load (stock) |
| `Children transferred out of CBP custody` | Daily flow into HHS system |
| `Children in HHS Care` | Active HHS care load (stock) |
| `Children discharged from HHS Care` | Daily successful sponsor placements |

**Coverage:** January 2023 – December 2025 (~720 daily reporting records)

---

## 🔬 Analytical Methodology

### 1. Care Pipeline Modeling
- System represented as a **multi-stage flow pipeline**
- Stages defined: CBP Custody → HHS Care → Sponsor Placement
- Daily movements between stages tracked and visualized

### 2. Transition Efficiency Metrics

```
Transfer Efficiency Ratio   =  Transfers ÷ CBP Custody
Discharge Effectiveness     =  (Discharges ÷ HHS Care) × 100
Pipeline Throughput Rate    =  (CBP Transfers + HHS Discharges) ÷ CBP Apprehensions
Backlog Accumulation Rate   =  Δ HHS Care (day-over-day change)
Outcome Stability Score     =  Rolling 7-day σ of Discharge Effectiveness
```

### 3. Backlog & Delay Identification
- Inflow vs. successful exits comparison
- Detection of sustained imbalance periods (≥5 consecutive rising days)
- Accumulation of unresolved cases flagged with visual alerts

### 4. Temporal & Pattern Analysis
- Weekday vs. weekend transition speed comparison
- Month-over-month placement trend analysis
- Seasonal discharge intensity heatmap (Day-of-Week × Month)

### 5. Outcome Stability Analysis
- Variability in discharge performance (year-by-year box plots)
- Z-score anomaly detection for sudden drops in reunification success
- Quarterly KPI benchmarking

---

## 📈 Key Performance Indicators (KPIs)

| KPI | Formula | Interpretation |
|-----|---------|----------------|
| **Transfer Efficiency Ratio** | `Transfers ÷ CBP Custody` | Higher = faster CBP → HHS handoff |
| **Discharge Effectiveness Index** | `(Discharges ÷ HHS Care) × 100%` | Higher = more successful placements |
| **Pipeline Throughput Rate** | `(Transfers + Discharges) ÷ Apprehensions` | >1.0 = system reducing backlog |
| **Backlog Accumulation Rate** | `Δ HHS Care per day` | Negative = backlog shrinking |
| **Outcome Stability Score** | `Rolling σ of Discharge Effectiveness` | Lower = more consistent outcomes |

---

## 🖥️ Dashboard Features

The Streamlit dashboard is organized into **6 analytical tabs**:

### 🔄 Tab 1 — Care Pipeline Flow
- Stacked area chart of all pipeline stages (rolling average)
- Dual-axis chart: HHS Care load vs. daily discharges
- **Sankey flow diagram** (last 30 days) showing children's journey through the pipeline
- Active CBP custody load over time

### 📊 Tab 2 — Efficiency Metrics
- Transfer Efficiency Ratio with configurable alert threshold line
- Discharge Effectiveness Index with rolling average overlay
- Pipeline Throughput Rate with equilibrium reference line (1.0×)
- Scatter correlation: Transfer Efficiency vs. Discharge Effectiveness (colored by year)
- Monthly KPI summary table

### 🗂️ Tab 3 — Backlog & Bottlenecks
- HHS Care backlog with **critical zone shading** above user-defined threshold
- Backlog accumulation rate distribution histogram
- Inflow vs. successful exits comparison (overlaid bar chart)
- **Stagnation period detector** — highlights spans of ≥5 consecutive rising-HHS-Care days

### 📅 Tab 4 — Temporal Patterns
- Weekday vs. weekend efficiency comparison (grouped bar chart)
- Weekday vs. weekend average volume comparison
- Month-over-month apprehensions vs. discharges with dual Y-axis
- **Seasonal heatmap**: Avg daily discharges by Day-of-Week × Month

### 📈 Tab 5 — Outcome Trends
- Outcome Stability Score (rolling σ) over time
- Year-wise box plots of discharge effectiveness distribution
- **Anomaly detection**: Z-score markers (< −2σ) for sudden reunification drops
- Quarterly KPI benchmark bar charts (Transfer Efficiency, Discharge Effectiveness, Throughput)

### 📋 Tab 6 — Data & Executive Summary
- 8-metric executive summary panel
- Key findings and policy recommendations
- Raw data explorer (sortable, scrollable)
- **CSV export** of the full analytics dataset

### 🎛️ Sidebar Controls

| Control | Function |
|---------|----------|
| Date Range Filter | Drill into any time window |
| Metric Toggles | Enable/disable individual KPI panels |
| Alert Thresholds | Set custom warning cutoffs for Transfer Efficiency, Discharge Effectiveness, and Backlog |
| Rolling Window | Smooth trend lines (3–30 days) |

---

## 📁 Project Structure

```
p2/
├── app.py                                        # Main Streamlit dashboard application
├── HHS_Unaccompanied_Alien_Children_Program.csv  # Source dataset
└── README.md                                     # This file
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or higher
- pip package manager

### 1. Clone / Download the project

```bash
# Navigate to the project directory
cd d:\New\ashish\p2
```

### 2. Install dependencies

```bash
pip install streamlit plotly pandas numpy
```

Or install all at once:

```bash
pip install streamlit==1.35.0 plotly==5.22.0 pandas==2.2.2 numpy==1.26.4
```

### 3. Launch the dashboard

```bash
python -m streamlit run app.py
```

The app will open automatically at **http://localhost:8501**

---

## 🚀 Usage

1. **Open** `http://localhost:8501` in your browser
2. **Set a date range** in the sidebar to focus on a specific period
3. **Toggle metrics** on/off using the metric panel switches
4. **Adjust alert thresholds** with the sliders to customize warning levels:
   - Transfer Efficiency Alert (default: < 0.30)
   - Discharge Effectiveness Alert (default: < 5.0%)
   - Backlog Alert (default: > 6,000 children)
5. **Set rolling window** (default: 7 days) to control trend line smoothing
6. **Navigate tabs** to explore different analytical dimensions
7. **Export data** from Tab 6 using the CSV download button

---

## 🏗️ Technical Architecture

```
app.py
├── CSS / Styling Layer          # Custom dark-mode design system (glassmorphism)
├── Data Layer
│   ├── load_data()              # CSV ingestion, parsing, cleaning
│   └── Derived Metrics          # 5 KPI calculations applied at load time
├── UI Components
│   ├── Hero Banner              # Page title and agency branding
│   ├── KPI Cards (×5)          # Real-time metric tiles with delta indicators
│   ├── Alert Panel              # Threshold-based warning system
│   └── Tab Container (×6)      # All analytical modules
└── Chart Library
    ├── Plotly Graph Objects     # Area, bar, scatter, Sankey, heatmap charts
    └── Plotly Express           # Scatter, histogram, imshow charts
```

**Libraries Used:**

| Library | Purpose |
|---------|---------|
| `streamlit` | Web application framework |
| `plotly` | Interactive data visualizations |
| `pandas` | Data manipulation and aggregation |
| `numpy` | Numerical computations and statistics |

---

## 💡 Key Findings

> *Based on full dataset analysis (Jan 2023 – Dec 2025)*

1. **Pipeline Efficiency** — Transfer efficiency and discharge effectiveness provide clear quantifiable signals. Sustained low transfer efficiency indicates bottlenecks in the CBP → HHS handoff.

2. **Backlog Management** — HHS care load peaked significantly in 2023–2024. Proactive monitoring of the Backlog Accumulation Rate allows early intervention before cascading delays.

3. **Temporal Patterns** — Weekend processing shows measurably reduced discharge volumes, creating weekly micro-backlogs. Spring/summer months show seasonal intake surges requiring capacity planning.

4. **Outcome Stability** — High variance in discharge effectiveness (large σ) indicates inconsistent placement outcomes. Z-score analysis pinpoints specific dates with anomalous drops that warrant investigative review.

5. **Trend Direction** — HHS care load has significantly declined from the 2023 peak (~11,000+ children) to current levels (~2,400 children), indicating improving pipeline throughput.

---

## 📄 Deliverables

| Deliverable | Description | Status |
|------------|-------------|--------|
| 📊 Streamlit Dashboard | Live interactive analytics application | ✅ Complete |
| 📁 Analytics Dataset | Processed CSV with all derived KPIs | ✅ Auto-generated (Tab 6 download) |
| 📋 Executive Summary | Government stakeholder summary | ✅ Built into Tab 6 |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-analysis`
3. Commit your changes: `git commit -m "Add: new bottleneck detection metric"`
4. Push to the branch: `git push origin feature/new-analysis`
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**U.S. Department of Health & Human Services · Office of Refugee Resettlement**  
*Care Transition Efficiency & Placement Outcome Analytics*  
Built with ❤️ using Streamlit & Plotly

</div>
