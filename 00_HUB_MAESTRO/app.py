import streamlit as st
import pandas as pd
import numpy as np
import json
import os
import requests
import plotly.express as px
from datetime import datetime, timedelta

# Configuración de la Página
st.set_page_config(page_title="FÉNIX HUB: Maestro de Proyectos", page_icon="🚀", layout="wide")

# CSS Personalizado para modo Dark/Futurista
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stMetric { background-color: #161b22; border: 1px solid #30363d; padding: 15px; border-radius: 10px; }
    .stButton>button { width: 100%; background-color: #00f2ff; color: black; font-weight: bold; border: none; }
    .stSelectbox label { color: #00f2ff !important; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# Carga de Configuración
def load_config():
    with open("projects_config.json", "r") as f:
        return json.load(f)

config = load_config()
projects = config["projects"]

# --- Generador de Datos Sintéticos Robustecido ---
class DataEngine:
    @staticmethod
    def generate(project_id):
        np.random.seed(project_id)
        rows = 100
        dates = [datetime.now() - timedelta(days=x) for x in range(rows)]
        
        # Lógica según el tipo de gráfico para asegurar coherencia visual
        # Buscamos el proyecto en la config para saber su chart_type
        proj = next((p for p in projects if p["id"] == project_id), None)
        chart_type = proj["chart_type"] if proj else "line"

        if chart_type == "pie":
            categories = ['Cat A', 'Cat B', 'Cat C', 'Cat D', 'Cat E']
            return pd.DataFrame({
                'Etiqueta': np.random.choice(categories, rows),
                'Valor': np.random.uniform(10, 500, rows)
            })
        elif chart_type == "bar":
            categories = ['Cat A', 'Cat B', 'Cat C', 'Cat D', 'Cat E']
            return pd.DataFrame({
                'Etiqueta': np.random.choice(categories, rows),
                'Valor': np.random.uniform(10, 500, rows)
            })
        elif chart_type == "funnel":
            stages = ['Visita', 'Lead', 'Oportunidad', 'Cierre']
            return pd.DataFrame({
                'Etapa': stages,
                'Cantidad': [1000, 400, 150, 40]
            })
        elif chart_type == "scatter":
            return pd.DataFrame({
                'X': np.random.uniform(0, 100, rows),
                'Y': np.random.uniform(0, 100, rows),
                'Valor': np.random.uniform(0, 100, rows)
            })
        elif chart_type == "line":
            return pd.DataFrame({
                'Fecha': dates,
                'Valor': np.cumsum(np.random.randn(rows)) # Caminata aleatoria para parecer serie temporal
            })
        else:
            return pd.DataFrame({
                'X': np.random.randn(rows),
                'Y': np.random.randn(rows),
                'Valor': np.random.uniform(0, 100, rows)
            })

# --- Integración con Ollama ---
def get_ai_insight(prompt, model="qwen2.5-coder:0.5b"):
    try:
        # Usamos el endpoint de Ollama
        response = requests.post("http://localhost:11434/api/generate", 
                                 json={"model": model, "prompt": prompt, "stream": False}, 
                                 timeout=30)
        return response.json().get("response", "Error al conectar con Ollama.")
    except Exception as e:
        return f"Error de conexión con el cerebro local: {str(e)}"

# --- INTERFAZ DE USUARIO ---
st.title("🚀 FÉNIX HUB: Maestro de Proyectos")
st.markdown("#### *Sincronización de 50 Proyectos de Ciencia de Datos y Psicología*")

# Sidebar de Selección
with st.sidebar:
    st.header("Control de Misión")
    project_names = [f"#{p['id']} - {p['name']}" for p in projects]
    selected_proj_name = st.selectbox("Selecciona el Proyecto:", project_names)
    
    selected_id = int(selected_proj_name.split(" - ")[0].replace("#", ""))
    current_proj = next(p for p in projects if p["id"] == selected_id)
    
    st.divider()
    st.info(f"**Fase:** {current_proj['phase']}")
    st.write(f"**Descripción:** {current_proj['description']}")

# Area Principal
col_kpi1, col_kpi2, col_kpi3 = st.columns(3)

# Carga de Datos
df = DataEngine.generate(selected_id)

# Renderizado de KPIs
with col_kpi1:
    st.metric("KPI Principal", current_proj["kpi"], "↑ 12%")
with col_kpi2:
    # Extraer un valor representativo del dataframe para el KPI
    val = df.iloc[0, -1] if not df.empty else 0
    st.metric("Valor Actual", f"{val:.2f}", "Stable")
with col_kpi3:
    st.metric("Estado", "Operativo", "Online")

st.divider()

# Visualización Dinámica
st.subheader(f"Visualización: {current_proj['name']}")
chart_type = current_proj["chart_type"]

if chart_type == "pie":
    fig = px.pie(df, names=df.columns[0], values=df.columns[1], hole=0.4, color_discrete_sequence=px.colors.sequential.Cyan)
elif chart_type == "bar":
    fig = px.bar(df, x=df.columns[0], y=df.columns[1], color=df.columns[0], color_discrete_sequence=px.colors.sequential.Cyan)
elif chart_type == "funnel":
    fig = px.funnel(df, x='Cantidad', y='Etapa', color='Etapa', color_discrete_sequence=px.colors.sequential.Cyan)
elif chart_type == "scatter":
    fig = px.scatter(df, x=df.columns[0], y=df.columns[1], color=df.columns[2], color_continuous_scale=px.colors.sequential.Cyan)
elif chart_type == "line":
    fig = px.line(df, x='Fecha', y='Valor', color_discrete_sequence=['#00f2ff'])
else:
    fig = px.line(df, x=df.columns[0], y=df.columns[1])

fig.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
st.plotly_chart(fig, use_container_width=True)

# Integración con AI Local (Ollama)
st.divider()
st.subheader("🧠 Insight de la IA (Ollama)")
if st.button("Generar Análisis Estratégico"):
    with st.spinner("Consultando al cerebro local..."):
        # Enviamos el prompt específico del proyecto definido en el JSON
        insight = get_ai_insight(current_proj["ai_prompt"])
        st.markdown(f"**Análisis de Fénix OS:**\n\n{insight}")

st.markdown("---")
st.caption("SISTEMA FÉNIX V2 - Hub de Portafolio Autónomo | Desarrollado por el Doctor en Datos")
