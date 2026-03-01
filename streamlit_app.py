import streamlit as st
import google.generativeai as genai

# 1. Page Setup for your phone
st.set_page_config(page_title="Garde Manger AI", page_icon="🥗")
st.title("🥗 Garde Manger Assistant")
st.caption("Nut-Free | Science-Based | Cold Kitchen Specialist")

# 2. Connecting the Brain (using the secret key you saved)
# If this part fails, check your 'Advanced Settings' in Streamlit!
if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
        model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            st.error("Missing API Key! Please add it to Streamlit Secrets.")

            # 3. Setting the Chef's Guidelines
            SYSTEM_PROMPT = (
                "You are an expert Garde Manger Chef. "
                    "STRICT RULE: Never suggest recipes with nuts (peanuts or tree nuts). "
                        "Always include a 'Science Corner' explaining things like oxidation, "
                            "emulsification, or starch retrogradation. "
                                "Focus on high-end salad bar components and cold prep."
                                )

                                # 4. The Chat Logic
                                if "messages" not in st.session_state:
                                    st.session_state.messages = []

                                    for message in st.session_state.messages:
                                        with st.chat_message(message["role"]):
                                                st.markdown(message["content"])

                                                if prompt := st.chat_input("What are we prepping today?"):
                                                    st.session_state.messages.append({"role": "user", "content": prompt})
                                                        with st.chat_message("user"):
                                                                st.markdown(prompt)

                                                                    # Generate response from AI
                                                                        full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {prompt}"
                                                                            response = model.generate_content(full_prompt)
                                                                                
                                                                                    with st.chat_message("assistant"):
                                                                                            st.markdown(response.text)
                                                                                                st.session_state.messages.append({"role": "assistant", "content": response.text})
                                                                                            