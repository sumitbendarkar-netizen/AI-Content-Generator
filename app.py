"""Streamlit interface for AI Content Generator."""
import streamlit as st
import streamlit.components.v1 as components
import json
from config import APP_TITLE, CONTENT_TYPES, TONES, OPENAI_API_KEY
from content_generator import ContentGenerator, ContentGenerationError, count_words, count_characters

st.set_page_config(page_title=APP_TITLE, page_icon="✍️", layout="wide")
st.markdown("""
<style>
.main {background: #f7f8fc;}
.block-container {max-width: 1100px; padding-top: 2rem;}
.hero {padding: 1.7rem 2rem; border-radius: 18px; background: linear-gradient(120deg,#14213d,#304b80); color: white; margin-bottom: 1.3rem;}
.hero h1 {color:white; margin:0; font-size:2.1rem;}
.hero p {color:#e2e8f0; margin:.45rem 0 0;}
div.stButton > button {border-radius:10px; font-weight:600; min-height:2.7rem;}
.output-card {background:white; border:1px solid #e4e7ef; padding:1.2rem; border-radius:14px;}
.metric-note {color:#64748b; font-size:.85rem;}
</style>
<div class="hero"><h1>✍️ AI Content Generator</h1><p>Create engaging, high-quality content with AI.</p></div>
""", unsafe_allow_html=True)

if "generated_content" not in st.session_state:
    st.session_state.generated_content = ""
if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.subheader("About")
    st.write("Create blog posts and social captions with a selected writing tone.")
    st.caption("Powered by the OpenAI API. Your API key stays in your local environment.")
    if not OPENAI_API_KEY:
        st.warning("API key not configured. Add it to `.env` to enable live generation.")

st.subheader("Create your content")
col1, col2 = st.columns([1.5, 1])
with col1:
    topic = st.text_input("Topic", placeholder="e.g. Artificial Intelligence in Education", max_chars=500)
    content_type = st.selectbox("Content type", CONTENT_TYPES)
with col2:
    tone = st.selectbox("Writing tone", TONES)
    extra = st.text_area("Additional instructions (optional)", placeholder="Audience, length, keywords...", height=100, max_chars=1000)

generator = ContentGenerator()
a, b = st.columns(2)
with a:
    generate_clicked = st.button("✨ Generate Content", type="primary", use_container_width=True)
with b:
    regenerate_clicked = st.button("🔄 Regenerate Content", use_container_width=True)

if generate_clicked or regenerate_clicked:
    if not topic.strip():
        st.error("Please enter a topic before generating content.")
    else:
        try:
            with st.spinner("Creating your content..."):
                st.session_state.generated_content = generator.generate(topic, content_type, tone, extra)
                st.session_state.history.append(st.session_state.generated_content)
            st.success("Content generated successfully.")
        except (ValueError, ContentGenerationError) as exc:
            st.error(str(exc))
        except Exception:
            st.error("An unexpected error occurred. Please try again.")

st.divider()
st.subheader("Your generated content")
if st.session_state.generated_content:
    st.markdown(st.session_state.generated_content)
    words = count_words(st.session_state.generated_content)
    chars = count_characters(st.session_state.generated_content)
    m1, m2 = st.columns(2)
    m1.metric("Word count", words)
    m2.metric("Character count", chars)
    with st.expander("Refine this content"):
        refine_instructions = st.text_input("How should it be improved?", placeholder="Make it shorter and more conversational")
        if st.button("Apply refinement"):
            try:
                with st.spinner("Refining your content..."):
                    st.session_state.generated_content = generator.refine(st.session_state.generated_content, refine_instructions)
                    st.session_state.history.append(st.session_state.generated_content)
                st.success("Content refined.")
                st.rerun()
            except (ValueError, ContentGenerationError) as exc:
                st.error(str(exc))
    st.download_button("⬇️ Download content (.txt)", st.session_state.generated_content, "generated_content.txt", "text/plain")
    clipboard_text = json.dumps(st.session_state.generated_content)
    components.html(f'''
    <button id="copy-content" style="background:#304b80;color:white;border:0;border-radius:9px;padding:10px 16px;font-weight:600;cursor:pointer;">Copy content</button>
    <span id="copy-status" style="margin-left:10px;font:13px sans-serif;color:#334155;"></span>
    <script>
      const text = {clipboard_text};
      document.getElementById("copy-content").addEventListener("click", async () => {{
        const status = document.getElementById("copy-status");
        try {{ await navigator.clipboard.writeText(text); status.textContent = "Copied!"; }}
        catch (e) {{ status.textContent = "Clipboard permission unavailable; select content and press Ctrl+C."; }}
      }});
    </script>
    ''', height=48)
else:
    st.info("Your generated content will appear here. Enter a topic and select Generate Content to begin.")

if st.session_state.history:
    with st.expander(f"Session history ({len(st.session_state.history)} versions)"):
        for index, item in enumerate(reversed(st.session_state.history), start=1):
            st.markdown(f"**Version {len(st.session_state.history) - index + 1}**")
            st.code(item[:1200])
