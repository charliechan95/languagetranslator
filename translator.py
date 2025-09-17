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

st.title("My Translator App")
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




















