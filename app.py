import streamlit as st
from PIL import Image, ImageDraw
import io

st.set_page_config(page_title="Aventura Botánica", page_icon="🌿")

def crear_animacion_pixel_art():
    frames = []
    # Dibujamos 20 cuadros para el movimiento
    for f in range(20):
        # Lienzo de 128x80 (estilo GameBoy Wide)
        img = Image.new('RGB', (128, 80), (135, 206, 235)) # Cielo azul
        d = ImageDraw.Draw(img)
        
        # --- EL JARDÍN ---
        d.rectangle([0, 50, 128, 80], fill=(34, 139, 34)) # Pasto
        # Unas floresitas de colores
        for i in range(0, 128, 15):
            d.point([(i, 55), (i+1, 56)], fill=(255, 105, 180)) # Rosas
            
        # El arco del Jardín Botánico (al final del camino)
        d.rectangle([100, 20, 125, 50], outline=(101, 67, 33), width=2) # Arco madera
        
        # --- MOVIMIENTO ---
        paso = f * 4
        
        # CHICO EN SILLA DE RUEDAS (Rojo y Gris)
        c_x, c_y = 10 + paso, 45
        d.rectangle([c_x+2, c_y, c_x+6, c_y+6], fill=(255, 200, 150)) # Cabeza
        d.rectangle([c_x+1, c_y+6, c_x+7, c_y+12], fill=(50, 50, 200)) # Camisa
        d.ellipse([c_x-1, c_y+10, c_x+8, c_y+18], outline=(100, 100, 100), width=2) # Rueda
        
        # CHICA (Vestido verde, empujando)
        g_x, g_y = paso - 5, 42
        d.rectangle([g_x+2, g_y, g_x+6, g_y+6], fill=(255, 200, 150)) # Cabeza
        d.rectangle([g_x+1, g_y+6, g_x+7, g_y+18], fill=(255, 105, 180)) # Vestido
        d.line([g_x+6, g_y+10, c_x+1, g_y+12], fill=(255, 200, 150), width=1) # Brazo
        
        # Re-escalar para que se vea "Pixel Art" grande y nítido
        img = img.resize((512, 320), resample=Image.NEAREST)
        frames.append(img)
    
    # Guardar en memoria
    out = io.BytesIO()
    frames[0].save(out, format='GIF', save_all=True, append_images=frames[1:], duration=100, loop=0)
    return out.getvalue()

# --- INTERFAZ ---
st.title("🎒 ¿Lista para la aventura?")

if 'ver_escena' not in st.session_state:
    st.session_state.ver_escena = False

if not st.session_state.ver_escena:
    if st.button("¡SÍ, VAMOS! 😍", use_container_width=True):
        st.session_state.ver_escena = True
        st.rerun()
else:
    # Genera la animación automáticamente
    gif_binario = crear_animacion_pixel_art()
    st.image(gif_binario)
    
    # La nota tipo burbuja
    st.markdown("""
        <div style="background:#fff9c4; border:3px solid #fbc02d; padding:20px; border-radius:10px; font-family:monospace;">
            <h3 style="margin:0; color:#f57f17;">📍 NOTA:</h3>
            <p style="font-size:18px;">Nos vemos a la <b>1:00 PM</b> en el Jardín Botánico.</p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("Volver"):
        st.session_state.ver_escena = False
        st.rerun()
