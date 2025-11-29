import streamlit as st
import google.generativeai as genai

# Título y configuración de la página
st.set_page_config(page_title="Generador de Rúbricas", page_icon="📝")
st.title("📝 Asistente de Evaluación Docente")
st.markdown("Genera rúbricas profesionales para tus clases en segundos usando IA.")

# --- BARRA LATERAL (Configuración) ---
with st.sidebar:
    st.header("Configuración")
    # En un entorno real, la API Key debe ir en 'secrets', pero para el taller la pedimos aquí
    api_key = st.text_input("Ingresa tu Google API Key", type="password")
    st.info("Obtén tu clave en aistudio.google.com")

# --- INTERFAZ PRINCIPAL ---
tema = st.text_input("¿Qué tema o actividad vas a evaluar?", placeholder="Ej: Ensayo sobre Cien Años de Soledad")
grado = st.selectbox("Nivel educativo", ["Primaria", "Secundaria", "Bachillerato", "Universidad"])
criterios = st.slider("Cantidad de criterios a evaluar", 3, 6, 4)

# --- LÓGICA DE LA IA ---
if st.button("Generar Rúbrica"):
    if not api_key:
        st.error("Por favor ingresa tu API Key en la barra lateral.")
    elif not tema:
        st.warning("Por favor escribe un tema.")
    else:
        # Configuración del modelo
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # El Prompt (Instrucción experta)
        prompt = f"""
        Actúa como un experto en pedagogía y evaluación. 
        Crea una rúbrica de evaluación en formato de tabla (Markdown) para el tema: '{tema}'.
        Nivel educativo: {grado}.
        Debe tener exactamente {criterios} criterios de evaluación.
        Usa una escala de: Superior, Alto, Básico, Bajo.
        Sé constructivo y claro en las descripciones.
        """

        with st.spinner('Creando rúbrica con IA...'):
            try:
                response = model.generate_content(prompt)
                st.markdown("### Resultado:")
                st.markdown(response.text)
                st.success("¡Rúbrica generada con éxito!")
            except Exception as e:
                st.error(f"Ocurrió un error: {e}")

# Pie de página
st.markdown("---")
st.caption("Herramienta desarrollada con tecnología Google Gemini")