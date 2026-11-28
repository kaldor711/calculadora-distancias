import streamlit as st

st.set_page_config(page_title="Calculadora de Distancias")

st.title("📍 Calculadora de Distancias")
st.write("Introduce una dirección de origen y una de destino.")

origen = st.text_input(
    "Dirección de origen",
    placeholder="Ej: Av. Corrientes 1234, Buenos Aires"
)

destino = st.text_input(
    "Dirección de destino",
    placeholder="Ej: Aeropuerto Ezeiza"
)

if st.button("Calcular"):
    if origen and destino:
        st.success("Datos recibidos")
        st.write("Origen:", origen)
        st.write("Destino:", destino)
    else:
        st.warning("Debes completar ambos campos.")