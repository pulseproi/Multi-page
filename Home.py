import streamlit as st

# ── Page config ──────────────────────────────────────────────
st.set_page_config(
    page_title="RENA VALENZUELA | Portfolio",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Root variables ── */
:root {
    --purple:  #6C63FF;
    --cyan:    #00D4FF;
    --pink:    #FF6B9D;
    --bg:      #0F0F1A;
    --card:    #1A1A2E;
    --border:  #2A2A42;
    --text:    #E8E8F0;
    --muted:   #8888AA;
}

/* ── Global resets ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}

.stApp { background: var(--bg); }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--card) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }
[data-testid="stSidebarNav"] a { border-radius: 8px; transition: background .2s; }
[data-testid="stSidebarNav"] a:hover { background: rgba(108,99,255,.2); }

/* ── Cards ── */
.card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color .3s, transform .2s;
}
.card:hover { border-color: var(--purple); transform: translateY(-2px); }

/* ── Headings ── */
.hero-title {
    font-family: 'Space Mono', monospace;
    font-size: clamp(2rem, 5vw, 3.5rem);
    font-weight: 700;
    background: linear-gradient(135deg, var(--purple), var(--cyan));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.15;
    margin: 0;
}
.hero-sub {
    font-size: 1.2rem;
    color: var(--muted);
    margin: .5rem 0 1.5rem;
    font-weight: 300;
}
.section-title {
    font-family: 'Space Mono', monospace;
    font-size: 1.4rem;
    color: var(--cyan);
    border-bottom: 1px solid var(--border);
    padding-bottom: .4rem;
    margin-bottom: 1rem;
}

/* ── Pill badges ── */
.pill {
    display: inline-block;
    background: rgba(108,99,255,.18);
    color: var(--purple);
    border: 1px solid rgba(108,99,255,.35);
    border-radius: 999px;
    padding: .2rem .75rem;
    font-size: .78rem;
    font-weight: 500;
    margin: .2rem .15rem;
}

/* ── Stat blocks ── */
.stat-val {
    font-family: 'Space Mono', monospace;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--purple);
}
.stat-lbl { font-size: .85rem; color: var(--muted); margin-top: -.3rem; }

/* ── Glow divider ── */
.glow-line {
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--purple), var(--cyan), transparent);
    border: none;
    margin: 1.5rem 0;
}

