# Datei: test_openai.py
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="OpenAI-Test", page_icon="🔑")

st.title("🔑 OpenAI-Integrationstest")

try:
    api_key = st.secrets["OPENAI_API_KEY"]
    model = st.secrets.get("OPENAI_MODEL", "gpt-4o-mini")
    st.success("✅ Secrets wurden gefunden!")
    st.write(f"Verwendetes Modell: **{model}**")
except Exception as e:
    st.error("❌ OPENAI_API_KEY nicht gefunden. Prüfe deine secrets.toml oder Streamlit-Secrets.")
    st.stop()

# Testaufruf
client = OpenAI(api_key=api_key)

st.info("Ich teste nun eine einfache ChatGPT-Abfrage ...")

try:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Sag kurz Hallo, ich bin ein Test!"}],
        max_tokens=20
    )
    msg = response.choices[0].message.content
    st.success("✅ Anfrage erfolgreich!")
    st.write("Antwort vom Modell:")
    st.code(msg)
except Exception as e:
    st.error(f"❌ Anfrage fehlgeschlagen: {e}")
