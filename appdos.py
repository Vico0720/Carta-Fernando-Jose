import streamlit as st
import time

# Define las preguntas y respuestas
preguntas_y_respuestas = [
    {
        "pregunta": "¿Cuántos títulos tiene la liga?",
        "respuesta": "31",
        "feedback_correcto": "¡Correcto! 🎉 Bueno, según Wikipedia, jajaja (ese solo fue un bonus, ¡xd!)",
        "feedback_incorrecto": "Nouu... inténtalo de nuevo, burrito 😉"
    },
    {
        "pregunta": "¿Cómo se llama la persona más especial para mí?",
        "respuesta": "Fernando",
        "feedback_correcto": "¡Exacto! 💕",
        "feedback_incorrecto": "Mmm... sigue participando... Pista: ¡hoy cumple años! 😅"
    },
    {
        "pregunta": "¿Cuál es mi apodo favorito? (No es burrito)",
        "respuesta": "Princesa",
        "feedback_correcto": "¡Muy bien! En efecto, ese es, jaja. 🥰",
        "feedback_incorrecto": "¡Nou, ese no es! Empieza con P_ _ _ _ _ _ _ 👑😉"
    },
    {
        "pregunta": "¿Qué crees que me gusta más de ti?",
        "opciones": ["Tu carita", "Tus ojitos", "Tus hombros"],
        "respuesta": "Tus ojitos",
        "feedback_correcto": "¡Correcto! Tus ojitos me encantan. 😍",
        "feedback_incorrecto": "¡Nop! Inténtalo de nuevo. 😉"
    },
    {
        "pregunta": "¿Qué día empezamos a salir?",
        "respuesta": "23 de mayo",
        "feedback_correcto": "¡Sí! Aunque esa estuvo muy fácil. �",
        "feedback_incorrecto": "¡No, no es esa fecha! ¡Recuerda bien! 🤔"
    },
    {
        "pregunta": "En una escala del 1 al 10, ¿cuánto me quieres?",
        "respuesta": "7",
        "feedback_correcto": "¡Correcto! Porque 7 es mejor que el 10. 😂",
        "feedback_incorrecto": "¡Esa no es la respuesta! 😜"
    },
    {
        "pregunta": "¿Cuántos hijos vamos a tener?",
        "respuesta": "3",
        "feedback_correcto": "¡Sí! 👨‍👩‍👧‍👦 ¡Tú muy bien! ✨",
        "feedback_incorrecto": "¡Ay, mi amor! Piensa en grande... xd.😜"
    }
]

# Función para el efecto de máquina de escribir
def escribir_texto(texto, velocidad=0.06): # Velocidad ajustada para ser más lenta
    placeholder = st.empty()
    display_text = ""
    for char in texto:
        display_text += char
        placeholder.markdown(f'<div class="final-message-card"><p style="font-size:20px; text-align:center; font-weight: bold; color: #212121;">{display_text}</p></div>', unsafe_allow_html=True) # Texto oscuro
        time.sleep(velocidad)
    return True # Indicar que el texto ha terminado de escribirse

# --- Configuración de la aplicación ---
# Configurar la página (debe ser la primera función de Streamlit)
st.set_page_config(page_title="Para Fernando ❤️", page_icon="💖", layout="centered")

