"""Kampus+ - Sugeridor de precio de materiales academicos usados.

Modelo: Random Forest de regresion entrenado en Google Colab con el dataset
limpio de Mercari (22 393 anuncios de material academico). Predice
log(1 + precio) y aqui se revierte para mostrar el precio en dolares y soles.
Este archivo es autonomo: solo necesita modelo.joblib y requirements.txt.
"""
import numpy as np
import pandas as pd
import joblib
import streamlit as st

# ======================= TEXTOS (cambialos aqui) =======================
TITULO = "Kampus+ | ¿A cuánto vender tu material usado?"
SUBTITULO = ("Estimación de precio de reventa con un modelo de machine learning. "
             "Es una referencia, tú decides el precio final.")
BOTON = "Sugerir precio"
AVISO = ("Modelo entrenado con anuncios reales de Mercari (EE. UU.). No incluye título ni "
         "descripción del producto, por eso el resultado es una guía aproximada.")
TIPO_CAMBIO = 3.75      # soles por dolar (referencial)
MARGEN = 0.25           # rango recomendado: +/- 25 %
# =======================================================================

st.set_page_config(page_title="Kampus+ | Precio sugerido", page_icon="🎓")


@st.cache_resource          # el modelo se carga una sola vez y queda en memoria
def cargar_modelo():
    return joblib.load("modelo.joblib")


def armar_caso(paquete, categoria, estado, marca, vendedor_paga):
    """Convierte lo elegido en una fila con las mismas columnas del entrenamiento."""
    fila = dict.fromkeys(paquete["columnas"], 0)
    fila["estado"] = estado
    fila["envio_lo_paga_vendedor"] = 1 if vendedor_paga else 0
    for col in (f"categoria_{categoria}", f"marca_{marca}"):
        if col in fila:            # si la opcion no existe en el modelo, queda en 0
            fila[col] = 1
    return pd.DataFrame([fila], columns=paquete["columnas"])


def predecir_precio(paquete, caso):
    log_precio = paquete["modelo"].predict(caso)[0]
    return float(np.expm1(log_precio))       # revierte log(1 + precio)


paquete = cargar_modelo()
campos = paquete["campos"]

ESTADOS = {1: "1 | Nuevo / como nuevo", 2: "2 | Muy bueno", 3: "3 | Bueno",
           4: "4 | Aceptable", 5: "5 | Con desgaste"}

st.title(TITULO)
st.caption(SUBTITULO)

with st.form("producto"):          # solo calcula al pulsar el boton
    categoria = st.selectbox("Categoría", campos["categorias"])
    marca = st.selectbox("Marca", campos["marcas"], index=campos["marcas"].index("sin marca"))
    estado = st.select_slider("Estado del producto", options=campos["estados"],
                              value=3, format_func=lambda k: ESTADOS[k])
    envio = st.radio("¿Quién paga el envío?", ["El comprador", "Yo (vendedor)"], horizontal=True)
    enviar = st.form_submit_button(BOTON)

if enviar:
    caso = armar_caso(paquete, categoria, estado, marca, envio == "Yo (vendedor)")
    precio = predecir_precio(paquete, caso)
    minimo, maximo = precio * (1 - MARGEN), precio * (1 + MARGEN)
    st.metric("Precio sugerido", f"US$ {precio:,.2f}  (S/ {precio * TIPO_CAMBIO:,.2f})")
    st.write(f"Rango recomendado: **US$ {minimo:,.2f} - {maximo:,.2f}**  "
             f"(S/ {minimo * TIPO_CAMBIO:,.2f} - {maximo * TIPO_CAMBIO:,.2f})")

st.caption(AVISO)
