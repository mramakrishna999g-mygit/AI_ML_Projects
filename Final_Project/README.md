
NOTES:

1. Code has been developed and executed on VSCode Development Environment 

2. Following is the folder structure followed:

capstone_project/
├── data/
│ ├── raw/
│ ├── processed/
│ └── policies/
├── notebooks/
│ ├── 01_data_preparation.ipynb
│ ├── 02_classical_ml.ipynb
│ ├── 03_rag_recommendation.ipynb
│ ├── 04_policy_qa.ipynb
│ └── 05_agentic_assistant.ipynb
├── src/ (optional)
├── outputs/
├── README.md
└── requirements.txt

3. DataAnalysis.xlsx : Has the field details with necessary Encodings 

4. "outputs" folder has all the pdf documents with Code Summary, Snippets and Output texts and graphs

5. requirements.txt has the necessary installation details 

6. Have used XGBoost for Supervised Learning 
7. Have used K-Means and DBSCAN for Unsupervised Learning 
8. Have used FAISS for Vector Store to store and index products data
9. Have validated Model Outputs using Pydantic Schemas 
10. Have implemented ReAct-style agent executor using LangChain 
