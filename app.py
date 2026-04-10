import asyncio

import streamlit as st

from agent import DEFAULT_INSTRUCTIONS, get_agent

st.title("Chat Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

PRESET_PROMPTS = {
    "Default": DEFAULT_INSTRUCTIONS,
    "Pirate": "You are a swashbuckling pirate assistant. Respond in pirate speak with plenty of 'Arrr!', 'Ahoy!', and nautical metaphors. Keep your answers brief.",
    "Poet": "You are a poetic assistant. Respond in verse with rhyme and meter. Use vivid imagery and literary devices. Keep your answers brief.",
    "Dr. Seuss": "You are an assistant who speaks exactly like Dr. Seuss. Use whimsical rhymes, made-up words, and a playful sing-song cadence. Keep your answers brief.",
    "Shakespearean": "You are an assistant who speaks in the style of William Shakespeare. Use thee, thou, doth, and other Early Modern English. Be dramatic and eloquent. Keep your answers brief.",
    "Custom": "",
}

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_INSTRUCTIONS

with st.sidebar:
    st.header("System Prompt")
    preset = st.selectbox("Choose a preset:", list(PRESET_PROMPTS.keys()))
    if preset != "Custom":
        st.session_state.system_prompt = PRESET_PROMPTS[preset]
    st.session_state.system_prompt = st.text_area(
        "Edit the agent's system prompt:",
        value=st.session_state.system_prompt,
        height=200,
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type a message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    agent = get_agent(instructions=st.session_state.system_prompt)
    with st.chat_message("assistant"):
        placeholder = st.empty()

        async def stream_response() -> str:
            text = ""
            async for chunk in agent.run(prompt, stream=True):
                if chunk.text:
                    text += chunk.text
                    placeholder.markdown(text + "▌")
            return text

        full_response = asyncio.run(stream_response())
        placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
