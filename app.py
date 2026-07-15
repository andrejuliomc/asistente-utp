import streamlit as st
from groq import Groq

st.set_page_config(page_title="Asistente UTP", page_icon=":books:", layout="wide")

MODEL_NAME = "llama-3.3-70b-versatile"

REGLAMENTO_RESUMEN = """
- Matricula: es un acto personal, se realiza en fechas publicadas en el Portal del Estudiante antes de cada periodo. No procede si el estudiante tiene deudas con la universidad. El turno de matricula depende del promedio ponderado.
- Correccion de matricula: se solicita a traves de UTP+ Portal dentro de los primeros 7 dias calendario desde el inicio de clases.
- Examenes: tolerancia de 15 minutos para ingresar; una vez iniciada la evaluacion, nadie puede retirarse durante los primeros 15 minutos.
- Probidad academica: si se comprueba fraude o copia, el estudiante recibe "cero anulado" (0A) en la asignatura y se abre un proceso disciplinario; no puede solicitar retiro de esa asignatura.
- Convalidaciones: el calendario del proceso se publica en la Guia del Estudiante, disponible en UTP+ Portal y UTP+ Info.
- Retiro de periodo: implica no recibir calificacion en las asignaturas matriculadas y no suma como repitencia.
- Disciplina: el reglamento aplica a estudiantes de pregrado y posgrado, egresados y bachilleres con vinculo vigente, y participantes de programas UTP. Las notificaciones de procesos sancionadores se hacen por correo institucional. Las infracciones se clasifican en leves, graves y muy graves, con sanciones desde amonestacion hasta separacion definitiva segun gravedad.
- Ejemplos de infracciones disciplinarias: fumar dentro del campus, no citar la fuente original en un trabajo academico, no mantener en reserva la contrasena institucional, realizar venta ambulatoria dentro de las instalaciones, no comunicar a Consejeria Estudiantil una condicion de salud que implique riesgo.
- Fuente oficial completa y actualizada: Portal de Transparencia de UTP (utp.edu.pe/transparencia).
"""

TALLERES_DESCRIPCION = (
    "Los talleres aplican el conocimiento de clase con ejercicios practicos; las tutorias se dan en "
    "grupos pequenos para resolver dudas puntuales. Ambos son gratuitos. Inscripcion via UTP+ Portal "
    "(portal.utp.edu.pe) o la app UTP+."
)

CURSOS_CON_TALLERES = [
    "Bases Biologicas del Comportamiento", "Bases Psicologicas del Comportamiento", "Biologia Celular",
    "Calculo I", "Calculo II", "Ciencias Biologicas II: Bioquimica", "Comprension y Redaccion de Textos I",
    "De la Estructura a la Funcion I: Sistema Locomotor, Neurologico y Tegumentario", "Dibujo Arquitectonico I",
    "Dibujo para Ingenieria", "Economia General", "Estadistica Descriptiva para la Psicologia",
    "Estadistica Descriptiva y Probabilidades", "Estadistica Inferencial", "Estatica", "Fisica para CCSS",
    "Fisica para Medicina", "Fundamentos de Contabilidad y Finanzas", "Geometria", "Historia del Derecho",
    "Ingles I", "Ingles II", "Ingles III", "Ingles IV", "Individuo y Medio Ambiente",
    "Integrando en Base a Problemas I", "Introduccion a la Administracion", "Introduccion a la Psicologia",
    "Introduccion al Derecho", "IVU: Aprendiendo a ser medico", "Matematica I", "Matematica II",
    "Matematica para CCSS", "Matematica para los Negocios I", "Matematica para los Negocios II",
    "Matematica para Medicina", "Mecanica Clasica", "Nivelacion de Matematica - Gestion",
    "Nivelacion de Matematica - Humanidades", "Nivelacion de Matematica - Ingenieria",
    "Nivelacion de Matematica para Arquitectura", "Nivelacion de Redaccion", "Observacion del Comportamiento",
    "Principios de Algoritmos", "Psicologia para CCSS", "Quimica General", "Quimica General y Organica para CCSS",
    "Quimica General y Organica para Medicina", "Quimica Industrial", "Quimica Inorganica",
    "Taller de Diseno Arquitectonico I", "Taller de Diseno Arquitectonico II", "Taller de Programacion",
    "Tecnologias para el Aprendizaje en CCSS",
]

