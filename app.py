import streamlit as st

st.set_page_config(page_title="QA Feedback Prompt Generator", layout="wide")

st.markdown("""
<style>
.atributo-box {
    background: #fff;
    padding: 15px;
    margin-bottom: 15px;
    border-radius: 8px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.1);
}
.subatributos {
    margin-left: 20px;
}
.card {
    background: #f5f5f5;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    margin: 10px 0;
    box-shadow: 0 2px 6px rgba(0,0,0,0.1);
}
.summary-card {
    background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
    color: white;
    font-size: 18px;
    font-weight: bold;
    padding: 20px;
    margin: 10px 0;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    text-align: center;
}
.emoji {
    font-size: 30px;
    margin-right: 10px;
}
</style>
""", unsafe_allow_html=True)

# Todos los atributos y subatributos
atributos_data = {
    "Opening and Preparedness": [
        "Introducción al rol (Meta Technical Specialist) y diferenciación de rol (Marketing Pro/ Account Manager)",
        "Como la llamada complementa al anunciante con su estrategia publicitaria en Meta.",
        "Demostración de conocimiento y preparación sobre la cuenta (Vertical de negocio, campañas, estrategias comerciales, herramientas técnicas, etc)",
        "Agenda estructurada de lo que se va a trabajar"
    ],
    "Readiness Confirmation": [
        "Confirmar que el anunciante tenga todos los permisos en todas las plataformas necesarias (Partners, Adm Anuncios, Adm Eventos, Sitio web)",
        "Guiar al cliente si no está seguro de los permisos",
        "Reagendar y darle clara la info de lo que necesita para la próxima llamada"
    ],
    "Discovery": [
        "Preguntar por los objetivos que se tienen con la implementación",
        "Preguntas comerciales (Objetivos, estrategias, rendimiento de campañas)",
        "Si el anunciante tiene problemas técnicos o con las cuentas hacer preguntas"
    ],
    "Solution Explanation and Knowledge": [
        "Proporcionar la mejor herramienta/solución al anunciante",
        "Comunicar la importancia de la herramienta",
        "Demostrar experiencia sobre los productos/soluciones de Meta",
        "Explicar las caracteristicas y beneficios de las herramientas",
        "Personalizar las herramientas con casos de estudio o casos de exito",
        "Explicación de la solución",
        "Loguear correctamente en CRM"
    ],
    "Solution Implementation and Commitment": [
        "Conectar al anunciante a Webex",
        "Resolver problemas durante la implementación",
        "Compromiso con Fecha y Hora tentativa para el anunciante"
    ],
    "Commercial Reinforcement": [
        "Ligar objetivos comerciales del anunciante con las herramientas y su estrategia de marketing, metricas, proyecciones y números",
        "Valor al departamento de Marketing/Account Manager",
        "Para Prueba A/B Budget Conversations"
    ],
    "Unlocking and Upselling": [
        "Venta Cruzada sobre soluciones adicionales que sigan la estrategia del anunciante",
        "Casos de exito, buenas practicas y datos relevantes sobre esa solución adicional"
    ],
    "Objection Handling": [
        "Identificar objeciones/preocupaciones del cliente",
        "Conocer causa raiz de la objeción/preocupación",
        "Responder al anunciante sobre sus objeciones/preocupaciones",
        "Validar si el cliente está satisfecho"
    ],
    "Closing": [
        "Resumen de la llamada",
        "Validar que no hayan dudas antes del cierre",
        "Brindar agenda específica para próxima llamada",
        "Como la llamada fue beneficiosa para el anunciante",
        "Guiar al cliente para próximos agendamientos"
    ]
}

st.title("QA Feedback Prompt Generator (Manual)")

# Guardar notas por atributo
notas_atributos = {}

for attr, subattrs in atributos_data.items():
    with st.expander(attr, expanded=False):
        st.markdown('<div class="atributo-box">', unsafe_allow_html=True)
        seleccionados = []
        no_seleccionados = []

        for sub in subattrs:
            checked = st.checkbox(sub, key=f"{attr}_{sub}")
            if checked:
                seleccionados.append(sub)
            else:
                no_seleccionados.append(sub)

        nota = st.number_input(f"Nota (%) {attr}", min_value=0, max_value=100, key=f"nota_{attr}")
        notas_extra = st.text_area(f"Notas adicionales {attr}", key=f"notas_{attr}")
        notas_atributos[attr] = nota  # guardar nota para cálculo de COI, CORE y TS

        # Botón para generar prompt individual
        if st.button(f"Generar Prompt para {attr}", key=f"btn_{attr}"):
            prompt = f"""
Evalúa el atributo: {attr}
Calificación: {nota}%
Sub-atributos cumplidos ✅: {', '.join(seleccionados) if seleccionados else 'Ninguno'}
Sub-atributos no cumplidos ❌: {', '.join(no_seleccionados) if no_seleccionados else 'Ninguno'}
Notas adicionales: {notas_extra if notas_extra else 'Ninguna'}

Por favor genera un feedback profesional siguiendo esta estructura:
1. Lo que dijo ✅
2. Lo que no dijo ❌
3. Por qué es importante lo que no dijo
4. Cómo hacerlo la próxima vez con ejemplos prácticos
"""
            st.text_area(f"Prompt generado para {attr}", value=prompt, height=250)

# Mostrar COI, CORE y TS
if notas_atributos:
    total_notas = list(notas_atributos.values())
    COI = round(sum(total_notas)/len(total_notas), 2)
    CORE = notas_atributos.get("Commercial Reinforcement", 0)
    TS = notas_atributos.get("Solution Explanation and Knowledge", 0)

    st.markdown("---")
    st.subheader("📊 Resumen de calificaciones")
    st.markdown(f'<div class="summary-card"><span class="emoji">📌</span>COI (Promedio total): {COI}%</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="summary-card"><span class="emoji">💼</span>CORE (Commercial Reinforcement): {CORE}%</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="summary-card"><span class="emoji">🛠</span>TS (Solution Explanation and Knowledge): {TS}%</div>', unsafe_allow_html=True)

# ------------------------------
# Generador de Feedback General
# ------------------------------
st.markdown("---")
st.subheader("📝 Generador de Feedback General")

if st.button("Generar Feedback General"):
    feedback_general = ""
    for attr, subattrs in atributos_data.items():
        seleccionados = []
        no_seleccionados = []
        for sub in subattrs:
            key = f"{attr}_{sub}"
            try:
                if st.session_state[key]:
                    seleccionados.append(sub)
                else:
                    no_seleccionados.append(sub)
            except KeyError:
                no_seleccionados.append(sub)

        nota = notas_atributos.get(attr, 0)
        feedback_general += f"""
Atributo: {attr}
Calificación: {nota}%
Sub-atributos cumplidos ✅: {', '.join(seleccionados) if seleccionados else 'Ninguno'}
Sub-atributos no cumplidos ❌: {', '.join(no_seleccionados) if no_seleccionados else 'Ninguno'}
"""

    prompt_general = f"""
Se ha realizado la evaluación de la llamada considerando todos los atributos y sub-atributos:

{feedback_general}

Por favor genera un feedback profesional completo que:
1. Resuma lo que se hizo correctamente ✅
2. Señale lo que faltó ❌
3. Explique la importancia de lo que no se dijo
4. Sugiera cómo mejorar la próxima vez con ejemplos prácticos
"""
    st.text_area("Prompt General Generado", value=prompt_general, height=400)

