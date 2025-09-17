from transformers import MBartForConditionalGeneration, MBart50TokenizerFast
import torch
import streamlit as st
from googletrans import Translator
import asyncio
from languages import *

from textblob import TextBlob


async def async_translate(text, dest_lang):
    translator = Translator()
    result = await translator.translate(text, dest=dest_lang)
    return result.text

def run_async_in_streamlit(coro):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    result = loop.run_until_complete(coro)
    loop.close()
    return result

st.title("Translator and Sentiment Analysis")
st.write("Built with python and streamlit")
activities = ["Translator", "Sentiment"]
choice = st.sidebar.selectbox("Select activities", activities)

if choice == "Translator":
    textin = st.text_input("Enter a phrase to translate")
    target_lang = st.selectbox('Select your target language', options=languages)
    translate = st.button('Translate')
    
    if translate:
        if textin:
            # Run the async translation
            translated_text = run_async_in_streamlit(async_translate(textin, target_lang))
            st.write(translated_text)
        else:
            st.write("Please enter a phrase to translate")
elif choice == "Sentiment":
    st.write("Sentiment Analysis")



st.markdown(
    """
    <style>
    .stApp {
        background-color: #ADD8E6; /* Example: Light Blue for the main app background */
    }
    .stSidebar {
        background-color: #90EE90; /* Example: Light Green for the sidebar */
    }
    </style>
    """,
    unsafe_allow_html=True
)






