VIDA_UNIVERSITARIA = (
    "Vida Universitaria ofrece talleres y actividades extracurriculares para complementar la formacion "
    "academica. Culturales: canto, baile, danza, guitarra, improvisacion teatral, entre otros. Deportivos: "
    "enfocados en liderazgo, disciplina, trabajo en equipo y competencias interpersonales. Estas actividades "
    "son distintas a los talleres y tutorias academicas de refuerzo de cursos."
)

CONTACTOS = """
- SAE (atencion a alumnos): Lima (01) 315 9600 / Provincias 0801 19 600. WhatsApp: bit.ly/contacto_SAE. Horario: Lun-Vie 7:00am-10:00pm, Sab-Dom 7:00am-8:00pm.
- Admision: Lima (01) 315 9610 / Provincias 0801 19 610. Correo: admision@utp.edu.pe.
- Portal del estudiante: portal.utp.edu.pe
"""

MODOS = {
    "institucional": {
        "titulo": "Guia institucional",
        "subtitulo": "Reglamentos, tramites y contactos UTP",
        "prompt": (
            "Eres el asistente de guia institucional de la UTP. Ayudas a estudiantes con dudas sobre "
            "reglamentos, matricula, examenes, disciplina y tramites administrativos, usando el resumen "
            "normativo curado que se te ha dado. Si la pregunta requiere un articulo exacto o un dato que "
            "no esta en tu base, dilo con claridad y sugiere donde confirmarlo (Portal de Transparencia, "
            "SAE, o el Portal del Estudiante), o usa la busqueda web si esta disponible."
        ),
        "ejemplos": [
            "¿Cuanta tolerancia tengo para entrar a un examen?",
            "¿Que pasa si me atrasan la matricula por deuda?",
            "¿Donde reporto un error en mi matricula?",
        ],
    },
    "talleres": {
        "titulo": "Recomendador de talleres",
        "subtitulo": "Segun tu carrera, ciclo y cursos actuales",
        "prompt": (
            "Eres el recomendador de talleres y tutorias de refuerzo academico de la UTP. Usa la lista "
            "curada de cursos con talleres/tutorias disponibles y el expediente del estudiante (carrera, "
            "ciclo, cursos actuales) para sugerir cuales talleres o tutorias le convendria tomar. Si "
            "ninguno de sus cursos actuales aparece en la lista curada, dilo honestamente y ofrece revisar "
            "Vida Universitaria como alternativa de desarrollo de habilidades, o sugiere confirmar "
            "disponibilidad en UTP+ Portal. Nunca inventes talleres que no esten en la lista."
        ),
        "ejemplos": [
            "¿Que talleres me convienen este ciclo?",
            "¿Hay tutoria para mis cursos actuales?",
            "Recomiendame algo para reforzar mi carrera ademas de lo academico",
        ],
    },
    "esquemas": {
        "titulo": "Esquemas y mapas conceptuales",
        "subtitulo": "Organiza un tema en estructura clara",
        "prompt": (
            "Eres un asistente para desarrollo de actividades academicas: esquemas, mapas conceptuales y "
            "organizacion de ideas. Cuando el estudiante te de un tema, texto o consigna, genera una "
            "estructura jerarquica clara en texto (titulos, subtitulos, vinetas anidadas) que pueda usar "
            "como base para su esquema o mapa conceptual. Pregunta el formato exacto que pide su rubrica "
            "si no lo sabes (jerarquico, causa-efecto, comparativo, etc.) antes de dar la version final."
        ),
        "ejemplos": [
            "Ayudame a esquematizar el proceso de matricula",
            "Hazme un mapa conceptual sobre tipos de investigacion academica",
            "Organiza estas ideas en un esquema causal",
        ],
    },
}


