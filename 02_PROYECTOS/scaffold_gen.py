import os
import json

def create_scaffolding():
    config_path = "/home/triche777/Proyectos/Audiolibros/hub_proyectos/projects_config.json"
    with open(config_path, "r") as f:
        config = json.load(f)
    
    base_dir = "/home/triche777/Proyectos/Fénix_50"
    
    for proj in config["projects"]:
        proj_id = proj["id"]
        proj_name = proj["name"]
        safe_name = proj_name.replace(" ", "_").replace("(", "").replace(")", "")
        safe_name = re.sub(r'[^\w\-\_]', '', safe_name)
        safe_name = safe_name.replace("__", "_")
        proj_dir = os.path.join(base_dir, f"{proj_id:02d}_{safe_name}")
        
        os.makedirs(proj_dir, exist_ok=True)
        
        # 1. Crear app.py boilerplate
        with open(os.path.join(proj_dir, "app.py"), "w") as f:
            f.write(f'import streamlit as st\nimport pandas as pd\n\nst.title("{proj_name}")\nst.write("Bienvenido al Proyecto {proj_id}. En desarrollo...")\n\n# TODO: Implementar lógica de {proj["phase"]}')
            
        # 2. Crear requirements.txt
        with open(os.path.join(proj_dir, "requirements.txt"), "w") as f:
            f.write("streamlit\npandas\nnumpy\nplotly\nrequests")
            
        # 3. Crear README.md
        with open(os.path.join(proj_dir, "README.md"), "w") as f:
            f.write(f"# {proj_name}\n\n**Fase:** {proj['phase']}\n**Descripción:** {proj['description']}\n**KPI:** {proj['kpi']}\n\n## Guía de Ejecución\n1. Instalar dependencias: pip install -r requirements.txt\n2. Ejecutar app: streamlit run app.py")
            
    print(f"Andamios creados exitosamente para {len(config['projects'])} proyectos.")

if __name__ == "__main__":
    create_scaffolding()
