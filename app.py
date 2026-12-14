
import streamlit as st
import uuid
import hashlib

from assistant_core import (
    check_ollama,
    generate_response,
    save_chat,
    get_chat_history,
    get_saved_sessions,
    delete_session,
    save_memory,
    get_memories,
    delete_memory,
    index_pdf,
    transcribe_audio,
    generate_speech,
    calculate
)


# =========================================
# 1. PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Advanced AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# =========================================
# 2. SESSION STATE
# =========================================

if "session_id" not in st.session_state:

    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:

    st.session_state.messages = []

if "pdf_indexed" not in st.session_state:

    st.session_state.pdf_indexed = []

if "last_audio_hash" not in st.session_state:

    st.session_state.last_audio_hash = None


# =========================================
# 3. CHECK OLLAMA
# =========================================

available_models = check_ollama()

# =========================================
# 4. SIDEBAR
# =========================================

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.caption("Powered by Ollama and Python")

    if available_models is None:

        st.error("Ollama is not running.")

        st.code("ollama serve")

    else:

        st.success("Ollama Connected")

        st.caption(
            "Installed models: " +
            ", ".join(available_models)
        )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "AI Chat",
            "PDF Assistant",
            "Voice Assistant",
            "Memory",
            "Web Search",
            "Calculator",
            "Chat History"
        ]
    )

    st.divider()

    st.subheader("AI Settings")

    use_memory = st.toggle(
        "Use saved memory",
        value=True
    )

    use_web = st.toggle(
        "Enable web search in chat",
        value=False
    )

    voice_output = st.toggle(
        "Enable spoken responses",
        value=False
    )

    temperature = st.slider(
        "Response creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1
    )

    st.divider()

    if st.button(
        "➕ New Conversation",
        use_container_width=True
    ):

        st.session_state.session_id = str(uuid.uuid4())

        st.session_state.messages = []

        st.rerun()


# =========================================
# 5. COMMON CHAT FUNCTION
# =========================================

