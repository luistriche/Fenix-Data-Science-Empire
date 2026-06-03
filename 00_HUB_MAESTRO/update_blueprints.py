import json

def add_blueprints():
    path = "/home/triche777/Proyectos/Audiolibros/hub_proyectos/projects_config.json"
    with open(path, "r") as f:
        config = json.load(f)
    
    for proj in config["projects"]:
        # Añadir sugerencias basadas en la fase
        phase = proj["phase"]
        if phase == "Cimientos":
            proj["suggested_data"] = "Kaggle Public Datasets / CSVs Locales"
            proj["recommended_model"] = "Pandas / Plotly / Basic Stats"
        elif phase == "Estrategia":
            proj["suggested_data"] = "Business API / SQL Database"
            proj["recommended_model"] = "Time Series / Forecasting"
        elif phase == "Predictiva":
            proj["suggested_data"] = "Tidy Data / Labeled Datasets"
            proj["recommended_model"] = "Scikit-Learn (RandomForest, XGBoost)"
        elif phase == "Psico-IA":
            proj["suggested_data"] = "Text corpora / Survey Data"
            proj["recommended_model"] "Ollama (Llama3 / Qwen / DeepSeek)"
        elif phase == "Enterprise":
            proj["suggested_data"] = "Enterprise Data Lake / PDF Repositories"
            proj["recommended_model"] = "LangChain / RAG / VectorDB"
            
    with open(path, "w") as f:
        json.dump(config, f, indent=4)
    print("Blueprints actualizados exitosamente en el JSON.")

if __name__ == "__main__":
    add_blueprints()
