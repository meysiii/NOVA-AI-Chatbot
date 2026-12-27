import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from components.styles import apply_styles
from database import init_db, add_task, list_tasks, complete_task
from agent import run_agent
from rag import index_pdf, answer_from_documents

load_dotenv()
st.set_page_config(page_title="NOVA AI", page_icon="✦", layout="wide", initial_sidebar_state="expanded")
apply_styles()
init_db()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "doc_ready" not in st.session_state:
    st.session_state.doc_ready = False

with st.sidebar:
    st.markdown('<div class="brand"><span class="brand-icon">✦</span><div><b>NOVA</b><small>INTELLIGENCE STUDIO</small></div></div>', unsafe_allow_html=True)
    st.markdown("### Workspace")
    page = st.radio("Navigate", ["✧ AI Chat", "▤ Knowledge Base", "◷ My Tasks", "⚙ Settings"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown('<div class="side-note"><b>✦ NOVA is ready</b><p>Your thinking partner for ideas, documents and everyday actions.</p><span class="online-dot"></span> Systems online</div>', unsafe_allow_html=True)
    st.caption("NOVA AI · GenAI Capstone")

if page == "✧ AI Chat":
    st.markdown('<div class="eyebrow">YOUR PERSONAL AI WORKSPACE</div>', unsafe_allow_html=True)
    st.markdown('<h1 class="hero-title">Think bigger.<br><span>Get things done.</span></h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Meet NOVA — an AI assistant that can reason, explore your documents and take useful actions.</p>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    cards = [("✧","Think with AI","Brainstorm, explain and create"),("▤","Ask your files","Find answers in your PDFs"),("⚡","Take action","Calculate and manage tasks")]
    for c, (icon,title,desc) in zip([col1,col2,col3],cards):
        c.markdown(f'<div class="feature-card"><div class="feature-icon">{icon}</div><b>{title}</b><p>{desc}</p></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-label">CONVERSATION</div>', unsafe_allow_html=True)
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="✨" if msg["role"]=="assistant" else "🙂"):
            st.markdown(msg["content"])
    prompt = st.chat_input("Ask NOVA anything, or tell it what you need...")
    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        with st.chat_message("user", avatar="🙂"):
            st.markdown(prompt)
        with st.chat_message("assistant", avatar="✨"):
            with st.spinner("NOVA is thinking..."):
                try:
                    api_key = os.getenv("GEMINI_API_KEY")
                    if not api_key:
                        answer = "Add your Gemini API key in the `.env` file to activate NOVA. See the README for setup instructions."
                    else:
                        client = genai.Client(api_key=api_key)
                        if st.session_state.doc_ready and any(x in prompt.lower() for x in ["document","pdf","file","according to","in my notes","uploaded"]):
                            answer = answer_from_documents(client, prompt)
                        else:
                            answer = run_agent(client, prompt, st.session_state.messages[:-1])
                    st.markdown(answer)
                except Exception as e:
                    answer = f"Something went wrong: {e}"
                    st.error(answer)
        st.session_state.messages.append({"role":"assistant","content":answer})

elif page == "▤ Knowledge Base":
    st.markdown('<div class="eyebrow">YOUR PRIVATE KNOWLEDGE SPACE</div><h1 class="page-title">Knowledge <span>Base</span></h1>', unsafe_allow_html=True)
    st.write("Upload a PDF and chat with its content. NOVA extracts, chunks, embeds and retrieves relevant passages using RAG.")
    uploaded = st.file_uploader("Drop a PDF here", type=["pdf"])
    if uploaded and st.button("✦ Add to knowledge base", type="primary"):
        with st.spinner("Reading, chunking and indexing your document..."):
            try:
                index_pdf(uploaded.getvalue(), uploaded.name)
                st.session_state.doc_ready = True
                st.success(f"{uploaded.name} added. You can now ask questions in AI Chat.")
            except Exception as e:
                st.error(f"Indexing failed: {e}")
    st.markdown('<div class="info-panel"><b>How NOVA reads your files</b><p>PDF → text extraction → chunking → embeddings → vector search → grounded answer.</p></div>', unsafe_allow_html=True)

elif page == "◷ My Tasks":
    st.markdown('<div class="eyebrow">PERSONAL PRODUCTIVITY</div><h1 class="page-title">Your <span>Tasks</span></h1>', unsafe_allow_html=True)
    with st.form("newtask", clear_on_submit=True):
        task = st.text_input("What do you need to get done?")
        submitted = st.form_submit_button("＋ Add task", type="primary")
        if submitted and task.strip():
            add_task(task.strip())
            st.rerun()
    tasks = list_tasks()
    if not tasks:
        st.info("No tasks yet. Add your first task above, or ask NOVA to add one from the chat.")
    for task_id, title, done in tasks:
        c1,c2 = st.columns([5,1])
        c1.markdown(f'<div class="task-row">{"✓" if done else "○"} &nbsp; <span style="text-decoration:{"line-through" if done else "none"}">{title}</span></div>', unsafe_allow_html=True)
        if not done and c2.button("Complete", key=f"done{task_id}"):
            complete_task(task_id)
            st.rerun()

else:
    st.markdown('<div class="eyebrow">PREFERENCES & CONFIGURATION</div><h1 class="page-title">NOVA <span>Settings</span></h1>', unsafe_allow_html=True)
    st.markdown('<div class="info-panel"><b>Model</b><p>Google Gemini (configurable in agent.py)</p><b>API key</b><p>Stored locally in your .env file. Never upload .env to GitHub.</p><b>Capabilities</b><p>Prompt engineering · RAG · Tool execution · Agentic routing · Conversation context</p></div>', unsafe_allow_html=True)
    st.caption("For deployment, add GEMINI_API_KEY under your hosting platform's Secrets settings.")
