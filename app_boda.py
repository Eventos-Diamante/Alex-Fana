import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Alex & Fana", page_icon="💍", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #000000; }
    h1, h2, h3, h4, h5, h6, p, span, div, th, td, label { color: #FFFFFF !important; font-family: 'Arial', sans-serif; }
    [data-testid="stMetricValue"] { color: #FF5F1F !important; font-weight: bold; }
    hr { border-color: #333333 !important; }
    </style>
""", unsafe_allow_html=True)

st.title("✨ Alex & Fana ✨")
st.markdown("### 🌾 Rancho | 🍽️ Banquetes | 🎉 Celebración")

try:
    # AHORA LEE EL EXCEL DIRECTAMENTE EN LA NUBE
    df = pd.read_excel("datos_boda.xlsx", sheet_name="Datos")

    df["Costo_Total"] = df["Costo_Unitario"] * df["Multiplicador"]
    costo_total = df["Costo_Total"].sum()

    st.divider()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Costo Total", f"${costo_total:,.2f}")
    col2.metric("Invitados", "52")
    col3.metric("Pagan", "35")
    col4.metric("Por Persona", f"${(costo_total/35) if costo_total > 0 else 0:,.2f}")

    st.divider()

    colores_boda = {"Hospedaje": "#0B2447", "Fiesta": "#FF5F1F", "Alimentos": "#FFD700", "Loza": "#FFFFFF"}

    fila1_col1, fila1_col2 = st.columns(2)
    with fila1_col1:
        st.markdown("**Desglose Detallado**")
        tabla = df[["Categoria", "Concepto", "Costo_Total"]].copy()
        tabla["Costo_Total"] = tabla["Costo_Total"].apply(lambda x: f"${x:,.2f}")
        st.table(tabla)

    with fila1_col2:
        st.markdown("**Distribución del Presupuesto**")
        df_agrupado = df.groupby("Categoria")["Costo_Total"].sum().reset_index()
        fig_pie = px.pie(df_agrupado, values="Costo_Total", names="Categoria", hole=0.45, color="Categoria", color_discrete_map=colores_boda)
        fig_pie.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color='white'))
        fig_pie.update_traces(textposition='inside', textinfo='percent+label', marker=dict(line=dict(color='#FFFFFF', width=1)))
        st.plotly_chart(fig_pie, use_container_width=True)

    st.subheader("📊 Inversión por Concepto")
    fig_bar = px.bar(df, x="Costo_Total", y="Concepto", color="Categoria", orientation='h', text_auto='.2s', color_discrete_map=colores_boda)
    fig_bar.update_layout(yaxis={'categoryorder':'total ascending'}, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color='white'))
    st.plotly_chart(fig_bar, use_container_width=True)

except Exception as e:
    st.error(f"❌ Ocurrió un error: {e}")