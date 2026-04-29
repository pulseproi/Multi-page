import streamlit as st
import re
from datetime import datetime

st.set_page_config(page_title="Contact | Rena Valenzuela", page_icon="📬", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');
:root{--purple:#6C63FF;--cyan:#00D4FF;--pink:#FF6B9D;--bg:#0F0F1A;--card:#1A1A2E;--border:#2A2A42;--text:#E8E8F0;--muted:#8888AA;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--text);}
.stApp{background:var(--bg);}
[data-testid="stSidebar"]{background:var(--card)!important;border-right:1px solid var(--border);}
[data-testid="stSidebar"] *{color:var(--text)!important;}
.hero-title{font-family:'Space Mono',monospace;font-size:clamp(1.8rem,4vw,2.8rem);font-weight:700;background:linear-gradient(135deg,var(--purple),var(--cyan));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1.2;margin:0;}
.section-title{font-family:'Space Mono',monospace;font-size:1.3rem;color:var(--cyan);border-bottom:1px solid var(--border);padding-bottom:.4rem;margin-bottom:1rem;}
.glow-line{height:2px;background:linear-gradient(90deg,transparent,var(--purple),var(--cyan),transparent);border:none;margin:1.5rem 0;}
.card{background:#1A1A2E;border:1px solid #2A2A42;border-radius:16px;padding:1.5rem;margin-bottom:1rem;}
.social-btn{display:flex;align-items:center;gap:.8rem;background:#1A1A2E;border:1px solid #2A2A42;border-radius:12px;padding:1rem 1.2rem;margin-bottom:.7rem;text-decoration:none;transition:border-color .2s,transform .2s;cursor:pointer;}
.social-btn:hover{border-color:#6C63FF;transform:translateX(4px);}
.social-icon{font-size:1.4rem;flex-shrink:0;}
.social-name{font-weight:600;font-size:.95rem;}
.social-handle{font-size:.78rem;color:#8888AA;}
.stButton>button{background:linear-gradient(135deg,#6C63FF,#9B59B6);color:#fff;border:none;border-radius:8px;font-weight:600;padding:.55rem 1.5rem;transition:opacity .2s,transform .2s;width:100%;}
.stButton>button:hover{opacity:.85;transform:translateY(-1px);}
.stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div{
    background:#1A1A2E!important;border:1px solid #2A2A42!important;border-radius:8px!important;color:#E8E8F0!important;}
.stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus{border-color:#6C63FF!important;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:1rem 0 1.5rem'>
        <div style='font-size:3rem'>❤️</div>
        <div style='font-family:"Space Mono",monospace;font-size:1rem;color:#6C63FF;font-weight:700'>Rena Valenzuela</div>
        <div style='font-size:.78rem;color:#8888AA'>Full-Stack Developer</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

# ── Header ────────────────────────────────────────────────────
st.markdown('<p class="hero-title">Get in Touch</p>', unsafe_allow_html=True)
st.markdown('<p style="color:#8888AA;margin-bottom:1rem">Have a project idea, question, or just want to say hi? I\'d love to hear from you.</p>', unsafe_allow_html=True)
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

form_col, info_col = st.columns([3, 2], gap="large")

# ── Contact Form ──────────────────────────────────────────────
with form_col:
    st.markdown('<p class="section-title">// Send a Message</p>', unsafe_allow_html=True)

    with st.form("contact_form", clear_on_submit=True):
        name = st.text_input("Your Name *", placeholder="Jane Doe")

        email = st.text_input("Email Address *", placeholder="jane@example.com")

        subject = st.selectbox("Subject *", [
            "💼 Project / Collaboration",
            "💬 General Inquiry",
            "🐛 Bug Report",
            "📰 Press / Media",
            "🤝 Job Opportunity",
            "☕ Just Saying Hi!",
        ])

        message = st.text_area("Message *", placeholder="Tell me about your project, idea, or question...", height=150)

        budget = st.select_slider(
            "Project Budget (if applicable)",
            options=["N/A", "< $1k", "$1k–$5k", "$5k–$15k", "$15k–$50k", "$50k+"],
            value="N/A"
        )

        submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)

    if submitted:
        errors = []
        if not name.strip():
            errors.append("Name is required.")
        if not email.strip() or "@" not in email:
            errors.append("A valid email is required.")
        if not message.strip() or len(message.strip()) < 20:
            errors.append("Message must be at least 20 characters.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            st.balloons()
            st.success(f"""
            ✅ **Message sent successfully!**

            Thanks **{name}**! I'll get back to you at `{email}` within 1–2 business days.
            """)
            st.markdown(f"""
            <div class="card" style='border-color:#6C63FF'>
                <div style='font-size:.8rem;color:#8888AA'>Your message summary</div>
                <div style='margin-top:.5rem'><strong>From:</strong> {name} ({email})</div>
                <div><strong>Subject:</strong> {subject}</div>
                <div><strong>Budget:</strong> {budget}</div>
                <div style='margin-top:.4rem;font-size:.88rem;color:#AAAACC'>{message[:200]}{'...' if len(message)>200 else ''}</div>
            </div>
            """, unsafe_allow_html=True)

# ── Contact Info ──────────────────────────────────────────────
with info_col:
    st.markdown('<p class="section-title">// Connect</p>', unsafe_allow_html=True)

    socials = [
        ("🐙", "GitHub",    "@renavalenzuela",   "github.com/renavalenzuela"),
        ("📧", "Email",     "Direct",        "valenzuelarena94@gmail.com.dev"),
        ("📝", "Dev.to",    "@renavalenzuela",   "dev.to/renavalenzuela"),
    ]

    for icon, platform, handle, link in socials:
        st.markdown(f"""
        <div class="social-btn">
            <div class="social-icon">{icon}</div>
            <div>
                <div class="social-name">{platform}</div>
                <div class="social-handle">{handle} · {link}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Availability card
    st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">// Availability</p>', unsafe_allow_html=True)

    now = datetime.now()
    st.markdown(f"""
    <div class="card" style='border-color:#34D399'>
        <div style='display:flex;align-items:center;gap:.6rem;margin-bottom:.8rem'>
            <span style='color:#34D399;font-size:1.1rem'>●</span>
            <span style='font-weight:700'>Open to opportunities</span>
        </div>
        <div style='font-size:.85rem;color:#8888AA;line-height:1.7'>
            🕐 Timezone: PST (UTC-8)<br>
            ⚡ Typical response: &lt;24 hours<br>
            📅 Available: Mon–Fri<br>
            🌐 Remote-first preferred
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Fun interactive section
    st.markdown('<p class="section-title" style="margin-top:1rem">// Quick Trivia</p>', unsafe_allow_html=True)
    trivia_q = [
        ("What's rena's favourite language?", ["Python 🐍", "TypeScript", "Go", "Rust"]),
        ("How many coffees per day?",          ["1", "2", "3 ☕", "4+"]),
        ("Preferred work setup?",              ["Full remote 🏠", "Hybrid", "Office", "Café"]),
    ]
    q_text, opts = trivia_q[hash(str(now.day)) % len(trivia_q)]
    st.markdown(f'<div style="font-size:.88rem;color:#AAAACC;margin-bottom:.4rem">{q_text}</div>', unsafe_allow_html=True)
    guess = st.radio("", opts, label_visibility="collapsed", key="trivia")
    correct = opts[hash(q_text) % len(opts)]
    if st.button("Check answer", key="trivia_btn"):
        if guess == correct:
            st.success(f"✅ Correct! It's **{correct}**")
        else:
            st.info(f"Close! The answer is **{correct}** 😄")


