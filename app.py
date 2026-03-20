import streamlit as st
import time

# Configuración estética de la página
st.set_page_config(page_title="Aventura Botánica", page_icon="🌿", layout="centered")

# CSS personalizado para la burbuja de diálogo y estética Pixel
st.markdown("""
    <style>
    .burbuja-nota {
        background-color: #ffffff;
        border: 3px solid #000000;
        border-radius: 15px;
        padding: 20px;
        position: relative;
        font-family: 'Courier New', Courier, monospace;
        box-shadow: 5px 5px 0px #888888;
        margin-top: 20px;
    }
    .burbuja-nota::after {
        content: '';
        position: absolute;
        top: -15px;
        left: 20px;
        border-width: 0 15px 15px;
        border-style: solid;
        border-color: #000000 transparent;
        display: block;
        width: 0;
    }
    .stButton>button {
        width: 100%;
        border-radius: 0px;
        border: 2px solid #000;
        background-color: #FFEB3B;
        color: black;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Lógica de estado
if 'paso' not in st.session_state:
    st.session_state.paso = 'inicio'

# --- PASO 1: LA PREGUNTA ---
if st.session_state.paso == 'inicio':
    st.write("# 🎒 ¿Lista para la aventura?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("¡SÍ! 😍"):
            st.session_state.paso = 'animacion'
            st.rerun()
    with col2:
        if st.button("No todavía... 😅"):
            st.warning("Avisa cuando estés lista.")

# --- PASO 2: LA ANIMACIÓN Y LA NOTA ---
elif st.session_state.paso == 'animacion':
    # Título de la escena
    st.write("### 🌸 ¡Llegando al Jardín Botánico!")
    
    # Espacio para la animación
    # IMPORTANTE: Asegúrate de tener un archivo llamado 'animacion.gif' en la misma carpeta
    try:
        st.image("animacion.gif", use_container_width=True, caption="Rumbo a la aventura...")
    except:
        st.info("🎨 Aquí aparecerá tu animación de la chica y la persona en silla de ruedas.")
        st.caption("(Asegúrate de subir el archivo animacion.gif a la carpeta del proyecto)")

    # Burbuja de texto tipo Nota
    st.markdown("""
        <div class="burbuja-nota">
            <strong>📍 Dominio:</strong><br>
            Nos vemos a la <b>1:00 PM</b> en el Jardín Botánico. ✨
        </div>
        """, unsafe_allow_html=True)
    
    if st.button("Volver al inicio"):
        st.session_state.paso = 'inicio'
        st.rerun()