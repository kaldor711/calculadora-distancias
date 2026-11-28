import streamlit as st

st.title("📍 Calculadora de Distancias")

origen = st.text_input("Origen")
destino = st.text_input("Destino")

if st.button("Calcular"):
    st.write(f"Origen: {origen}")
    st.write(f"Destino: {destino}")
