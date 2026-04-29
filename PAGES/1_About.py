import streamlit as st

st.set_page_config(page_title="About | Rena Valenzuela", page_icon="👱‍♀️", layout="wide")

st.image("PAGES/rena valenzuela.jpg", width=200)

# ── Shared CSS (import same styles) ──────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');
:root{--purple:#6C63FF;--cyan:#00D4FF;--pink:#FF6B9D;--bg:#0F0F1A;--card:#1A1A2E;--border:#2A2A42;--text:#E8E8F0;--muted:#8888AA;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--text);}
.stApp{background:var(--bg);}
[data-testid="stSidebar"]{background:var(--card)!important;border-right:1px solid var(--border);}
[data-testid="stSidebar"] *{color:var(--text)!important;}
.card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:1.5rem;margin-bottom:1rem;transition:border-color .3s,transform .2s;}
.card:hover{border-color:var(--purple);transform:translateY(-2px);}
.hero-title{font-family:'Space Mono',monospace;font-size:clamp(1.8rem,4vw,2.8rem);font-weight:700;background:linear-gradient(135deg,var(--purple),var(--cyan));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;line-height:1.2;margin:0;}
.section-title{font-family:'Space Mono',monospace;font-size:1.3rem;color:var(--cyan);border-bottom:1px solid var(--border);padding-bottom:.4rem;margin-bottom:1rem;}
.pill{display:inline-block;background:rgba(108,99,255,.18);color:var(--purple);border:1px solid rgba(108,99,255,.35);border-radius:999px;padding:.2rem .75rem;font-size:.78rem;font-weight:500;margin:.2rem .15rem;}
.glow-line{height:2px;background:linear-gradient(90deg,transparent,var(--purple),var(--cyan),transparent);border:none;margin:1.5rem 0;}
.timeline-item{padding-left:1.5rem;border-left:2px solid var(--border);margin-bottom:1.2rem;position:relative;}
.timeline-item::before{content:'';position:absolute;left:-6px;top:6px;width:10px;height:10px;background:var(--purple);border-radius:50%;}
.timeline-date{font-size:.78rem;color:var(--muted);font-family:'Space Mono',monospace;}
.timeline-role{font-weight:600;font-size:1rem;}
.timeline-org{color:var(--cyan);font-size:.9rem;}
.skill-bar-wrap{margin:.4rem 0 1rem;}
.skill-label{display:flex;justify-content:space-between;font-size:.85rem;margin-bottom:.25rem;}
.skill-bar-bg{background:#2A2A42;border-radius:999px;height:8px;overflow:hidden;}
.skill-bar-fill{height:100%;border-radius:999px;background:linear-gradient(90deg,#6C63FF,#00D4FF);}
</style>
""", unsafe_allow_html=True)

# ── Sidebar branding ──────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:1rem 0 1.5rem'>
        <div style='font-size:3rem'>❤️</div>
        <div style='font-family:"Space Mono",monospace;font-size:1rem;color:#6C63FF;font-weight:700'>Rena Valenzuela</div>
        <div style='font-size:.78rem;color:#8888AA'>Full-Stack Developer</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<div style='font-size:.75rem;color:#8888AA;padding:.3rem 0'>NAVIGATION</div>", unsafe_allow_html=True)

# ── Page header ───────────────────────────────────────────────
st.markdown('<p class="hero-title">About Me</p>', unsafe_allow_html=True)
st.markdown('<p style="color:#8888AA;margin-bottom:1.5rem">Who I am, where I\'ve been, and what drives me.</p>', unsafe_allow_html=True)
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

# ── Bio + photo ───────────────────────────────────────────────
col_bio, col_img = st.columns([2, 1], gap="large")

with col_bio:
    st.markdown('<p class="section-title">// My Story</p>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <p>I'm <strong>Rena Valenzuela</strong>, a full-stack developer based in <strong>Mandaon, Masbate</strong>.
        I hold a B.Sc. in Computer Science from DEBESMSCAT, MANDAON(2020) and have spent the past five years
        building products that people actually enjoy using.</p>
        <p>My journey started with a dusty PHP blog at age 20. Today I architect distributed systems
        that serve millions of requests per day. Along the way I fell in love with Python, open source,
        and the art of writing code that reads like prose.</p>
        <p>Outside of work you'll find me hiking in the mountains, playing jazz piano badly,
        or obsessing over specialty coffee ratios.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='margin-top:.5rem'>
        <span class="pill">📍 MANDAON, MASBATE</span>
        <span class="pill">🎓 DEBESMSCAT, CS 2020</span>
        <span class="pill">🌐 TAGALOG · FILIPINO</span>
        <span class="pill">☕ Coffee Nerd</span>
        <span class="pill">🎵 Jazz Piano</span>
    </div>
    """, unsafe_allow_html=True)

with col_img:
    st.markdown("""
    <div style='text-align:center;padding-top:1.5rem'>
        <div style='width:180px;height:180px;border-radius:50%;
                    background:linear-gradient(135deg,#6C63FF,#FF6B9D);
                    display:flex;align-items:center;justify-content:center;
                    margin:0 auto;font-size:5rem;border:3px solid #2A2A42;'>
            🧑‍💻
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Fun facts card
    st.markdown("""
    <div class="card" style='margin-top:1.5rem;text-align:center'>
        <div style='font-weight:600;color:#00D4FF;margin-bottom:.7rem'>Fun Facts</div>
        <div style='font-size:.85rem;color:#8888AA;line-height:1.8'>
            ☕ 3 coffees/day<br>
            🏃 5k runs weekly<br>
            📚 2 books/month<br>
            🌙 Night owl coder
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

# ── Skills with progress bars ─────────────────────────────────
st.markdown('<p class="section-title">// Skills & Proficiency</p>', unsafe_allow_html=True)

skills_left = [
    ("Python",       95),
    ("React / Next.js", 88),
    ("TypeScript",   82),
    ("PostgreSQL",   80),
    ("Docker / K8s", 75),
]
skills_right = [
    ("Machine Learning", 70),
    ("FastAPI",          85),
    ("AWS / Cloud",      72),
    ("System Design",    78),
    ("CI/CD Pipelines",  80),
]

def skill_bar(name, pct):
    return f"""
    <div class="skill-bar-wrap">
        <div class="skill-label"><span>{name}</span><span style='color:#6C63FF'>{pct}%</span></div>
        <div class="skill-bar-bg"><div class="skill-bar-fill" style='width:{pct}%'></div></div>
    </div>
    """

cl, cr = st.columns(2, gap="large")
with cl:
    st.markdown('<div class="card">' + "".join(skill_bar(n, p) for n, p in skills_left) + "</div>", unsafe_allow_html=True)
with cr:
    st.markdown('<div class="card">' + "".join(skill_bar(n, p) for n, p in skills_right) + "</div>", unsafe_allow_html=True)

# ── Experience timeline ───────────────────────────────────────
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
st.markdown('<p class="section-title">// Work Experience</p>', unsafe_allow_html=True)

experience = [
    ("2024 – Present", "Senior Full-Stack Engineer", "FlowAI · Mandaon",
     "Leading backend architecture for an AI productivity platform (100k+ users). Built streaming inference pipeline, reducing latency by 40%."),
    ("2022 – 2024",    "Software Engineer",          "Nova Labs · Remote",
     "Developed microservices in Python/FastAPI serving 5M+ requests/day. Mentored 3 junior engineers."),
    ("2020 – 2022",    "Junior Developer",           "StartupXYZ · Berkeley",
     "Full-stack feature development on a React/Node.js SaaS platform. Shipped 20+ features across 8 sprints."),
]

for date, role, org, desc in experience:
    st.markdown(f"""
    <div class="timeline-item">
        <div class="timeline-date">{date}</div>
        <div class="timeline-role">{role}</div>
        <div class="timeline-org">{org}</div>
        <div style='font-size:.88rem;color:#8888AA;margin-top:.3rem'>{desc}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Education ─────────────────────────────────────────────────
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
st.markdown('<p class="section-title">// Education & Certifications</p>', unsafe_allow_html=True)

edu_col, cert_col = st.columns(2, gap="large")

with edu_col:
    st.markdown("""
    <div class="card">
        <div style='font-weight:600;font-size:1rem'>🎓 B.Sc. Computer Science</div>
        <div style='color:#00D4FF;font-size:.9rem'>Mandaon · 2016 – 2020</div>
        <div style='font-size:.85rem;color:#8888AA;margin-top:.4rem'>
            Focus: Distributed Systems & AI. GPA 3.8. Dean's List 2018-2020.
        </div>
    </div>
    """, unsafe_allow_html=True)

with cert_col:
    certs = [
        ("☁️", "AWS Solutions Architect – Associate", "2023"),
        ("🐳", "Certified Kubernetes Administrator",  "2022"),
        ("🤖", "DeepLearning.AI MLOps Specialization","2021"),
    ]
    for icon, name, year in certs:
        st.markdown(f"""
        <div class="card" style='padding:1rem 1.2rem;margin-bottom:.6rem;display:flex;align-items:center;gap:.8rem'>
            <span style='font-size:1.4rem'>{icon}</span>
            <div>
                <div style='font-weight:600;font-size:.9rem'>{name}</div>
                <div style='font-size:.78rem;color:#8888AA'>{year}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;padding:2rem 0 1rem;color:#8888AA;font-size:.8rem;
            border-top:1px solid #2A2A42;margin-top:2rem'>
    Built with ❤️ using Streamlit · Rena Valenzuela © 2026
</div>
""", unsafe_allow_html=True)
