# Khaya ASR → NLLB Translation Pipeline

A Python pipeline that transcribes African language audio using the Khaya API and translates it to English using Facebook's NLLB model.

## Supported Languages

- Yoruba (yo)
- Hausa (ha)
- Twi (tw)
- Ewe (ee)
- Ga (gaa)
- Dagbani (dag)
- Kikuyu (ki)

## Installation

1. Clone this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your Khaya API key:
```
GHANANLP_API_KEY=your_api_key_here
```

## Usage

1. Place your audio file in the `audio/` directory
2. Update the configuration in `asr_translator.py`:
```python
USER_SELECTED_LANGUAGE = "hausa"  # Change to your language
AUDIO_FILE = "audio/hausa.mp3"    # Path to your audio file
```

3. Run the script:
```bash
python asr_translator.py
```

## Output Example
```
Language: hausa
Original: barka dai sunana devid ne ina fata kana lafiya
English: hello my name is david i hope you're okay
Time: ASR=3.27s, Translation=4.95s, Total=8.22s
```

## APIs Used

- **Khaya ASR API**: Speech-to-text for African languages
  - Documentation: https://translation-api.ghananlp.org
  - Get API key: https://translation.ghananlp.org

- **NLLB (No Language Left Behind)**: Multilingual translation model by Meta
  - Model: `facebook/nllb-200-distilled-600M`
  - Paper: https://arxiv.org/abs/2207.04975
  - Hugging Face: https://huggingface.co/facebook/nllb-200-distilled-600M

## Pipeline Flow
```
Audio File (MP3)
    ↓
Khaya API (ASR) → Transcription in African language
    ↓
NLLB Model → English Translation
    ↓
Final Output
```

