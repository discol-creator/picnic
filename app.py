import streamlit as st
from PIL import Image, ImageDraw
import io

# Configuración de página
st.set_page_config(page_title="Aventura Botánica", page_icon="🌿")

# --- MOTOR DE ANIMACIÓN PIXEL ART ---
def generar_gif_aventura():
    frames = []
    # Tamaño pequeño para efecto Pixel Art (64x64)
    canvas_size = 64
    
    for i in range(20):  # 20 cuadros de animación
        # Creamos un cuadro nuevo (Fondo cielo y pasto)
        img = Image.new('RGB', (canvas_size, canvas_size), (135, 206, 235)) # Cielo
        draw = ImageDraw.Draw(img)
        
        # Dibujamos el suelo (Pasto)
        draw.rectangle([0, 45, 64, 64], fill=(34, 139, 34))
        
        # Dibujamos unas flores pixeladas simples
        for f in range(5):
            draw.point([(10+f*12, 48), (11+f*12, 48)], fill=(255, 105, 180))
            
        # Movimiento horizontal basado en el frame 'i'
        pos_x = (i * 2) - 10
        
        # 👩 CHICA (Píxeles básicos)
        # Cuerpo (azul), Cabeza (piel), Cabello (café)
        draw.rectangle([pos_x, 32, pos_x+4, 44], fill=(0, 0, 255)) # Vestido
        draw.rectangle([pos_x, 28, pos_x+4, 32], fill=(255, 224, 189)) # Cara
        draw.rectangle([pos_x-1, 26, pos_x+5, 29], fill=(139, 69, 19)) # Pelo
        
        # ♿ PERSONA EN SILLA DE RUEDAS
        px_silla = pos_x + 8
        draw.rectangle([px_silla, 35, px_silla+6, 42], fill=(200, 0, 0)) # Camiseta
        draw.rectangle([px_silla+1, 31, px_silla+5, 35], fill=(255, 224, 189)) # Cara
        draw.ellipse([px_silla-2, 38, px_silla+6, 46], outline=(50, 50, 50), width=1) # Rueda
        
        # Escalar la imagen para que se vea pixelada pero grande
        img_rescaled = img.resize((400, 400), resample=Image.NEAREST)
        frames.append(img_rescaled)

    # Guardar en un buffer de memoria como GIF
    buf = io.BytesIO()
    frames[0].save(buf, format='GIF', save_all=True, append_images=frames[1:], duration=100, loop=0)
    return buf.getvalue()

# --- INTERFAZ DE STREAMLIT ---
st.markdown("""
    <style>
    .nota-burbuja {
        background: #fff; border: 3px solid #000; padding: 15px;
        border-radius: 10px; font-family: monospace; box-shadow: 4px 4px 0px #888;
    }
    </style>
""", unsafe_allow_html=True)

if 'aventura' not in st.session_state:
    st.session_state.aventura = False

if not st.session_state.aventura:
    st.title("🎒 ¿Lista para la aventura?")
    if st.button("¡SÍ, VAMOS!"):
        st.session_state.aventura = True
        st.rerun()
else:
    # Generamos el GIF al vuelo
    gif_data = generar_gif_aventura()
    
    st.image(gif_data)
    
    # La nota solicitada
    st.markdown("""
        <div class="nota-burbuja">
            💬 <b>El Dominio:</b><br>
            Nos vemos a la 1:00 PM en el Jardín Botánico. 🌿🌸
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("Reiniciar"):
        st.session_state.aventura = False
        st.rerun()
