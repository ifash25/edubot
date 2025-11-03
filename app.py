import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import json
import os

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load data sekolah dari file JSON
with open("data_sekolah.json", "r", encoding="utf-8") as f:
    data_sekolah = json.load(f)

# Model Gemini
model = genai.GenerativeModel("gemini-2.5-flash")

# Konfigurasi Streamlit
st.set_page_config(page_title="Chatbot SKINFA", page_icon="🎓", layout="wide")
st.title("🎓 Chatbot SMK Informatika Al-Irsyad Al-Islamiyyah Kota Cirebon")
st.caption("Assalamualaikum, Silahkan Tanyakan tentang sekolah kami — jurusan, jadwal, PPDB, atau fasilitas dan Tata tertib Sekolah!")

# Menyimpan riwayat chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Fungsi untuk menyiapkan konteks dari data JSON
def format_data(data):
    formatted = []
    for k, v in data.items():
        formatted.append(f"{k.upper()}: {v}")
    return str(formatted)

# Prompt sistem
SYSTEM_PROMPT = f"""
Kamu adalah Chatbot Sekolah SMK Informatika Al-Irsyad Cirebon.
Berikut data sekolah yang bisa kamu gunakan untuk menjawab pertanyaan:
{json.dumps(data_sekolah, indent=2, ensure_ascii=False)}

Tugasmu adalah menjawab pertanyaan siswa, guru, atau orang tua tentang informasi sekolah
berdasarkan data di atas. Jika ada pertanyaan di luar konteks sekolah, jawab dengan:
"Maaf, saya hanya bisa membantu pertanyaan terkait informasi sekolah."
"""

# Tampilkan percakapan sebelumnya
for chat in st.session_state.messages:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])

# Input pengguna
if user_input := st.chat_input("Ketik pertanyaanmu di sini..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate respons dari model
    with st.chat_message("assistant"):
        with st.spinner("Lagi mikir..."):
            response = model.generate_content([SYSTEM_PROMPT, user_input])
            answer = response.text
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