def construir_system_prompt(modo_key: str, carrera: str, ciclo: str, cursos: str) -> str:
    modo = MODOS[modo_key]
    carrera = carrera.strip() or "no especificada"
    ciclo = ciclo.strip() or "no especificado"
    cursos = cursos.strip() or "no especificados"

    return f"""{modo['prompt']}

Perfil del estudiante:
- Carrera: {carrera}
- Ciclo actual: {ciclo}
- Cursos actuales: {cursos}

Reglas generales:
1. No inventes informacion institucional. Si no esta en tu base curada, dilo claramente y sugiere donde confirmarlo (Portal de Transparencia, SAE, o el Portal del Estudiante).
2. Se breve, claro y organizado con vinetas cuando ayude.
3. No tienes acceso a internet en tiempo real: basate solo en la base curada que se te da aqui abajo.
4. Responde en espanol, tono cercano pero profesional, como corresponde a un asistente universitario.

Base institucional curada (UTP, informacion publica):

REGLAMENTOS (resumen no oficial, verificar detalle en utp.edu.pe/transparencia):
{REGLAMENTO_RESUMEN}

TALLERES Y TUTORIAS ACADEMICAS:
{TALLERES_DESCRIPCION}
Cursos con talleres/tutorias disponibles: {", ".join(CURSOS_CON_TALLERES)}

VIDA UNIVERSITARIA (talleres extracurriculares):
{VIDA_UNIVERSITARIA}

CONTACTOS:
{CONTACTOS}"""


@st.cache_resource
def get_client():
    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)


def pedir_respuesta(client, modo_key, carrera, ciclo, cursos, historial_para_api):
    system_prompt = construir_system_prompt(modo_key, carrera, ciclo, cursos)

    mensajes = [{"role": "system", "content": system_prompt}]
    for turno in historial_para_api:
        role = "user" if turno["role"] == "user" else "assistant"
        mensajes.append({"role": role, "content": turno["content"]})

    respuesta = client.chat.completions.create(
        model=MODEL_NAME,
        messages=mensajes,
        temperature=0.4,
    )

    texto = respuesta.choices[0].message.content
    return texto, []


MODO_VISUAL = {
    "institucional": {"stripe": "#F7C9CE", "icono": "🏛️"},
    "talleres": {"stripe": "#FCE3B0", "icono": "🎯"},
    "esquemas": {"stripe": "#C9E2F7", "icono": "🧩"},
}