st.markdown(
    """
    <style>
    @keyframes heartbeat {
        0% { transform: scale(1); }
        50% { transform: scale(1.1); }
        100% { transform: scale(1); }
    }
    
    @keyframes float {
        0% { transform: translateY(0); opacity: 1; }
        100% { transform: translateY(-1000px); opacity: 0; }
    }

    /* Fondo de color morado suave para toda la aplicación */
    .stApp {
        background-color: #e0f7fa; /* Azul celeste muy claro */
    }
    .main {
        background-color: #e0f7fa; /* Aplicar el mismo color al contenedor principal */
        border-radius: 15px;
        backdrop-filter: blur(10px);
        box-shadow: 0 0 20px rgba(0, 0, 0, 0.2);
    }
    .st-emotion-cache-183n071 { /* Este es un contenedor interno de Streamlit, también le ponemos el fondo */
        background: transparent;
    }
    /* Estilo de texto general para asegurar que sea oscuro */
    h1, h2, h3, h4, h5, h6, p, .stMarkdown {
        color: #212121; /* Color gris oscuro para el texto principal */
    }
    .rounded-box {
        background-color: #e3f2fd; /* Azul claro para la caja inicial */
        padding: 20px;
        border-radius: 15px;
        box-shadow: 5px 5px 15px rgba(0,0,0,0.1);
    }
    .main-title {
        color: #039be5; /* Azul medio para el título */
        text-align: center;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
        animation: heartbeat 1.5s infinite;
    }
    .start-button button {
        background-image: linear-gradient(45deg, #42a5f5, #1e88e5); /* Gradiente de azules */
        color: white !important;
        font-size: 1.5em;
        font-weight: bold;
        border: none;
        padding: 20px 40px;
        border-radius: 50px;
        box-shadow: 0 4px 15px rgba(66, 165, 245, 0.4); /* Sombra azul */
        transition: transform 0.2s ease-in-out;
    }
    .start-button button:hover {
        transform: scale(1.05);
    }
    .heart {
        position: fixed;
        color: #ef5350; /* Rojo suave para los corazones */
        font-size: 2em;
        animation: float 10s ease-in infinite;
        z-index: 1000;
    }
    .heart:nth-child(1) { left: 10%; animation-duration: 9s; animation-delay: 1s; }
    .heart:nth-child(2) { left: 20%; animation-duration: 11s; animation-delay: 2s; }
    .heart:nth-child(3) { left: 30%; animation-duration: 10s; animation-delay: 3s; }
    .heart:nth-child(4) { left: 40%; animation-duration: 8s; animation-delay: 4s; }
    .heart:nth-child(5) { left: 50%; animation-duration: 12s; animation-delay: 5s; }
    .heart:nth-child(6) { left: 60%; animation-duration: 9s; animation-delay: 6s; }
    .heart:nth-child(7) { left: 70%; animation-duration: 10s; animation-delay: 7s; }
    .heart:nth-child(8) { left: 80%; animation-duration: 11s; animation-delay: 8s; }
    .heart:nth-child(9) { left: 90%; animation-duration: 12s; animation-delay: 9s; }
    
    .final-message-card {
        background: #e3f2fd; /* Azul claro para la tarjeta final */
        border: 2px solid #039be5; /* Borde azul */
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 8px 20px rgba(3, 155, 229, 0.3); /* Sombra azul */
        text-align: center;
        max-width: 600px;
        margin: auto;
    }
    .final-message-card p {
        color: #212121; /* Asegurar que el texto dentro de la tarjeta final sea oscuro */
    }
    .secret-button button {
        background-color: #bbdefb; /* Azul muy claro para botones secretos */
        color: #2196f3 !important; /* Azul más oscuro para texto */
        border: 1px solid #2196f3;
        border-radius: 10px;
        padding: 8px 15px;
        font-size: 0.9em;
        margin-top: 10px;
        transition: background-color 0.2s;
    }
    .secret-button button:hover {
        background-color: #90caf9; /* Azul más claro al pasar el mouse */
    }
    /* Asegurar que el texto dentro de los mensajes secretos sea oscuro */
    .secret-button + div p {
        color: #212121 !important;
    }
    .fin-button button {
        background-color: #4CAF50; /* Green */
        color: white;
        padding: 10px 20px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        font-size: 16px;
        margin: 4px 2px;
        cursor: pointer;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        transition-duration: 0.4s;
    }
    .fin-button button:hover {
        background-color: #45a049;
        box-shadow: 0 6px 12px rgba(0,0,0,0.3);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Inicializar el estado de la sesión para el progreso del cuestionario
if "paso" not in st.session_state:
    st.session_state.paso = -1
if "show_love_message" not in st.session_state:
    st.session_state.show_love_message = False
if "show_no_press_message" not in st.session_state:
    st.session_state.show_no_press_message = False
if "show_gift_hint" not in st.session_state:
    st.session_state.show_gift_hint = False
if "gift_hint_start_time" not in st.session_state: # Para controlar el tiempo del regalo
    st.session_state.gift_hint_start_time = None
if "show_final_extra_photos" not in st.session_state: # Controla la visibilidad de las fotos extra
    st.session_state.show_final_extra_photos = False
if "typewriter_done_final_message" not in st.session_state: # Para controlar si el mensaje final ya se escribió
    st.session_state.typewriter_done_final_message = False


# Ocultar el contenido principal cuando se llega al final
if st.session_state.paso < len(preguntas_y_respuestas):
    # Título de la carta
    st.title("💌 Regalo de cumpleaños 💌")
    st.write("📅 03-09-2025")
    
    st.markdown(
        """
        <div class="rounded-box">
        <h2 class="main-title">Feliz cumpleaños mi amor bonito 🎂</h2>
        <p style="font-size:18px;">
        Hice esta pequeña sorpresa para recordarte lo mucho que te quiero 💖
        y lo importante que eres en mi vida, así que espero que te guste mucho ✨
        </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Barra de progreso
    if st.session_state.paso > -1:
        progreso = (st.session_state.paso / len(preguntas_y_respuestas))
        st.progress(progreso)

    # Botón para comenzar
    if st.session_state.paso == -1:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown('<div class="start-button">', unsafe_allow_html=True)
            if st.button("💝 Vamos a comenzar, ¡oqueii! "):
                st.write("¡Perfecto! Tengo unas preguntitas para ti 😏, no te preocupes, ¡son cortitas, chiquitas, bebés!")
                st.session_state.paso = 0
                st.rerun() # Added rerun here to immediately show the first question
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        # Botones secretos después de iniciar
        col_love, col_nopress = st.columns([1, 1])
        with col_love:
            st.markdown('<div class="secret-button">', unsafe_allow_html=True)
            if st.button("Clic si me quieres 💖"):
                st.session_state.show_love_message = not st.session_state.show_love_message
            st.markdown('</div>', unsafe_allow_html=True)
            if st.session_state.show_love_message:
                st.markdown(
                    """
                    <div style="background-color:#e3f2fd; padding:15px; border-radius:10px; margin-top:10px; border: 1px dashed #039be5;">
                    <p style="font-size:16px; text-align:center; color:#039be5;">
                    Gracias, mi amor bonito, por hacer mis días más lindos, 
                    perdón por ser complicada a veces, pero gracias por quedarte. ¡Te amo mucho! 🥰
                    </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        with col_nopress:
            st.markdown('<div class="secret-button">', unsafe_allow_html=True)
            if st.button("No presionar 🚫"):
                st.session_state.show_no_press_message = not st.session_state.show_no_press_message
            st.markdown('</div>', unsafe_allow_html=True)
            if st.session_state.show_no_press_message:
                st.markdown(
                    """
                    <div style="background-color:#e3f2fd; padding:15px; border-radius:10px; margin-top:10px; border: 1px dashed #ef5350;">
                    <p style="font-size:16px; text-align:center; color:#ef5350;">
                    ¡Ni caso me haces, pero así me encantas, besito! ❤️
                    </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


    # --- Lógica del cuestionario ---
    # Itera sobre cada pregunta
    if st.session_state.paso >= 0 and st.session_state.paso < len(preguntas_y_respuestas):
        item_actual = preguntas_y_respuestas[st.session_state.paso]
        
        if "opciones" in item_actual: # Es una pregunta de radio
            st.markdown(f"<p style='color:#212121;'>👉 {item_actual['pregunta']}</p>", unsafe_allow_html=True) # Asegurar texto oscuro
            respuesta_usuario = st.radio("", item_actual['opciones'], key=f"pregunta_{st.session_state.paso}")
        else: # Es una pregunta de texto
            respuesta_usuario = st.text_input(f"👉 {item_actual['pregunta']}", key=f"pregunta_{st.session_state.paso}")

        if st.button("Da clic", key=f"boton_{st.session_state.paso}"):
            if respuesta_usuario.lower().strip() == item_actual['respuesta'].lower().strip():
                st.success(item_actual['feedback_correcto'])
                st.balloons() # Corazones o globos en cada respuesta correcta
                time.sleep(2.5) # Esperar un poco para que el efecto se vea
                st.session_state.paso += 1
                st.rerun() # This will force a re-render to ensure the state update is processed
            else:
                st.error(item_actual['feedback_incorrecto'])
    
    # Botón "Quiero mi regalo"
    if st.session_state.paso >= 3 and st.session_state.paso < len(preguntas_y_respuestas):
        # Mostrar el botón solo si el mensaje no está activo o ya ha expirado
        if not st.session_state.show_gift_hint:
            st.markdown('<div class="secret-button">', unsafe_allow_html=True)
            if st.button("Quiero mi regalo 🎁"):
                st.session_state.show_gift_hint = True
                st.session_state.gift_hint_start_time = time.time()
                st.rerun() # Forzar rerun para mostrar el mensaje
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Mostrar el mensaje del regalo si está activo y dentro del tiempo límite
        if st.session_state.show_gift_hint:
            current_time = time.time()
            hint_duration = 4 # Duración del mensaje en segundos
            
            if st.session_state.gift_hint_start_time and (current_time - st.session_state.gift_hint_start_time > hint_duration):
                # El tiempo ha expirado, ocultar el mensaje y el botón para la próxima vez
                st.session_state.show_gift_hint = False
                st.session_state.gift_hint_start_time = None
                st.rerun() # Forzar rerun para ocultar el mensaje
            else:
                # Mostrar el mensaje del regalo
                st.markdown(
                    """
                    <div style="background-color:#e3f2fd; padding:15px; border-radius:10px; margin-top:10px; border: 1px dashed #039be5;">
                    <p style="font-size:16px; text-align:center; color:#039be5;">
                    ¡Pacienciaaa, mi vida, ya solo faltan unas preguntitas! 😉
                    </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


# Lógica para el final del cuestionario
if st.session_state.paso >= len(preguntas_y_respuestas):
    # Animación de corazones flotantes
    for _ in range(9):
        st.markdown('<div class="heart">💖</div>', unsafe_allow_html=True)
    
    st.markdown(
        """
        <h2 style="color:#ef5350; text-align:center;">🎁 ¡Sorpresa final! 🎁</h2>
        <p style="font-size:18px; text-align:center; color:#212121;">
        Preciosote, gracias por estar en mi vida, ¡en serio amo verte sonreír! ❤️
        ¡Te amo con todo mi corazón! 💕
        </p>
        """,
        unsafe_allow_html=True
    )

    # Para poner música, guarda un archivo 'musica.mp3' en la misma carpeta
    try:
        st.audio("musica.mp3", autoplay=True, loop=True) # Música que se reproduce automáticamente en loop
    except FileNotFoundError:
        st.info("🎶 Aquí debería sonar una canción romántica (sube un archivo musica.mp3)")
        
    # Sección de imágenes 1-4
    cols = st.columns(2)
    with cols[0]:
        st.image("imagen1.jpg", caption="Esta porque te gustó ❤️")
        st.image("imagen2.jpg", caption="¡Esta porque me gustó!")
    with cols[1]:
        st.image("imagen3.jpg", caption="Te ves muy feliz")
        st.image("imagen4.jpg", caption="Me haces muy feliz")

    final_message_text = """
    Mi amor, gracias por dejarme ser parte de tu vida, no tienes idea de lo importante que eres para mí. 
    Espero que este día lo pases muy bonito y que te haya gustado esto. Eres un chico muy especial 
    y te mereces muchas cosas buenas. Espero poder verte cumplir cada uno de tus sueños y metas, 
    sé que vas a llegar muy lejos, y voy a estar ahí contigo. ¡Dios te bendiga, mi niño bonito, no dejes de sonreír nunca!
    Te amo, mi burrito.
    """
    
    # Mostrar el mensaje con efecto de máquina de escribir
    if not st.session_state.typewriter_done_final_message:
        st.session_state.typewriter_done_final_message = escribir_texto(final_message_text)
        if not st.session_state.typewriter_done_final_message: # If it's still typing, rerun
            st.rerun() # This will force a re-render to continue the typewriter effect
    else:
        # Si ya se terminó de escribir, solo lo mostramos estáticamente
        st.markdown(f'<div class="final-message-card"><p style="font-size:20px; text-align:center; font-weight: bold; color: #212121;">{final_message_text}</p></div>', unsafe_allow_html=True)


    # Botón "Fin" para las fotos extra, solo si el mensaje ha terminado de escribirse
    if st.session_state.typewriter_done_final_message and not st.session_state.show_final_extra_photos:
        st.markdown('<div style="text-align:center; margin-top:30px;">', unsafe_allow_html=True)
        if st.button("Fin", key="fin_button"):
            st.session_state.show_final_extra_photos = True
            st.rerun() # Rerun to show extra photos
        st.markdown('</div>', unsafe_allow_html=True)

    # Sección de fotos extras al final, visible solo al presionar "Fin"
    if st.session_state.show_final_extra_photos:
        st.markdown("<h3 style='color:#039be5; text-align:center; margin-top:30px;'>Fotitos extra para que sí te guste la carta (¡ojalá!)</h3>", unsafe_allow_html=True)
        cols_extra = st.columns(2)
        with cols_extra[0]:
            st.image("imagen5.jpg", caption="Un CR7, ¡claro que sí, cómo de que no! ❤️")
        with cols_extra[1]:
            st.image("imagen6.jpg", caption="¡Y esta nomás porque es bien tierna!")
