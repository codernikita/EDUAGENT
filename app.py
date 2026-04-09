import streamlit as st
import tempfile, os
from dotenv import load_dotenv
from agents.reader   import extract_text
from agents.planner  import plan_slides
from agents.designer import build_pptx
from agents.narrator import narrate_all
from agents.speaker  import generate_all_audio

load_dotenv()
os.makedirs("outputs", exist_ok=True)

st.set_page_config(page_title="EduAgent AI", page_icon="🎓", layout="wide")
st.title("🎓 EduAgent AI — Learn anything from a document")
st.caption("Upload your notes or a PDF chapter. AI agents will turn it into a narrated presentation.")

uploaded = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded and st.button("Generate Presentation"):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(uploaded.read())
        pdf_path = f.name

    with st.status("Agents at work...", expanded=True) as status:

        st.write("📄 Agent 1: Reading your PDF...")
        chunks = extract_text(pdf_path)

        st.write("🧠 Agent 2: Planning the slides...")
        slides = plan_slides(chunks)

        st.write("🎨 Agent 3: Designing the presentation...")
        pptx_path = build_pptx(slides)

        st.write("🗣️ Agent 4: Writing narration scripts...")
        narrations = narrate_all(slides)

        st.write("🔊 Agent 5: Generating audio...")
        audio_paths = generate_all_audio(narrations)

        status.update(label="Done! Your presentation is ready.", state="complete")

    # --- Display slides + audio ---
    st.divider()
    st.subheader("Your AI-generated lecture")

    for i, (slide, narration, audio) in enumerate(zip(slides, narrations, audio_paths)):
        with st.expander(f"Slide {i+1}: {slide['title']}", expanded=(i==0)):
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"### {slide['title']}")
                for b in slide["bullets"]:
                    st.markdown(f"- {b}")
                st.caption(f"🗣 *{narration}*")
            with col2:
                st.audio(audio)

    with open(pptx_path, "rb") as f:
        st.download_button("⬇️ Download PPTX", f, "presentation.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation")