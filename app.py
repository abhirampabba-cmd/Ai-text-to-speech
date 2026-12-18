
import streamlit as st
from gtts import gTTS
import io

st.set_page_config(
    page_title="Text to Voice AI",
    page_icon="🔊",
    layout="centered"
)

st.title("Text to Voice AI")
st.write("Convert your text into natural speech.")

text = st.text_area(
    "Enter your text",
    placeholder="Type something here...",
    height=180
)

language = st.selectbox(
    "Select language",
    ["English", "Hindi", "Telugu"]
)

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te"
}

if st.button("Generate Voice"):
    if text.strip():
        with st.spinner("Generating audio..."):
            audio = gTTS(
                text=text,
                lang=languages[language]
            )

            audio_buffer = io.BytesIO()
            audio.write_to_fp(audio_buffer)
            audio_buffer.seek(0)

        st.success("Audio generated successfully!")
        st.audio(audio_buffer, format="audio/mp3")

        st.download_button(
            "Download Audio",
            data=audio_buffer.getvalue(),
            file_name="generated_voice.mp3",
            mime="audio/mp3"
        )
    else:
        st.warning("Please enter some text.")
