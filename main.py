import streamlit as st
import json
from src.converse import messages, functions, system_prompt, deployment, client
from src.model import load_preprocesser, load_lr_model, predict

st.set_page_config(page_title="Soil Data Conversational App", layout="wide")
st.title("🌾 Soil & Crop Conversational Collector")

# cachce preprocessesr and model
if 'preprocesser' not in st.session_state:
    st.session_state['preprocesser'] = load_preprocesser()

if 'lr_model' not in st.session_state:
    st.session_state['lr_model'] = load_lr_model()

if "model_messages" not in st.session_state:
    st.session_state.model_messages = messages

if "prompt" not in st.session_state:
    st.session_state.prompt = None

if "messages" not in st.session_state:
    # st.session_state.messages = messages
    st.session_state.messages = []
    # st.session_state.messages.append(('assistant', messages[0]["content"]))
    st.session_state.messages.append(('user', messages[1]["content"]))

if "record_crop_pred" not in st.session_state:
    st.session_state.record_crop_pred = []

# ---------- Conversation loop ----------
def run_collection():
    if st.session_state.prompt:
        print("Session Prompt")
        print(st.session_state.prompt)
        print()

        prompt = st.session_state.prompt
        st.session_state.messages.append(('user', prompt))
        st.session_state.model_messages.append({"role": "user", "content": prompt})
    
    # while True:
    resp = client.chat.completions.create(
        model=deployment,
        messages=st.session_state.model_messages,
        functions=functions,
        function_call="auto",   # auto lets the model call when it has all required fields
        max_tokens=500
    )

    choice = resp.choices[0]
    message = choice.message  # dict-like
    # print(f"Message\n {message}")
    

    # If the model produced assistant text prompting for more info:
    if dict(message).get("content"):
        # print("Assistant:", message["content"])
        st.session_state.messages.append(('assistant', dict(message).get("content")))
        st.session_state.model_messages.append({"role": "system", "content": dict(message).get("content")})        
        return

    # If model decided to call a function (i.e., it has collected everything)
    if dict(message).get("function_call"):
        func = dict(message).get("function_call")
        # func_name = func.get("name")
        print("Function call")
        print(func)
        func_args_raw = dict(func).get("arguments", "{}")

        # Parse JSON arguments produced by the model
        try:
            collected = json.loads(func_args_raw)
        except json.JSONDecodeError:
            # sometimes models produce single-quoted JSON or small formatting issues
            collected = json.loads(func_args_raw.replace("'", '"'))

        # print(f"\nModel called function `{func_name}` with:\n{json.dumps(collected, indent=2)}\n")

        # Convert types / do any validation you need here
        # Example: ensure booleans are real bools, numeric types are numbers
        # (model JSON should already have correct types thanks to the schema)
        result = predict(collected, st.session_state['preprocesser'], st.session_state['lr_model'])
        print("Prediction result:", result)
        string = f"Your predicted crop yield based on all the information provided is: {round(result, 2)} tons per hectare."
        st.session_state.messages.append(('assistant', string))
        st.session_state.model_messages.append({"role": "system", "content": string})
        return # collected, result

    # Fallback safety
    # print("Assistant produced an unexpected response. Showing raw message:")
    # print(message)
    # Append a user clarification automatically (keeps flow moving)
    st.session_state.model_messages.append({"role": "user", "content": "Please continue. Ask any missing information."})

# Input area for user queries
if len(st.session_state.messages) < 2:
    run_collection()

st.chat_input("Enter your query", key='prompt', on_submit=run_collection)

# Display chat messages

# with message:
for role, text in st.session_state.messages:
    st.chat_message(role).write(text)