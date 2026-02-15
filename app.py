import streamlit as st
import json
import os
from datetime import datetime, timedelta
from PIL import Image
import io
import base64
from pathlib import Path

# Konfigurasi halaman
st.set_page_config(
    page_title="Sayang - 2nd Anniversary",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inisialisasi folder uploads
UPLOAD_FOLDER = "uploads"
MESSAGES_FILE = "messages.json"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Inisialisasi file messages jika belum ada
if not os.path.exists(MESSAGES_FILE):
    with open(MESSAGES_FILE, 'w') as f:
        json.dump([], f)

# Custom CSS untuk tema elegan
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=Cormorant+Garamond:wght@300;400;500;600&family=Lato:wght@300;400;700&display=swap');
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #2C3E50 0%, #34495E 50%, #1A252F 100%);
        min-height: 100vh;
    }
    
    /* Hero Section */
    .hero-section {
        text-align: center;
        padding: 60px 20px;
        background: linear-gradient(135deg, rgba(44, 62, 80, 0.95) 0%, rgba(52, 73, 94, 0.95) 100%);
        border-radius: 30px;
        margin-bottom: 40px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.4);
        animation: fadeIn 1.5s ease-in-out;
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 3.5rem;
        color: #ECF0F1;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin-bottom: 15px;
        letter-spacing: 3px;
        font-weight: 600;
    }
    
    .hero-names {
        font-family: 'Playfair Display', serif;
        font-size: 3rem;
        color: #ECF0F1;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin-bottom: 20px;
        letter-spacing: 5px;
    }
    
    .hero-tagline {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.4rem;
        color: #BDC3C7;
        font-style: italic;
        letter-spacing: 2px;
    }
    
    /* Cards */
    .romantic-card {
        background: rgba(255,255,255,0.97);
        border-radius: 15px;
        padding: 30px;
        margin: 20px 0;
        box-shadow: 0 15px 40px rgba(0,0,0,0.15);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .romantic-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 50px rgba(0,0,0,0.2);
    }
    
    /* Countdown */
    .countdown-container {
        display: flex;
        justify-content: center;
        gap: 20px;
        margin: 40px 0;
        flex-wrap: wrap;
    }
    
    .countdown-item {
        background: linear-gradient(135deg, #2C3E50, #34495E);
        border-radius: 15px;
        padding: 25px 35px;
        text-align: center;
        min-width: 120px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .countdown-number {
        font-size: 3rem;
        font-weight: bold;
        color: #ECF0F1;
        font-family: 'Playfair Display', serif;
    }
    
    .countdown-label {
        font-size: 0.9rem;
        color: #BDC3C7;
        font-family: 'Lato', sans-serif;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    /* Gallery */
    .gallery-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
        gap: 15px;
        padding: 20px;
    }
    
    .gallery-item {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    
    .gallery-item:hover {
        transform: scale(1.05);
    }
    
    /* Messages */
    .message-card {
        background: linear-gradient(135deg, #ECF0F1, #D5DBDB);
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        border-left: 4px solid #2C3E50;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    .message-name {
        font-weight: bold;
        color: #2C3E50;
        font-size: 1.1rem;
    }
    
    .message-text {
        color: #34495E;
        margin-top: 10px;
        font-style: italic;
    }
    
    /* Timeline */
    .timeline-item {
        background: rgba(255,255,255,0.97);
        border-radius: 12px;
        padding: 25px;
        margin: 15px 0;
        border-left: 4px solid #2C3E50;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    
    .timeline-date {
        color: #7F8C8D;
        font-weight: bold;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .timeline-title {
        color: #2C3E50;
        font-size: 1.3rem;
        font-weight: 600;
        margin: 10px 0;
        font-family: 'Playfair Display', serif;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #2C3E50, #34495E);
        color: #ECF0F1;
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 25px;
        padding: 12px 30px;
        font-size: 1rem;
        font-weight: 500;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        letter-spacing: 1px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
        background: linear-gradient(135deg, #34495E, #2C3E50);
    }
    
    /* Hearts Animation */
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    
    /* Section headers */
    .section-header {
        font-family: 'Playfair Display', serif;
        font-size: 2.2rem;
        color: #ECF0F1;
        text-align: center;
        margin-bottom: 30px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        letter-spacing: 3px;
        font-weight: 600;
    }
    
    /* Input fields */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 10px;
        border: 2px solid #2C3E50;
        padding: 12px;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: rgba(255,255,255,0.98) !important;
    }
    
    /* Upload zone */
    .upload-text {
        text-align: center;
        color: #ECF0F1;
        padding: 30px;
        border: 2px dashed #7F8C8D;
        border-radius: 20px;
        background: rgba(255,255,255,0.05);
    }
    
    /* Text colors */
    h1, h2, h3, h4, h5, h6 {
        color: #2C3E50 !important;
    }
    
    p {
        color: #34495E !important;
    }
</style>
""", unsafe_allow_html=True)

# Elegant quotes - menggunakan file untuk persistensi
QUOTES_FILE = "quotes_data.json"

def load_quotes():
    try:
        if os.path.exists(QUOTES_FILE):
            with open(QUOTES_FILE, 'r') as f:
                return json.load(f)
    except:
        pass
    # Default quotes
    return [
        "Dua tahun penuh cinta, tawa, dan kenangan indah bersama Sayang.",
        "Cintaku padamu seperti waktu - tidak pernah berhenti dan selalu berlanjut.",
        "Setiap detik bersamamu adalah hadiah terindah dalam hidupku.",
        "Dua tahun bukan sekadar angka, tapi komitmen cinta yang semakin kuat.",
        "Denganmu, setiap hari terasa seperti keajaiban.",
        "Kau adalah alasan mengapa aku tersenyum setiap hari.",
        "Kenangan indah kita adalah harta paling berharga.",
        "Selamat Anniversary ke-2! Tetap bersama selamanya ya.",
        "Cinta kita tidak akan pernah pudar.",
        "730 hari penuh cinta dan kebahagiaan."
    ]

def save_quotes(data):
    with open(QUOTES_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Timeline data - menggunakan file untuk persistensi
TIMELINE_FILE = "timeline_data.json"

def load_timeline():
    try:
        if os.path.exists(TIMELINE_FILE):
            with open(TIMELINE_FILE, 'r') as f:
                return json.load(f)
    except:
        pass
    # Default timeline
    return [
        {
            "date": "Januari 2023",
            "title": "Pertemuan Pertama",
            "description": "Momen pertama kita bertemu dan semuanya dimulai dari sini."
        },
        {
            "date": "Februari 2023", 
            "title": "Mulai Pendekatan",
            "description": "Kita mulai saling mengenal lebih dalam setiap hari."
        },
        {
            "date": "Maret 2023",
            "title": "Tanggal Pertama",
            "description": "Pertama kalinya kita keluar bersama - hari yang tak terlupakan."
        },
        {
            "date": "Juni 2023",
            "title": "Jadian",
            "description": "Momen indah dimana kita resmi menjadi pasangan."
        },
        {
            "date": "Desember 2023",
            "title": "Pertama Liburan Bersama",
            "description": "Petualangan pertama kita yang penuh kenangan."
        },
        {
            "date": "Januari 2025",
            "title": "Anniversary ke-2",
            "description": "Dua tahun penuh cinta dan kebahagiaan."
        }
    ]

def save_timeline(data):
    with open(TIMELINE_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Fungsi untuk load messages
def load_messages():
    try:
        with open(MESSAGES_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

# Fungsi untuk save messages
def save_message(name, message):
    messages = load_messages()
    messages.append({
        "name": name,
        "message": message,
        "timestamp": datetime.now().isoformat()
    })
    with open(MESSAGES_FILE, 'w') as f:
        json.dump(messages, f, indent=2)

# Fungsi untuk load photos
def load_photos():
    photos = []
    if os.path.exists(UPLOAD_FOLDER):
        for filename in os.listdir(UPLOAD_FOLDER):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                photos.append(os.path.join(UPLOAD_FOLDER, filename))
    return sorted(photos, key=os.path.getmtime, reverse=True)

# Sidebar menu
st.sidebar.title("MENU")
menu = st.sidebar.radio(
    "Pilih Halaman:",
    ["Beranda", "Countdown", "Galeri Foto", "Buku Tamu", "Timeline", "Quotes"]
)

# ==================== HOME PAGE ====================
if menu == "Beranda":
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <div class="hero-title">SELAMAT ANNIVERSARY KE-2</div>
        <div class="hero-names">SAYANG</div>
        <div class="hero-tagline">"Akhirnya kita bisa mencapai 2 tahunS "</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Welcome message
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div class="romantic-card" style="text-align: center;">
            <h2 style="color: #2C3E50; font-family: 'Playfair Display', serif; font-size: 1.8rem;">
                Selamat Datang di Website Anniversary Kita
            </h2>
            <p style="font-size: 1.1rem; color: #34495E;">
                Hai kamu! Selamat merayakan 2 tahun perjalanan cinta kita!
                <br><br>
                Website ini dibuat khusus untuk merayakan setiap momen indah 
                yang telah kita lalui bersama. Di sini kamu bisa:
                <br><br>
                <b>Upload foto</b> kenangan kita<br>
                <b>Tulis ucapan</b> untuk satu sama lain<br>
                <b>Lihat countdown</b> menuju momen special kita<br>
                <b>Nikmati quotes</b> cinta romantis<br>
                <b>Lihat timeline</b> perjalanan cinta kita
            </p>
            <h3 style="color: #2C3E50; font-family: 'Playfair Display', serif; font-size: 1.5rem; margin-top: 20px;">
                With love, Sayang
            </h3>
        </div>
        """, unsafe_allow_html=True)
    
    # Navigation buttons
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    
    with col1:
        if st.button("Countdown"):
            st.rerun()
    
    with col2:
        if st.button("Galeri"):
            st.rerun()
    
    with col3:
        if st.button("Buku Tamu"):
            st.rerun()
    
    with col4:
        if st.button("Timeline"):
            st.rerun()
    
    with col5:
        if st.button("Quotes"):
            st.rerun()

# ==================== COUNTDOWN PAGE ====================
elif menu == "Countdown":
    st.markdown('<h1 class="section-header">COUNTDOWN MENUJU MOMEN SPESIAL</h1>', unsafe_allow_html=True)
    
    # Tanggal anniversary (bisa diubah)
    anniversary_date = st.date_input(
        "Pilih tanggal anniversary:",
        value=datetime(2025, 1, 15),
        min_value=datetime(2020, 1, 1),
        max_value=datetime(2030, 12, 31)
    )
    
    # Hitung selisih
    target_date = datetime.combine(anniversary_date, datetime.min.time())
    now = datetime.now()
    diff = target_date - now
    
    if diff.total_seconds() > 0:
        days = diff.days
        hours, remainder = divmod(diff.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        # Tampilkan countdown
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="countdown-item">
                <div class="countdown-number">{days}</div>
                <div class="countdown-label">Hari</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="countdown-item">
                <div class="countdown-number">{hours}</div>
                <div class="countdown-label">Jam</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="countdown-item">
                <div class="countdown-number">{minutes}</div>
                <div class="countdown-label">Menit</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="countdown-item">
                <div class="countdown-number">{seconds}</div>
                <div class="countdown-label">Detik</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="romantic-card" style="text-align: center; margin-top: 40px;">
            <h2 style="color: #2C3E50;">{days} hari, {hours} jam, {minutes} menit, {seconds} detik menuju hari istimewa kita!</h2>
            <p style="font-size: 1.2rem; color: #34495E;">Setiap detik bersamamu adalah anugerah terindah.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="romantic-card" style="text-align: center;">
            <h2 style="color: #2C3E50; font-size: 2.5rem;">HAPPY 2ND ANNIVERSARY!</h2>
            <p style="font-size: 1.5rem; color: #34495E;">
                Selamat! Kita sudah bersama selama 2 tahun penuh cinta!
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Auto refresh countdown
    import time
    time.sleep(1)
    st.rerun()

# ==================== PHOTO GALLERY PAGE ====================
elif menu == "Galeri Foto":
    st.markdown('<h1 class="section-header">GALERI FOTO KENANGAN</h1>', unsafe_allow_html=True)
    
    # Upload foto
    st.markdown("""
    <div class="romantic-card">
        <h3 style="color: #2C3E50; text-align: center; font-family: 'Playfair Display', serif;">Upload Foto Kenangan</h3>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Pilih foto untuk diupload:",
        type=['png', 'jpg', 'jpeg', 'gif'],
        help="Upload foto kenangan kamu dan Rifa/Rafa!"
    )
    
    if uploaded_file is not None:
        # Simpan foto
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uploaded_file.name}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        with open(filepath, 'wb') as f:
            f.write(uploaded_file.getbuffer())
        
        st.success(f"Foto berhasil diupload: {uploaded_file.name}!")
        st.balloons()
    
    # Tampilkan galeri
    st.markdown("<br>", unsafe_allow_html=True)
    photos = load_photos()
    
    if photos:
        st.markdown(f"""
        <div class="romantic-card">
            <h3 style="color: #2C3E50; text-align: center; font-family: 'Playfair Display', serif;">{len(photos)} Foto Kenangan</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Grid layout untuk foto
        cols = st.columns(3)
        for i, photo_path in enumerate(photos):
            with cols[i % 3]:
                try:
                    img = Image.open(photo_path)
                    img.thumbnail((300, 300))
                    st.image(img, use_container_width=True)
                    
                    # Hapus button
                    if st.button(f"Hapus foto", key=f"delete_{i}"):
                        os.remove(photo_path)
                        st.success("Foto dihapus!")
                        st.rerun()
                except Exception as e:
                    st.error(f"Error loading photo: {e}")
    else:
        st.markdown("""
        <div class="romantic-card" style="text-align: center;">
            <p style="font-size: 1.2rem; color: #34495E;">
                Belum ada foto. Upload foto pertama kamu sekarang!
            </p>
        </div>
        """, unsafe_allow_html=True)

# ==================== GUEST BOOK PAGE ====================
elif menu == "Buku Tamu":
    st.markdown('<h1 class="section-header">BUKU TAMU</h1>', unsafe_allow_html=True)
    
    # Form untuk menambah ucapan
    st.markdown("""
    <div class="romantic-card">
        <h3 style="color: #2C3E50; text-align: center; font-family: 'Playfair Display', serif;">Tulis Ucapan</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("message_form"):
        name = st.text_input("Nama kamu:", placeholder="Contoh: Rifa/Rafa")
        message = st.text_area("Ucapan cinta kamu:", placeholder="Tulis sesuatu yang romantis...", height=100)
        
        submit = st.form_submit_button("Kirim Ucapan")
        
        if submit and name and message:
            save_message(name, message)
            st.success("Ucapan berhasil dikirim!")
            st.balloons()
            st.rerun()
    
    # Tampilkan semua ucapan
    st.markdown("<br>", unsafe_allow_html=True)
    messages = load_messages()
    
    if messages:
        st.markdown(f"""
        <div class="romantic-card">
            <h3 style="color: #2C3E50; text-align: center; font-family: 'Playfair Display', serif;">{len(messages)} Ucapan Cinta</h3>
        </div>
        """, unsafe_allow_html=True)
        
        for i, msg in enumerate(reversed(messages)):
            st.markdown(f"""
            <div class="message-card">
                <div class="message-name">{msg['name']}</div>
                <div class="message-text">"{msg['message']}"</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="romantic-card" style="text-align: center;">
            <p style="font-size: 1.2rem; color: #34495E;">
                Belum ada ucapan. Tulis yang pertama sekarang!
            </p>
        </div>
        """, unsafe_allow_html=True)

# ==================== TIMELINE PAGE ====================
elif menu == "Timeline":
    st.markdown('<h1 class="section-header">TIMELINE CINTA KITA</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="romantic-card" style="text-align: center;">
        <h2 style="color: #2C3E50; font-family: 'Playfair Display', serif; font-size: 1.8rem;">
            Perjalanan Cinta Kita Selama 2 Tahun
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Load timeline data
    timeline_data = load_timeline()
    
    # Tampilkan timeline dengan tombol hapus
    for i, item in enumerate(timeline_data):
        col1, col2 = st.columns([4, 1])
        with col1:
            if i % 2 == 0:
                st.markdown(f"""
                <div class="timeline-item">
                    <div class="timeline-date">{item['date']}</div>
                    <div class="timeline-title">{item['title']}</div>
                    <p style="color: #34495E;">{item['description']}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="timeline-item" style="border-left-color: #34495E;">
                    <div class="timeline-date">{item['date']}</div>
                    <div class="timeline-title">{item['title']}</div>
                    <p style="color: #34495E;">{item['description']}</p>
                </div>
                """, unsafe_allow_html=True)
        with col2:
            if st.button(f"Hapus", key=f"delete_timeline_{i}"):
                timeline_data.pop(i)
                save_timeline(timeline_data)
                st.success("Momen dihapus!")
                st.rerun()
    
    # Tambahkan momen baru
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="romantic-card">
        <h3 style="color: #2C3E50; text-align: center; font-family: 'Playfair Display', serif;">Tambah Momen Baru</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("timeline_form"):
        new_date = st.text_input("Tanggal:", placeholder="Contoh: April 2023")
        new_title = st.text_input("Judul momen:", placeholder="Contoh: Pertama ketemu orang tua")
        new_desc = st.text_area("Deskripsi:", placeholder="Ceritakan momen ini...")
        
        submit_timeline = st.form_submit_button("Simpan Momen")
        
        if submit_timeline and new_date and new_title and new_desc:
            timeline_data.insert(0, {
                "date": new_date,
                "title": new_title,
                "description": new_desc
            })
            save_timeline(timeline_data)
            st.success("Momen berhasil ditambahkan!")
            st.rerun()

# ==================== QUOTES PAGE ====================
elif menu == "Quotes":
    st.markdown('<h1 class="section-header">QUOTES CINTA</h1>', unsafe_allow_html=True)
    
    # Load quotes
    quotes_data = load_quotes()
    
    # Generate random quote
    if st.button("Acak Quotes"):
        import random
        random.shuffle(quotes_data)
        save_quotes(quotes_data)
        st.rerun()
    
    # Tampilkan quotes dengan tombol hapus
    for i, quote in enumerate(quotes_data[:5]):
        col1, col2 = st.columns([5, 1])
        with col1:
            st.markdown(f"""
            <div class="romantic-card" style="text-align: center;">
                <p style="font-size: 1.3rem; color: #34495E; font-style: italic; font-family: 'Cormorant Garamond', serif;">
                    {quote}
                </p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            if st.button(f"Hapus", key=f"delete_quote_{i}"):
                quotes_data.pop(i)
                save_quotes(quotes_data)
                st.success("Quote dihapus!")
                st.rerun()
    
    # Quote of the day
    import random
    quote_of_day = random.choice(quotes_data)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="romantic-card" style="text-align: center; background: linear-gradient(135deg, #2C3E50, #34495E);">
        <h2 style="color: #ECF0F1; font-family: 'Playfair Display', serif; font-size: 1.8rem;">
            Quote of the Day
        </h2>
        <p style="font-size: 1.5rem; color: #ECF0F1; font-style: italic; font-family: 'Cormorant Garamond', serif;">
            {quote_of_day}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Tambahkan quote baru
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="romantic-card">
        <h3 style="color: #2C3E50; text-align: center; font-family: 'Playfair Display', serif;">Tambah Quote Baru</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("quote_form"):
        new_quote = st.text_area("Tulis quote baru:", placeholder="Tulis quote cinta...", height=100)
        
        submit_quote = st.form_submit_button("Simpan Quote")
        
        if submit_quote and new_quote:
            quotes_data.append(new_quote)
            save_quotes(quotes_data)
            st.success("Quote berhasil ditambahkan!")
            st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: #BDC3C7;">
    <p style="font-size: 1.1rem; font-family: 'Playfair Display', serif;">
        Dibuat dengan cinta untuk Sayang<br>
        Selamat Anniversary ke-2!
    </p>
</div>
""", unsafe_allow_html=True)