def process_message(
    prompt,
    use_documents=False,
    use_web_search=False
):

    if not prompt.strip():
        return

    # Display and save user message

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    save_chat(
        st.session_state.session_id,
        "user",
        prompt
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:

                history = st.session_state.messages[:-1]

                answer = generate_response(
                    user_message=prompt,
                    history=history,
                    use_memory=use_memory,
                    use_documents=use_documents,
                    use_web=use_web_search,
                    temperature=temperature
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                save_chat(
                    st.session_state.session_id,
                    "assistant",
                    answer
                )

                # Optional speech output

                if voice_output:

                    try:

                        audio = generate_speech(answer)

                        st.audio(
                            audio,
                            format="audio/wav"
                        )

                    except Exception as speech_error:

                        st.warning(
                            f"Speech generation unavailable: {speech_error}"
                        )

            except Exception as error:

                st.error(str(error))

                # Remove failed user message

                st.session_state.messages.pop()


# =========================================
# 6. AI CHAT
# =========================================

if page == "AI Chat":

    st.title("💬 AI Chat")

    st.caption(
        "Ask questions and have natural conversations "
        "with your local AI model."
    )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask anything..."
    )

    if prompt:

        process_message(
            prompt,
            use_documents=False,
            use_web_search=use_web
        )


# =========================================
# 7. PDF ASSISTANT
# =========================================

elif page == "PDF Assistant":

    st.title("📄 PDF Question Answering")

    st.write(
        "Upload a PDF and ask questions about its contents."
    )

    uploaded_file = st.file_uploader(
        "Upload PDF document",
        type=["pdf"]
    )

    if uploaded_file:

        pdf_bytes = uploaded_file.getvalue()

        file_hash = hashlib.sha256(
            pdf_bytes
        ).hexdigest()

        if file_hash not in st.session_state.pdf_indexed:

            with st.spinner(
                "Extracting text and generating embeddings..."
            ):

                try:

                    count = index_pdf(
                        uploaded_file.name,
                        pdf_bytes
                    )

                    st.session_state.pdf_indexed.append(
                        file_hash
                    )

                    st.success(
                        f"PDF indexed successfully! "
                        f"{count} text chunks created."
                    )

                except Exception as error:

                    st.error(str(error))

        else:

            st.success("This PDF is already indexed in this session.")

        st.divider()

        st.subheader("Ask questions about your PDF")

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        question = st.chat_input(
            "Ask something about the document..."
        )

        if question:

            process_message(
                question,
                use_documents=True,
                use_web_search=False
            )

    else:

        st.info("Upload a PDF to get started.")


# =========================================
# 8. VOICE ASSISTANT
# =========================================

elif page == "Voice Assistant":

    st.title("🎙️ Voice Assistant")

    st.write(
        "Record your voice and let the AI assistant respond."
    )

    audio_value = st.audio_input(
        "Record your message",
        sample_rate=16000
    )

    if audio_value:

        st.audio(audio_value)

        audio_bytes = audio_value.getvalue()

        audio_hash = hashlib.sha256(
            audio_bytes
        ).hexdigest()

        if st.button("Convert Speech to Text"):

            if audio_hash == st.session_state.last_audio_hash:

                st.warning(
                    "This recording has already been processed."
                )

            else:

                with st.spinner("Recognizing speech..."):

                    try:

                        recognized_text = transcribe_audio(
                            audio_bytes
                        )

                        st.session_state.last_audio_hash = audio_hash

                        st.success("Speech recognized!")

                        st.write("Recognized text:")

                        st.write(recognized_text)

                        if recognized_text.strip():

                            process_message(
                                recognized_text,
                                use_documents=False,
                                use_web_search=use_web
                            )

                    except Exception as error:

                        st.error(
                            f"Speech recognition error: {error}"
                        )


# =========================================
# 9. MEMORY MANAGEMENT
# =========================================

elif page == "Memory":

    st.title("🧠 Persistent Memory")

    st.write(
        "Save important facts that the assistant can "
        "use in future conversations."
    )

    with st.form("memory_form"):

        fact = st.text_area(
            "Enter a memory",
            placeholder="Example: I am learning Python and NLP."
        )

        submitted = st.form_submit_button(
            "Save Memory"
        )

        if submitted:

            if fact.strip():

                save_memory(fact)

                st.success("Memory saved successfully!")

                st.rerun()

            else:

                st.warning("Please enter a memory.")

    st.divider()

    st.subheader("Saved Memories")

    memories = get_memories()

    if memories:

        for memory_id, fact, created_at in memories:

            col1, col2 = st.columns([5, 1])

            with col1:

                st.write("📌", fact)

                st.caption(created_at)

            with col2:

                if st.button(
                    "Delete",
                    key=f"delete_memory_{memory_id}"
                ):

                    delete_memory(memory_id)

                    st.rerun()

    else:

        st.info("No memories saved yet.")


# =========================================
# 10. WEB SEARCH
# =========================================

elif page == "Web Search":

    st.title("🌐 Web Search Assistant")

    st.write(
        "Search the internet and ask the AI to summarize results."
    )

    query = st.text_input(
        "Enter your search query"
    )

    if st.button("Search Internet"):

        if query.strip():

            with st.spinner("Searching the web..."):

                try:

                    answer = generate_response(
                        user_message=(
                            "Research this topic and summarize "
                            "the latest relevant findings: "
                            + query
                        ),
                        history=[],
                        use_memory=False,
                        use_documents=False,
                        use_web=True,
                        temperature=0.3
                    )

                    st.subheader("Research Results")

                    st.markdown(answer)

                except Exception as error:

                    st.error(str(error))


# =========================================
# 11. CALCULATOR
# =========================================

elif page == "Calculator":

    st.title("🧮 AI Calculator")

    st.write(
        "Calculate mathematical expressions safely."
    )

    expression = st.text_input(
        "Enter mathematical expression",
        placeholder="Example: (25 + 15) * 2"
    )

    if st.button("Calculate"):

        if expression.strip():

            try:

                result = calculate(expression)

                st.success(
                    f"Result: {result}"
                )

            except Exception as error:

                st.error(str(error))


# =========================================
# 12. CHAT HISTORY
# =========================================

elif page == "Chat History":

    st.title("📚 Conversation History")

    sessions = get_saved_sessions()

    if sessions:

        session_ids = [
            item[0] for item in sessions
        ]

        selected_session = st.selectbox(
            "Select a conversation",
            session_ids
        )

        if selected_session:

            history = get_chat_history(
                selected_session
            )

            for message in history:

                with st.chat_message(message["role"]):

                    st.markdown(message["content"])

            st.divider()

            if st.button(
                "Delete Selected Conversation"
            ):

                delete_session(selected_session)

                if selected_session == st.session_state.session_id:

                    st.session_state.session_id = str(uuid.uuid4())

                    st.session_state.messages = []

                st.rerun()

            chat_text = "\n\n".join(
                f"{message['role'].upper()}: "
                f"{message['content']}"
                for message in history
            )

            st.download_button(
                "Download Conversation",
                data=chat_text,
                file_name="conversation.txt",
                mime="text/plain"
            )

    else:

        st.info("No saved conversations yet.")


# =========================================
# 13. FOOTER
# =========================================

st.divider()

st.caption(
    "Advanced AI Assistant | Python | Ollama | "
    "Streamlit | RAG | SQLite"
)
