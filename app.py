import streamlit as st
import time
import os

# --- 1. PAGE SETUP ---
st.set_page_config(
    page_title="Happy 19th Birthday Naina! 🎉",
    page_icon="🎂",
    layout="centered"
)

# --- 2. PASSWORD LOCK ---
PASSWORD = "Naina Maurya"

if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔒 Confidential Birthday Surprise")
    user_input = st.text_input("Enter Passcode (Name with Surname):", type="password")
    if st.button("Unlock Surprise ✨"):
        if user_input.strip().lower() == PASSWORD.lower():
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect Passcode! Hint: Enter full name with surname.")
    st.stop()

# --- HELPER FUNCTION FOR MEDIA ---
def get_file_path(base_name, folder="assets"):
    extensions = ['.png', '.jpg', '.jpeg', '.JPG', '.JPEG', '.PNG', '.webp', '.mp3']
    for ext in extensions:
        path = f"{folder}/{base_name}{ext}"
        if os.path.exists(path):
            return path
    return None

# --- 3. CUSTOM STYLING WITH CLEAR FLOATING ANIMATION ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #ffffff;
        overflow-x: hidden;
    }
    
    /* CLEAR & SMOOTH FLOATING BACKGROUND EMOJIS */
    .floating-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    .float-item {
        position: absolute;
        bottom: -10vh;
        display: block;
        font-size: 1.6rem; /* Clear & readable size */
        opacity: 0.75;
        animation: floatUpAndSway 10s infinite linear;
    }
    
    /* Varied positions, speeds & delays */
    .float-item:nth-child(1) { left: 5%;  animation-duration: 9s;  animation-delay: 0s; }
    .float-item:nth-child(2) { left: 18%; animation-duration: 12s; animation-delay: 2s; }
    .float-item:nth-child(3) { left: 32%; animation-duration: 8s;  animation-delay: 4s; }
    .float-item:nth-child(4) { left: 45%; animation-duration: 11s; animation-delay: 1s; }
    .float-item:nth-child(5) { left: 58%; animation-duration: 10s; animation-delay: 5s; }
    .float-item:nth-child(6) { left: 70%; animation-duration: 13s; animation-delay: 3s; }
    .float-item:nth-child(7) { left: 82%; animation-duration: 9s;  animation-delay: 6s; }
    .float-item:nth-child(8) { left: 92%; animation-duration: 11s; animation-delay: 1.5s; }

    /* Continuous float upward with gentle side swaying */
    @keyframes floatUpAndSway {
        0% {
            transform: translateY(0) translateX(0) rotate(0deg);
            opacity: 0;
        }
        20% {
            opacity: 0.75;
        }
        50% {
            transform: translateY(-50vh) translateX(25px) rotate(180deg);
            opacity: 0.85;
        }
        80% {
            opacity: 0.75;
        }
        100% {
            transform: translateY(-115vh) translateX(-20px) rotate(360deg);
            opacity: 0;
        }
    }

    .popup-card {
        background: linear-gradient(135deg, #831843 0%, #be185d 100%);
        padding: 25px;
        border-radius: 20px;
        border: 3px solid #f472b6;
        text-align: center;
        box-shadow: 0 10px 30px rgba(244, 114, 182, 0.3);
        margin-top: 15px;
        margin-bottom: 20px;
        position: relative;
        z-index: 1;
    }
    .popup-title {
        color: #fef08a !important;
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 10px;
    }
    .popup-text {
        color: #ffffff !important;
        font-size: 1.15rem;
        line-height: 1.7;
    }
    .memory-card {
        background-color: #f8fafc;
        padding: 22px;
        border-radius: 18px;
        border-left: 6px solid #be185d;
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
        margin-top: 12px;
        margin-bottom: 25px;
        position: relative;
        z-index: 1;
    }
    .memory-note {
        color: #0f172a !important;
        font-size: 1.15rem !important;
        line-height: 1.6;
        font-weight: 600;
    }
    .dil-ki-baat-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #3b82f6;
        margin-bottom: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        position: relative;
        z-index: 1;
    }
    .dil-ki-baat-title {
        color: #1e3a8a !important;
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 8px;
    }
    .dil-ki-baat-text {
        color: #0f172a !important;
        font-size: 1.05rem;
        line-height: 1.6;
    }
    .ceo-card {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
        padding: 25px;
        border-radius: 20px;
        border: 2px solid #6366f1;
        box-shadow: 0 10px 30px rgba(99, 102, 241, 0.3);
        text-align: center;
        margin-top: 15px;
        position: relative;
        z-index: 1;
    }
    .stButton>button {
        background: linear-gradient(90deg, #ec4899 0%, #8b5cf6 100%);
        color: #ffffff !important;
        border-radius: 30px;
        border: none;
        padding: 12px 24px;
        font-weight: bold;
        font-size: 1.1rem;
        box-shadow: 0 4px 15px rgba(236, 72, 153, 0.4);
        width: 100%;
        position: relative;
        z-index: 1;
    }
    </style>

    <!-- FLOATING BACKGROUND ELEMENTS -->
    <div class="floating-bg">
        <span class="float-item">🍫</span>
        <span class="float-item">🎁</span>
        <span class="float-item">🍬</span>
        <span class="float-item">✨</span>
        <span class="float-item">🍭</span>
        <span class="float-item">👑</span>
        <span class="float-item">💖</span>
        <span class="float-item">🍰</span>
    </div>
""", unsafe_allow_html=True)

# Initial Confetti
st.balloons()

# --- STEP 1: INITIAL PROFILE PHOTO & WISH (HELD FOR 10 SECONDS) ---
popup_placeholder = st.empty()

with popup_placeholder.container():
    profile_pic = get_file_path("Naina_profile") or get_file_path("naina_profile")

    if profile_pic:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image(profile_pic, use_container_width=True)

    st.markdown("""
        <div class="popup-card">
            <div class="popup-title">Happy 19th Birthday, Naina! 🤍🎂</div>
            <div class="popup-text">
                <b>May your heart always stay kind, your thoughts stay pure, and your life become a quiet example of greatness...</b> ✨<br><br>
                Welcome to your special 19th birthday memory reel! 🎉🚀
            </div>
        </div>
    """, unsafe_allow_html=True)

# 10 Seconds Wait for Initial Pop-up
time.sleep(10)

# Audio Track
audio_path = get_file_path("song")
if audio_path:
    st.audio(audio_path, format="audio/mp3")

st.markdown("---")

# DATA FOR YOUR EXACT 12 PHOTOS
memories = [
    {"tag": "Memory 1", "title": "Our first achievement💫", "photo": "photo-1.", "note": "🎂 Wishing you the happiest 19th Birthday! May this year bring endless happiness and beautiful moments in your life."},
    {"tag": "Memory 2", "title": "The photo of togetherness 📚", "photo": "photo-2", "note": "🚀 May your technical skills, coding journey, and future career shine bright like a star! Success is waiting for you."},
    {"tag": "Memory 3", "title": "imaginary Cooperate Employees", "photo": "photo-3", "note": "🤝 Thank you for being such an incredible friend! College lectures and study stress become so easy with you around."},
    {"tag": "Memory 4", "title": "Leadership which is our shine 🤝", "photo": "photo-4", "note": "🎂 Happy Birthday Naina! May your smile never fade and your dreams get bigger and bigger every single day."},
    {"tag": "Memory 5", "title": "Picnic enjoyment 💡", "photo": "photo-5", "note": "🚀 Wishing you top grades in B.Tech, zero bugs in your code, and limitless success in everything you build!"},
    {"tag": "Memory 6", "title": "Beginning of carrier suprisingly in same college and branch☕", "photo": "photo-6", "note": "🤝 Thank you for all the endless gup-shup, chai breaks, and for always understanding without saying a word."},
    {"tag": "Memory 7", "title": "First year photo capture in the symbol of using mobile phone in college 🤍", "photo": "photo-7", "note": "🎂 Happy 19th! May this new chapter of your life be filled with pure peace, good health, and infinite achievements."},
    {"tag": "Memory 8", "title": "After farewell meeting 1st time in school ", "photo": "photo-8", "note": "🚀 To a future leader and innovator! May your vision and hard work take you to the highest peaks of your career."},
    {"tag": "Memory 9", "title": "Growing Together 🌱", "photo": "photo-9", "note": "🤝 Thank you for being my constant support system through all project stress, exams, and daily chaos!"},
    {"tag": "Memory 10", "title": "Happiness of being senior🏡", "photo": "photo-10", "note": "🎂 May your 19th year unlock incredible opportunities, dream projects, and unconditional happiness!"},
    {"tag": "Memory 11", "title": "Golden Moments ✨", "photo": "photo-11", "note": "🚀 Keep shining, keep growing, and keep inspiring everyone around you! You are destined for great things."},
    {"tag": "Memory 12", "title": "unforgettable memories 🤍", "photo": "photo-12", "note": "🤝 Thank you for being more than just a friend — a true partner in every crime, study session, and success!"}
]

# --- VIEW MODE SELECTOR ---
view_mode = st.radio("Choose Mode:", ["👁️ Preview All Photos & Notes (Static)", "▶️ Play Slideshow Reel"], horizontal=True)

if view_mode == "👁️ Preview All Photos & Notes (Static)":
    st.info("💡 Iss mode mein aap saari photos aur unke niche ke text ko bina timer ke ek saath dekh sakti hain!")
    for item in memories:
        st.markdown(f"### {item['tag']}: {item['title']}")
        img_path = get_file_path(item['photo'])
        if img_path:
            st.image(img_path, use_container_width=True)
        else:
            st.warning(f"📸 Image missing: `assets/{item['photo']}.png` ko assets folder mein check karein!")
            
        st.markdown(f"""
            <div class="memory-card">
                <div class="memory-note">{item['note']}</div>
            </div>
        """, unsafe_allow_html=True)

else:
    if st.button("▶️ Start Timer Slideshow"):
        memory_container = st.empty()
        progress_bar = st.progress(0)
        
        total_audio_time = 199 # seconds
        per_slide_time = max(4, total_audio_time // len(memories))
        
        for idx, item in enumerate(memories):
            progress_bar.progress((idx + 1) / len(memories))
            img_path = get_file_path(item['photo'])
            
            with memory_container.container():
                st.markdown(f"### {item['title']}")
                if img_path:
                    st.image(img_path, use_container_width=True)
                
                st.markdown(f"""
                    <div class="memory-card">
                        <div class="memory-note">{item['note']}</div>
                    </div>
                """, unsafe_allow_html=True)
                
            time.sleep(per_slide_time)
        st.success("✨ Memory Reel Completed! Now move to the End Wish below! 👇")

st.markdown("---")

# --- STEP 3: END PHOTO & GRAND CLOSING WISH ---
st.subheader("👑 Chapter 19 Grand Closing Wish")

end_pic = get_file_path("Naina_end") or get_file_path("naina_end")

if end_pic:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image(end_pic, use_container_width=True)

st.markdown("""
    <div class="popup-card" style="background: linear-gradient(135deg, #1e1b4b 0%, #431407 100%); border-color: #f59e0b;">
        <div class="popup-title" style="color: #fef08a !important;">🎉 HAPPY 19TH BIRTHDAY ONCE AGAIN, NAINA! 🎂✨</div>
        <div class="popup-text">
            Here's to the end of a beautiful memory reel and the start of your most magnificent year yet! 🌟<br>
            May your 19th year bring you unshakeable confidence, giant breakthroughs, and success in everything you pursue. Keep dominating, stay awesome, and keep smiling always! ❤️🚀
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")

# --- STEP 4: DIL KI BAAT ---
st.subheader("💌 Dil Ki Gehri Baatein")

with st.expander("💖 What your friendship means to me..."):
    st.markdown("""
        <div class="dil-ki-baat-card">
            <div class="dil-ki-baat-title">💙 To My Dearest Friend, Naina</div>
            <div class="dil-ki-baat-text">
                Dearest Naina, tumko pta hai, tum mere family members ke bad sabse jyada close ho. I love you too much!!! Tumhari aur meri friendship god ne shayad isiliye karayi hai kyuki ham dono hi "SIMPLE LIVING, HIGH THINKING" me believe karte hai. No doubt, abhi bhi mai tumhare sabhi secrets nhi janti hu, still mai tumhe achhe se samajhne ki koshish jarur karti hu.. Ham school se college aye to jane kitne hi log hamare friends bankar hamare secrets janna chahte the, pr hamari friendhip milestone hai.. Ab hame kuchh to aisa karna hoga ki log hamari friendship ka example de.. Because we both belive in "BEING UNIQUE, AN GOOD EXAMPLE" for everyone..
            </div>
        </div>
    """, unsafe_allow_html=True)

with st.expander("🌟 Open when you feel low or stressed..."):
    st.markdown("""
        <div class="dil-ki-baat-card">
            <div class="dil-ki-baat-title">💙 Remember How Strong You Are!</div>
            <div class="dil-ki-baat-text">
                Naina, you are super strong and capable! College deadlines, exams, ya life challenges... sab smooth ho jayenge, tension mat lo! Tumhare andar ki strength aur determination hamesha tumhe aage le jayegi. Mai Tumhare saath hoon, hamesha! 💪✨ Tum sirf Meri vo friend nhi ho jisse mai bat sirf hasne ke liye karti hu, balki tum meri sabhi feelings and emotions ki equal distributer ho.. Mere liye ye sabhi  technical knowledge jo ham gain kar rhe hai, shayad itni jyada tough hoti ki tum soch nhi sakti.. Again I want to say you LOVE YOU TOO MUCH..
            </div>
        </div>
    """, unsafe_allow_html=True)

with st.expander("🌸 A promise for the future..."):
    st.markdown("""
        <div class="dil-ki-baat-card">
            <div class="dil-ki-baat-title">💙 Forever & Always</div>
            <div class="dil-ki-baat-text">
                No matter where life takes us, college ke baad bhi hamari friendship aisi hi unbreakable rahegi! Take care of yourself NAINA, You are the most essential person of my life.. 
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- STEP 5: CAKE CUTTING PHASE ---
st.subheader("🎂 Virtual Cake Cutting")

if 'cake_cut' not in st.session_state:
    st.session_state.cake_cut = False

if not st.session_state.cake_cut:
    st.markdown("### 🎂 🕯️ Make a wish and cut the cake! 🕯️ 🎂")
    if st.button("🔪 Cut Birthday Cake!"):
        st.session_state.cake_cut = True
        st.balloons()
        st.rerun()
else:
    st.markdown("### 🎉 YAY! CAKE CUTTING DONE! 🍰🥳")
    st.markdown("Here is your delicious slice of cake: 🍰✨")

st.markdown("---")

# --- STEP 6: FUTURE TECH CEOs GIFT VOUCHER ---
if st.session_state.cake_cut:
    st.subheader("🎁 Future Tech Co-Founders & CEOs Voucher")
    st.markdown("""
        <div class="ceo-card">
            <h2 style="color: #fef08a; margin-top: 0;">🚀 OFFICIAL FUTURE TECH FOUNDERS OFFER LETTER 🚀</h2>
            <hr style="border-color: #6366f1;">
            <p style="font-size: 1.15rem; color: #e0e7ff;">
                <b>Company Name:</b> NextGen AI & Tech Solutions Inc. 🤖✨<br>
                <b>Designation:</b> Co-Founder & Chief Executive Officer (CEO) 👑<br>
                <b>Appointed CEOs:</b> Shikha Yadav & Naina 🤝
            </p>
            <div style="background-color: rgba(255, 255, 255, 0.1); padding: 15px; border-radius: 12px; margin-top: 15px;">
                <p style="color: #a5f3fc; font-size: 1.05rem; margin: 0;">
                    <b>Voucher Privileges:</b><br>
                    • 100% Equity in Unbreakable Friendship 💼<br>
                    • Unlimited Brainstorming Coffee Sessions ☕<br>
                    • 1 Celebratory CEO Treat on Me! 🍰 pizza / coffee session<br>
                </p>
            </div>
            <p style="font-size: 0.95rem; color: #94a3b8; margin-top: 15px; margin-bottom: 0;">
                Valid Exclusively for Naina • Non-Transferable • Valid Worldwide 🌍
            </p>
        </div>
    """, unsafe_allow_html=True)