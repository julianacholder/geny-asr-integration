import requests
import time
import os
from dotenv import load_dotenv
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

load_dotenv()
API_KEY = os.getenv("GHANANLP_API_KEY")

LANGUAGE_MAP = {
    "yoruba": "yo",
    "twi": "tw",
    "ga": "gaa",
    "dagbani": "dag",
    "hausa": "ha",
    "ewe": "ee",
    "kikuyu": "ki"
}

KHAYA_TO_NLLB = {
    "yo": "yor_Latn",
    "tw": "twi_Latn",
    "gaa": "gaa_Latn",
    "dag": "dag_Latn",
    "ha": "hau_Latn",
    "ee": "ewe_Latn",
    "ki": "kik_Latn"
}

USER_SELECTED_LANGUAGE = "hausa"
AUDIO_FILE = "audio/hausa.mp3"

print("Loading NLLB model...")
tokenizer = AutoTokenizer.from_pretrained("facebook/nllb-200-distilled-600M")
model = AutoModelForSeq2SeqLM.from_pretrained("facebook/nllb-200-distilled-600M")

def transcribe_with_khaya(audio_file, lang_code):
    url = f"https://translation-api.ghananlp.org/asr/v1/transcribe?language={lang_code}"
    headers = {
        "Content-Type": "audio/mpeg",
        "Ocp-Apim-Subscription-Key": API_KEY
    }
    with open(audio_file, "rb") as f:
        response = requests.post(url, headers=headers, data=f.read())
    return response.json() if response.status_code == 200 else None

def translate_to_english(text, src_lang):
    translator = pipeline('translation', model=model, tokenizer=tokenizer, src_lang=src_lang, tgt_lang="eng_Latn")
    return translator(text, max_length=512)[0]['translation_text']

LANG_CODE = LANGUAGE_MAP.get(USER_SELECTED_LANGUAGE.lower())

start = time.time()
transcription = transcribe_with_khaya(AUDIO_FILE, LANG_CODE)
asr_time = time.time() - start

translate_start = time.time()
translation = translate_to_english(transcription, KHAYA_TO_NLLB[LANG_CODE])
translate_time = time.time() - translate_start

print(f"\nLanguage: {USER_SELECTED_LANGUAGE}")
print(f"Original: {transcription}")
print(f"English: {translation}")
print(f"Time: ASR={asr_time:.2f}s, Translation={translate_time:.2f}s, Total={asr_time+translate_time:.2f}s")