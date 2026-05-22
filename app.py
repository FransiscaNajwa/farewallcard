import streamlit as st

# ==========================================
# ⚙️ CONFIG & STYLE
# ==========================================
st.set_page_config(page_title="Farewell Memory Lane", page_icon="🍃", layout="centered")

# Custom CSS untuk Estetika Warm Organic
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@400;600&display=swap');

    /* Background Utama */
    .stApp {
        background-color: #fdfaf1;
    }

    /* Container Card */
    .main-card {
        background-color: #ffffff;
        padding: 40px;
        border-radius: 30px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.05);
        border: 1px solid #e8e2d6;
        text-align: center;
    }

    /* Tipografi */
    .serif-title {
        font-family: 'DM Serif Display', serif;
        color: #1a2e35;
        font-size: 50px;
        margin-bottom: 10px;
    }

    .sans-text {
        font-family: 'Inter', sans-serif;
        color: #4a5d23;
        font-size: 18px;
    }

    /* Grid Foto */
    .photo-frame {
        border-radius: 15px;
        overflow: hidden;
        border: 5px solid #fff;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 10px;
    }

    /* Tombol Custom */
    div.stButton > button {
        background-color: #1a2e35 !important;
        color: white !important;
        border-radius: 50px !important;
        padding: 10px 25px !important;
        font-family: 'Inter', sans-serif !important;
        border: none !important;
        transition: 0.3s;
    }
    
    div.stButton > button:hover {
        background-color: #3d5a44 !important;
        transform: scale(1.05);
    }

    /* Tab Style */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        justify-content: center;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: #f1f3e9;
        border-radius: 50px;
        padding: 5px 20px;
        color: #4a5d23;
    }

    .stTabs [aria-selected="true"] {
        background-color: #dbe4c6 !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 🕹️ STATE MANAGEMENT
# ==========================================
if 'step' not in st.session_state:
    st.session_state.step = 'start'

def change_step(next_step):
    st.session_state.step = next_step

def change_memory_part(part):
    st.session_state.memory_part = part

# ==========================================
# 🏠 SCENE 1: START (COVER)
# ==========================================
if st.session_state.step == 'start':
    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.container():
        st.markdown(f"""
            <div class="main-card">
                <p style="letter-spacing: 2px; color: #8c8579; font-weight: 600;">KENANGAN KITA</p>
                <h1 class="serif-title">Selamat Jalan,<br>Teman-teman!</h1>
                <p class="sans-text">Makasih buat semua waktu dan kenangan serunya ya!</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.button("Mulai Lihat Kenangan 🤍", on_click=change_step, args=('memories',), use_container_width=True)

# ==========================================
# 🎞️ SCENE 2: MEMORIES (TAB PER TAB)
# ==========================================
elif st.session_state.step == 'memories':
    st.markdown(f'<h2 class="serif-title" style="text-align:center; font-size:35px;">Kenangan Seru Kita</h2>', unsafe_allow_html=True)
    
    html_content = """
<style>
@keyframes slideUpTab {
    0% { opacity: 0; transform: translateY(60px); }
    100% { opacity: 1; transform: translateY(0); }
}
.scene-container {
    display: flex;
    flex-direction: row;
    gap: 20px;
    margin-top: 20px;
}
.scene-card {
    flex: 1;
    background: #ffffff;
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 10px 20px rgba(0,0,0,0.05);
    border: 1px solid #e8e2d6;
    opacity: 0;
    animation: slideUpTab 0.8s ease-out forwards;
}
.scene-1 { animation-delay: 0.3s; }
.scene-2 { animation-delay: 1.2s; }

.photo-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 15px;
    margin-top: 15px;
}
.photo-item {
    text-align: center;
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    color: #4a5d23;
    font-weight: 600;
}
.photo-item img {
    width: 100%;
    border-radius: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    margin-bottom: 8px;
    object-fit: cover;
    aspect-ratio: 1;
    transition: transform 0.3s;
}
.photo-item img:hover {
    transform: scale(1.05);
}

/* Button animation */
div.stButton {
    opacity: 0;
    animation: slideUpTab 0.8s ease-out forwards;
    animation-delay: 2.2s;
    margin-top: 30px;
}

@media (max-width: 768px) {
    .scene-container {
        flex-direction: column;
    }
}
</style>

<div class="scene-container">
<!-- SCENE A -->
<div class="scene-card scene-1">
<h3 style="text-align:center; color:#4a5d23; font-family:'DM Serif Display', serif; margin:0;">🎬 Foto 1</h3>
<p style="text-align:center; font-size:14px; color:#8c8579; margin-top:5px;">Lagi pada serius kerja</p>
<div class="photo-grid">
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?q=80&w=500" />
Budi (Design)
</div>
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1556761175-b413da4baf72?q=80&w=500" />
Andi (Tech)
</div>
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1543269865-cbf427effbad?q=80&w=500" />
Sari (Finance)
</div>
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1521737604893-d14cc237f11d?q=80&w=500" />
Nia (HR)
</div>
</div>
</div>

<!-- SCENE B -->
<div class="scene-card scene-2">
<h3 style="text-align:center; color:#4a5d23; font-family:'DM Serif Display', serif; margin:0;">🌟 Foto 2</h3>
<p style="text-align:center; font-size:14px; color:#8c8579; margin-top:5px;">Waktu santai & ketawa bareng</p>
<div class="photo-grid">
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1517048676732-d65bc937f952?q=80&w=500" />
Meeting Sore
</div>
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1519389950473-47ba0277781c?q=80&w=500" />
Workshop Seru
</div>
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1522071820081-009f0129c71c?q=80&w=500" />
Lunch Bareng
</div>
<div class="photo-item">
<img src="https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?q=80&w=500" />
Office Event
</div>
</div>
</div>
</div>
"""
    st.markdown(html_content, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Lanjut ✨", on_click=change_step, args=('final',), use_container_width=True):
        pass

# ==========================================
# 👋 SCENE 3: CLOSING (SEE YOU AGAIN)
# ==========================================
elif st.session_state.step == 'final':
    st.balloons()
    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.container():
        st.markdown(f"""
            <div class="main-card" style="border: 2px dashed #dbe4c6;">
                <h1 class="serif-title" style="color: #4a5d23;">Sampai Jumpa Lagi! 👋</h1>
                <p class="sans-text">Makasih ya udah jadi temen kerja yang asik. <br>
                Sukses terus buat kalian semua!</p>
                <br>
                <div style="font-size: 30px;">
                    <a href="#" style="text-decoration:none;">💼</a> &nbsp; 
                    <a href="#" style="text-decoration:none;">📸</a> &nbsp; 
                    <a href="#" style="text-decoration:none;">💬</a>
                </div>
                <p style="font-size:12px; color:#888; margin-top:20px;">Jangan lupa ngabarin!</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄 Lihat Lagi"):
            change_step('start')