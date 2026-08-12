# 🚀 AutoML Insight Engine

Analyze. Automate. Predict. Discover.

An AI-powered, end-to-end Automated Machine Learning platform that ingests raw datasets, automatically detects problem types, trains and compares candidate models, selects the top performer, and translates complex ML metrics into actionable business insights.

---

## 🔗 Live Links

* 🌐 **Frontend Application:** [automl-insight-engine.netlify.app](https://automl-insight-engine.netlify.app)
* ⚙️ **Backend API:** [automl-insight-engine.onrender.com](https://automl-insight-engine.onrender.com)

---

## 🧠 Overview

Building ML models traditionally demands manual execution across preprocessing, model selection, hyperparameter tuning, evaluation, and translation. **AutoML Insight Engine** eliminates these manual friction points through a unified, fully automated workflow.

Upon uploading a dataset, the system independently profiles data characteristics, identifies whether the task requires Classification, Regression, or Clustering, runs an automated ML pipeline, and surfaces results via an interactive dashboard. An integrated LLM layer bridges technical outputs and business execution by explaining model findings in natural language.

---

## ✨ Key Features

* 📊 **Automated Dataset Profiling**
  * **Dimensions & Structure:** Identifies row/column counts, numerical vs. categorical data types.
  * **Data Quality Check:** Spots missing values, target column presence, and statistical distributions.

* 🧠 **Intelligent Problem Detection**
  * Classifies tasks automatically as Supervised (Classification/Regression) or Unsupervised (Clustering).
  * *Example:* If no explicit target label exists, it automatically triggers unsupervised customer segmentation.

* 🤖 **Automated Model Training & Comparison**
  * Executes multiple candidate models simultaneously tailored to the identified problem type.
  * Evaluates algorithms using metrics appropriate for the target task (e.g., Accuracy/F1 for Classification, RMSE/$R^2$ for Regression, Silhouette Score for Clustering).

* 💡 **AI-Powered Business Insights**
  * Translates technical validation metrics into actionable plain-English summaries using Large Language Models (LLMs).
  * Highlights data patterns, model limitations, and potential business actions.

---

## 🏗️ System Architecture


                    ┌──────────────────┐
                    │  React Frontend  │
                    └────────┬─────────┘
                             │ REST API
                             ▼
                    ┌──────────────────┐
                    │ FastAPI Backend  │
                    └────────┬─────────┘
                             │
       ┌─────────────────────┼─────────────────────┐
       ▼                     ▼                     ▼
┌──────────────┐    ┌─────────────────┐    ┌──────────────┐
│ Data Profiling│   │  AutoML Engine  │    │  LLM Layer   │
└──────────────┘    └────────┬────────┘    └──────────────┘
                             │
           ┌─────────────────┼─────────────────┐
           ▼                 ▼                 ▼
   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
   │Classification│  │  Regression  │  │  Clustering  │
   └───────┬──────┘  └───────┬──────┘  └───────┬──────┘
           └─────────────────┼─────────────────┘
                             ▼
                    ┌──────────────────┐
                    │ Model Evaluation │
                    └────────┬─────────┘
                             ▼
                    ┌──────────────────┐
                    │ Optimal Model +  │
                    │ LLM Interpretation│
                    └──────────────────┘
🛠️ Tech StackDomainTechnologiesFrontendReact, Vite, Axios, HTML5, CSS3BackendPython, FastAPI, Uvicorn, DockerMachine LearningScikit-learn, Pandas, NumPyAI / LLM IntegrationGroq API, Prompt EngineeringHosting & InfraNetlify (Frontend), Render (Backend)🔬 Machine Learning WorkflowPlaintextUpload Dataset ──► Data Profiling ──► Target & Task Detection ──► Data Preprocessing 
                                                                        │
Results Dashboard ◄── LLM Insights ◄── Best Model Selection ◄── Model Training & Metrics
📊 Example Use Case: Unsupervised Customer SegmentationWhen provided with an unlabeled dataset containing features like Age, Annual Income, Spending Score, and Order Count:Problem Type Detected: Clustering (Target Column: None)Pipelines Evaluated: K-Means, Agglomerative Clustering, DBSCANBest Model Selected: K-Means (Highest Silhouette Score)LLM Insight Generated: Categorizes high-value customer clusters and suggests target marketing strategies.📁 Repository StructurePlaintextAutoML-Insight-Engine/
├── backend/
│   ├── agents/          # Agentic workflow logic
│   ├── core/            # Core system configurations
│   ├── data/            # Sample data handling
│   ├── llm/             # LLM orchestration and wrappers
│   ├── ml/              # Model training and evaluation logic
│   ├── pipelines/       # End-to-end task pipelines
│   ├── prompts/         # Structured LLM prompts
│   ├── services/        # Business logic services
│   ├── tools/           # Helper scripts
│   ├── main.py          # FastAPI application entrypoint
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/             # React application source
│   ├── public/
│   └── package.json
├── test/                # Automated test scripts
└── README.md
🔐 Configuration & SecuritySensitive configuration settings and API keys (such as GROQ_API_KEY) are managed via environment variables and excluded from version control using .env files.
