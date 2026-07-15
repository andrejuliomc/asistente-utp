# Asistente UTP (prototipo académico)

Chatbot de asistencia universitaria para UTP: guía institucional, recomendador de talleres
y asistente de esquemas/mapas conceptuales. Usa Groq (modelo Llama 3.3 70B), con capa
gratuita real y sin tarjeta.

## 1. Consigue tu API key de Groq (gratis, sin tarjeta)

1. Entra a https://console.groq.com/keys
2. Inicia sesión con tu correo, Google o GitHub.
3. Haz clic en "Create API Key", ponle un nombre (ej. "asistente-utp") y cópiala.

## 2. Configura el proyecto localmente (opcional, para probarlo en tu PC)

```bash
cd asistente-utp-streamlit
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Copia el archivo de ejemplo y pega tu key real:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edita `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "gsk_...tu_key_real"
```

Corre la app:

```bash
streamlit run app.py
```

## 3. Desplegar gratis para tener un link público (recomendado para tu entrega)

Así tu profesor solo abre un link en Chrome, sin instalar nada.

1. Sube este proyecto a un repositorio de GitHub (crea uno nuevo, sube todos los
   archivos EXCEPTO `.streamlit/secrets.toml` — ese nunca se sube, ya está en `.gitignore`).
2. Entra a https://share.streamlit.io con tu cuenta de GitHub.
3. Haz clic en "New app", selecciona tu repositorio y el archivo `app.py`.
4. Antes de desplegar, ve a "Advanced settings" → "Secrets" y pega:
   ```toml
   GROQ_API_KEY = "gsk_...tu_key_real"
   ```
5. Dale a "Deploy". En un par de minutos te da una URL pública tipo
   `https://tu-app.streamlit.app` — esa es la que le compartes a tu profesor.

## Cómo está organizado

- `app.py`: toda la lógica (perfil del estudiante, modos, base de conocimiento
  curada de UTP, llamada a Groq/Llama 3.3).
- La base de conocimiento (reglamentos resumidos, talleres, vida universitaria,
  contactos) vive directamente en `app.py` como constantes de texto — actualízala
  cada ciclo académico editando esas variables.
- Los 3 modos (`institucional`, `talleres`, `esquemas`) cambian el system prompt
  que se le manda a Groq, y usan el perfil del estudiante (carrera, ciclo,
  cursos) para personalizar la respuesta.
- Esta versión no tiene búsqueda web en vivo (Groq no la ofrece de forma nativa
  como Gemini); responde solo con la base curada. Si algo no está ahí, el
  asistente lo dice y sugiere dónde confirmarlo.

## Cuota gratuita de Groq

30 solicitudes por minuto, 14,400 por día — de sobra para desarrollo, pruebas
y una demo en clase. No requiere tarjeta.

## Actualizar la base de conocimiento

Edita directamente en `app.py`:
- `REGLAMENTO_RESUMEN`: resumen de reglas institucionales.
- `CURSOS_CON_TALLERES`: lista de cursos con talleres/tutorías disponibles.
- `VIDA_UNIVERSITARIA`: talleres extracurriculares.
- `CONTACTOS`: teléfonos y canales de atención.

## Nota

Este es un proyecto académico y no un canal oficial de la Universidad Tecnológica
del Perú. Toda la información institucional citada es pública (Portal de
Transparencia y páginas públicas de utp.edu.pe) y debe verificarse con las
fuentes oficiales para trámites reales.
