
# ExperimentIQ — AI-Powered ML Experiment Advisor

<p align="center">
  <strong>Track, Compare, and Understand Machine Learning Experiments</strong>
</p>

<p align="center">
  A Python-based application for organizing machine learning
  experiments, comparing model performance, and visualizing results.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
</p>

---

## Overview

ExperimentIQ is a machine learning experiment tracking and analysis
application designed to help developers organize model evaluation
results in one place.

Machine learning projects often involve testing multiple models
and comparing evaluation metrics. Managing these experiments
manually can make it difficult to identify performance differences
and track previous results.

ExperimentIQ provides a simple dashboard to upload experiment data,
review model metrics, explore historical results, and identify
high-performing experiments.

## Key Features

- **Experiment Data Upload:** Upload CSV files containing model
  evaluation results.
- **Data Validation:** Check required columns and prepare data
  for analysis.
- **Experiment Tracking:** Store experiment records using SQLite.
- **Model Comparison:** Compare accuracy, precision, recall,
  and F1-score across experiments.
- **Performance Dashboard:** Visualize experiment results and
  historical performance.
- **Best Model Identification:** Identify the experiment with
  the highest recorded accuracy.
- **AI Advisor:** Present data-driven insights from experiment
  results using the implemented advisor logic.

> Note: The current advisor should be described as AI-powered only
> to the extent supported by the implemented code. An external LLM
> integration is a separate enhancement.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and data processing |
| Streamlit | Interactive web interface |
| Pandas | CSV handling and data analysis |
| SQLite | Experiment result storage |
| Data visualization libraries | Charts and performance trends |

## Project Structure

```text
ExperimentIQ/
├── app.py
├── experiments/
│   └── history.py
├── pages/
│   ├── Home.py
│   ├── Upload_Experiment.py
│   ├── Dashboard.py
│   └── AI_Advisor.py
├── requirements.txt
└── README.md
```

Adjust this structure to match the actual files in your repository.

## Dataset Format

Upload a CSV file containing these required columns:

| Column | Description |
|---|---|
| experiment_name | Name of the experiment |
| model_name | Machine learning model used |
| accuracy | Accuracy score |
| precision | Precision score |
| recall | Recall score |
| f1_score | F1-score |

Example:

```csv
experiment_name,model_name,accuracy,precision,recall,f1_score
Experiment_1,Random Forest,0.91,0.90,0.89,0.895
Experiment_2,XGBoost,0.94,0.93,0.92,0.925
Experiment_3,Logistic Regression,0.87,0.86,0.85,0.855
```

These values are illustrative sample data, not benchmark results.

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR-EXPERIMENTIQ-REPOSITORY-URL>
cd ExperimentIQ
```

Replace the placeholder with your actual repository URL.

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Ensure that `requirements.txt` includes all the packages
required by your application.

### 4. Run the application

```bash
streamlit run app.py
```

Open the local URL shown in the terminal.

## Application Workflow

1. Open the application.
2. Upload a CSV file containing experiment results.
3. Validate and process the uploaded data.
4. Review model performance metrics.
5. Explore experiment history and dashboard charts.
6. Use the advisor to inspect the available performance insights.

## Why ExperimentIQ?

- Organizes experiment results in a structured format.
- Makes model comparisons easier to understand.
- Preserves historical experiment records.
- Provides a foundation for more advanced ML experiment analysis.
- Demonstrates practical Python application development.

## Roadmap

Planned enhancements, subject to implementation:

- [ ] Integrate an LLM for natural-language experiment explanations.
- [ ] Add confidence-aware recommendations.
- [ ] Generate downloadable PDF experiment reports.
- [ ] Add model comparison and experiment filtering.
- [ ] Improve validation and automated testing.
- [ ] Add reproducible experiment configurations.

## Future Scope

ExperimentIQ can be extended with experiment reproducibility,
automated model evaluation, explainable AI techniques, and
LLM-assisted recommendations to support more informed
machine learning workflows.

## Author

**Sakshi Thigale**

Software Development Student | Aspiring AI Engineer

- GitHub: https://github.com/sakshi-thigale
- LinkedIn: https://linkedin.com/in/sakshi-thigale
- Portfolio: https://sakshithigale.netlify.app/

---

<p align="center">
  Built with Python and a passion for machine learning.
</p>