/* ── Buttons (Streamlit override) ── */
.stButton > button {
    background: linear-gradient(135deg, var(--purple), #9B59B6);
    color: #fff;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: .5rem 1.5rem;
    transition: opacity .2s, transform .2s;
}
.stButton > button:hover { opacity: .85; transform: translateY(-1px); }

/* ── Timeline ── */
.timeline-item { padding-left: 1.5rem; border-left: 2px solid var(--border); margin-bottom: 1.2rem; position: relative; }
.timeline-item::before {
    content: '';
    position: absolute;
    left: -6px; top: 6px;
    width: 10px; height: 10px;
    background: var(--purple);
    border-radius: 50%;
}
.timeline-date { font-size: .78rem; color: var(--muted); font-family: 'Space Mono', monospace; }
.timeline-role { font-weight: 600; font-size: 1rem; }
.timeline-org  { color: var(--cyan); font-size: .9rem; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar nav branding ─────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 1.5rem'>
        <div style='font-size:3rem'>❤️</div>
        <div style='font-family:"Space Mono",monospace; font-size:1rem;
                    color:#6C63FF; font-weight:700'>Rena Valenzuela</div>
        <div style='font-size:.78rem; color:#8888AA'>Full-Stack Developer</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<div style='font-size:.75rem;color:#8888AA;padding:.3rem 0'>NAVIGATION</div>", unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────
col_hero, col_avatar = st.columns([3, 1], gap="large")

with col_hero:
    st.markdown('<p class="hero-title">Hi, I\'m RENA VALENZUELA 👋</p>', unsafe_allow_html=True)
    st.markdown('<p class="hero-sub">Full-Stack Developer · AI Enthusiast · Open-Source Advocate</p>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        I build <strong>scalable web applications</strong> and explore the intersection of
        <strong>machine learning</strong> and real-world problem solving.
        Currently working on AI-powered productivity tools and contributing to open-source projects.
    </div>
    """, unsafe_allow_html=True)

    # CTA buttons
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("📂 View Projects", use_container_width=True):
            st.switch_page("pages/2_Projects.py")
    with c2:
        if st.button("📬 Contact Me", use_container_width=True):
            st.switch_page("pages/4_Contact.py")
    with c3:
        if st.button("📄 Download CV", use_container_width=True):
            st.info("CV download would be linked here.")

with col_avatar:
    st.markdown("""
    <div style='text-align:center; padding-top:1rem'>
        <div style='width:140px; height:140px; border-radius:50%;
                    background:linear-gradient(135deg,#6C63FF,#00D4FF);
                    display:flex; align-items:center; justify-content:center;
                    margin:0 auto; font-size:4rem; border:3px solid #2A2A42;'>
            🧑‍💻
        </div>
        <div style='margin-top:.8rem'>
            <span class="pill">🟢 Open to work</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

# ── STATS ────────────────────────────────────────────────────
st.markdown('<p class="section-title">// At a Glance</p>', unsafe_allow_html=True)
s1, s2, s3, s4 = st.columns(4)
stats = [
    ("5+", "Years Experience"),
    ("40+", "Projects Shipped"),
    ("12k+", "GitHub Stars"),
    ("3", "Open Source Libs"),
]
for col, (val, lbl) in zip([s1, s2, s3, s4], stats):
    with col:
        st.markdown(f"""
        <div class="card" style='text-align:center'>
            <div class="stat-val">{val}</div>
            <div class="stat-lbl">{lbl}</div>
        </div>
        """, unsafe_allow_html=True)

# ── SKILLS QUICK VIEW ────────────────────────────────────────
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
st.markdown('<p class="section-title">// Tech Stack</p>', unsafe_allow_html=True)

skill_groups = {
    "Frontend": ["React", "Next.js", "TypeScript", "TailwindCSS", "Svelte"],
    "Backend":  ["Python", "FastAPI", "Node.js", "PostgreSQL", "Redis"],
    "AI / ML":  ["PyTorch", "HuggingFace", "LangChain", "Scikit-learn", "Pandas"],
    "DevOps":   ["Docker", "Kubernetes", "GitHub Actions", "AWS", "Terraform"],
}

cols = st.columns(4)
for col, (group, skills) in zip(cols, skill_groups.items()):
    with col:
        pills_html = "".join(f'<span class="pill">{s}</span>' for s in skills)
        st.markdown(f"""
        <div class="card">
            <div style='font-weight:600; margin-bottom:.5rem; color:#00D4FF'>{group}</div>
            {pills_html}
        </div>
        """, unsafe_allow_html=True)

# ── RECENT ACTIVITY ──────────────────────────────────────────
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
st.markdown('<p class="section-title">// Recent Activity</p>', unsafe_allow_html=True)

activities = [
    ("2 days ago",  "Merged PR #312 into FlowAI — improved streaming latency by 40%"),
    ("1 week ago",  "Published blog post: 'Building RAG pipelines with LangChain & pgvector'"),
    ("2 weeks ago", "Spoke at PyCon Regional 2026 — 'Async Python in Production'"),
    ("1 month ago", "Released v2.0 of streamline-ui (open-source component library)"),
]

for date, desc in activities:
    st.markdown(f"""
    <div class="timeline-item">
        <div class="timeline-date">{date}</div>
        <div style='margin-top:.2rem'>{desc}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ───────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding:2rem 0 1rem; color:#8888AA; font-size:.8rem;
            border-top:1px solid #2A2A42; margin-top:2rem'>
    Built with ❤️ using Streamlit ·© 2026
</div>
""", unsafe_allow_html=True)