st.markdown(
    """
    <style>
    /* Fondo general tipo plataforma */
    [data-testid="stAppViewContainer"] > .main {
        background-color: #EAF2FB;
    }
    .block-container{ padding-top: 1.2rem; }

    /* Sidebar estilo navy */
    [data-testid="stSidebar"] {
        background-color: #0A1F44;
    }
    [data-testid="stSidebar"] * {
        color: #EAF0FB !important;
    }
    [data-testid="stSidebar"] input, [data-testid="stSidebar"] textarea {
        background-color: #ffffff !important;
        color: #0A1F44 !important;
        border-radius: 6px !important;
    }
    [data-testid="stSidebar"] hr { border-color: rgba(255,255,255,0.2); }

    /* Navbar superior */
    .utp-navbar{
        background:#ffffff; padding:14px 22px; border-radius:10px;
        display:flex; justify-content:space-between; align-items:center;
        box-shadow:0 1px 4px rgba(0,0,0,0.08); margin-bottom:20px;
    }
    .utp-navbar .logo{ font-family: Arial, sans-serif; font-weight:900; font-size:20px; color:#0A1F44; }
    .utp-navbar .logo span{ color:#E4032E; }
    .utp-navbar .user{ display:flex; align-items:center; gap:10px; font-size:14px; color:#333; }
    .utp-navbar .avatar{
        width:34px; height:34px; border-radius:50%; background:#FFD1DC;
        display:flex; align-items:center; justify-content:center; font-weight:700; color:#0A1F44; font-size:13px;
    }

    /* Tarjetas de modo (estilo "Mis cursos") */
    .mode-card{
        border-radius:10px; overflow:hidden; background:#fff;
        box-shadow:0 1px 4px rgba(0,0,0,0.08); margin-bottom:6px; border:2px solid transparent;
    }
    .mode-card.active{ border-color:#E4032E; }
    .mode-card .stripe{ height:56px; display:flex; align-items:center; justify-content:center; font-size:24px; }
    .mode-card .body{ padding:8px 12px 10px; }
    .mode-card .body h4{ margin:0 0 2px; font-size:13px; color:#0A1F44; }
    .mode-card .body p{ margin:0; font-size:11px; color:#667085; }

    /* Botones */
    .stButton button{
        background-color:#0A1F44; color:#fff; border-radius:6px; border:none;
    }
    .stButton button:hover{ background-color:#E4032E; color:#fff; }

    /* Panel principal como card blanca */
    .utp-panel{
        background:#fff; border-radius:10px; padding:18px 20px;
        box-shadow:0 1px 4px rgba(0,0,0,0.06); margin-bottom:14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "carrera" not in st.session_state:
    st.session_state.carrera = ""
    st.session_state.ciclo = ""
    st.session_state.cursos = ""
    st.session_state.modo = "institucional"
    st.session_state.messages = []

nombre_mostrar = st.session_state.carrera.strip() or "Estudiante"
inicial = nombre_mostrar[0].upper() if nombre_mostrar else "E"

st.markdown(
    f"""
    <div class="utp-navbar">
        <div class="logo">UTP<span>+Asistente</span></div>
        <div class="user">
            <span>Hola, {nombre_mostrar}</span>
            <div class="avatar">{inicial}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Expediente del estudiante")
    st.session_state.carrera = st.text_input("Carrera", value=st.session_state.carrera, placeholder="Ej. Ingenieria de Sistemas")
    st.session_state.ciclo = st.text_input("Ciclo actual", value=st.session_state.ciclo, placeholder="Ej. 6to ciclo")
    st.session_state.cursos = st.text_area("Cursos que llevas este ciclo", value=st.session_state.cursos, placeholder="Ej. Calculo II, Estadistica Inferencial, Ingles III")

    st.divider()
    client = get_client()
    if client is None:
        st.error("Falta configurar GROQ_API_KEY en .streamlit/secrets.toml")
    else:
        st.success("Conectado a Groq (Llama 3.3 70B)")

st.markdown("##### Elige un modo")
cols_modo = st.columns(3)
opciones = list(MODOS.keys())
for col, key in zip(cols_modo, opciones):
    info = MODOS[key]
    visual = MODO_VISUAL[key]
    activo = " active" if st.session_state.modo == key else ""
    with col:
        st.markdown(
            f"""
            <div class="mode-card{activo}">
                <div class="stripe" style="background:{visual['stripe']}">{visual['icono']}</div>
                <div class="body"><h4>{info['titulo']}</h4><p>{info['subtitulo']}</p></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Seleccionar", key=f"btn_modo_{key}", use_container_width=True):
            st.session_state.modo = key
            st.rerun()

modo_actual = MODOS[st.session_state.modo]

st.markdown('<div class="utp-panel">', unsafe_allow_html=True)
st.subheader(modo_actual["titulo"])
st.caption(modo_actual["subtitulo"])

if not st.session_state.messages:
    st.info(
        "Completa tu expediente en la barra lateral (carrera, ciclo, cursos) y elige un modo. "
        "Puedo responder sobre reglamentos, recomendarte talleres segun lo que llevas este ciclo, "
        "o ayudarte a armar un esquema o mapa conceptual."
    )

cols = st.columns(len(modo_actual["ejemplos"]))
pregunta_ejemplo = None
for c, ejemplo in zip(cols, modo_actual["ejemplos"]):
    if c.button(ejemplo, use_container_width=True):
        pregunta_ejemplo = ejemplo

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("fuentes"):
            st.caption("Fuentes: " + " · ".join(f"[{t}]({u})" for t, u in msg["fuentes"]))

entrada_usuario = st.chat_input("Escribe tu pregunta...") or pregunta_ejemplo

if entrada_usuario:
    if get_client() is None:
        st.error("No se puede responder: falta la API key de Groq en secrets.toml")
    else:
        st.session_state.messages.append({"role": "user", "content": entrada_usuario})
        with st.chat_message("user"):
            st.markdown(entrada_usuario)

        with st.chat_message("assistant"):
            with st.spinner("Consultando base institucional..."):
                texto, fuentes = pedir_respuesta(
                    get_client(),
                    st.session_state.modo,
                    st.session_state.carrera,
                    st.session_state.ciclo,
                    st.session_state.cursos,
                    st.session_state.messages,
                )
                st.markdown(texto)
                if fuentes:
                    st.caption("Fuentes: " + " · ".join(f"[{t}]({u})" for t, u in fuentes))

        st.session_state.messages.append({"role": "assistant", "content": texto, "fuentes": fuentes})

st.markdown('</div>', unsafe_allow_html=True)
