import streamlit as st
import random

st.set_page_config(page_title="Skills Dashboard | Rena Valenzuela", page_icon="📊", layout="wide")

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
.metric-card{background:linear-gradient(135deg,#1A1A2E,#0F1930);border:1px solid #2A2A42;border-radius:14px;padding:1.2rem;text-align:center;}
.metric-val{font-family:'Space Mono',monospace;font-size:2rem;font-weight:700;color:#6C63FF;}
.metric-lbl{font-size:.82rem;color:#8888AA;}
.heat-cell{display:inline-block;width:12px;height:12px;border-radius:2px;margin:1px;}
.skill-bar-bg{background:#2A2A42;border-radius:999px;height:10px;overflow:hidden;margin-bottom:.2rem;}
.skill-bar-fill{height:100%;border-radius:999px;}
.stButton>button{background:linear-gradient(135deg,#6C63FF,#9B59B6);color:#fff;border:none;border-radius:8px;font-weight:600;padding:.45rem 1.2rem;transition:opacity .2s;}
.stButton>button:hover{opacity:.85;}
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

    st.markdown('<div style="font-size:.8rem;color:#8888AA;margin-bottom:.5rem">DASHBOARD</div>', unsafe_allow_html=True)
    view = st.radio("", ["Skills Overview", "GitHub Heatmap", "Tech Quiz"], label_visibility="collapsed")

# ── Header ────────────────────────────────────────────────────
st.markdown('<p class="hero-title">Skills Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p style="color:#8888AA;margin-bottom:1rem">Interactive overview of my technical skills and coding activity.</p>', unsafe_allow_html=True)
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

# ════════════════════════════════════════════════
if view == "Skills Overview":
# ════════════════════════════════════════════════

    # Summary metrics
    m1, m2, m3, m4 = st.columns(4)
    for col, (val, lbl) in zip([m1, m2, m3, m4], [
        ("12", "Languages Known"), ("30+", "Frameworks Used"),
        ("5 yrs", "Experience"), ("3", "Specialisations")
    ]):
        with col:
            st.markdown(f'<div class="metric-card"><div class="metric-val">{val}</div><div class="metric-lbl">{lbl}</div></div>', unsafe_allow_html=True)

    st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">// Skill Breakdown</p>', unsafe_allow_html=True)

    skill_data = {
        "Languages": [
            ("Python",     95, "#6C63FF"),
            ("TypeScript", 82, "#00D4FF"),
            ("JavaScript", 80, "#F59E0B"),
            ("Go",         55, "#34D399"),
            ("SQL",        88, "#FF6B9D"),
            ("Bash",       72, "#8B5CF6"),
        ],
        "Frameworks / Libraries": [
            ("React / Next.js", 88, "#00D4FF"),
            ("FastAPI",         85, "#6C63FF"),
            ("LangChain",       78, "#FF6B9D"),
            ("PyTorch",         65, "#F59E0B"),
            ("TailwindCSS",     82, "#34D399"),
            ("Streamlit",       90, "#8B5CF6"),
        ],
        "Infrastructure": [
            ("Docker",         80, "#00D4FF"),
            ("Kubernetes",     68, "#6C63FF"),
            ("AWS",            72, "#F59E0B"),
            ("Terraform",      60, "#34D399"),
            ("GitHub Actions", 85, "#FF6B9D"),
        ],
    }

    tab1, tab2, tab3 = st.tabs(["🐍 Languages", "⚙️ Frameworks", "☁️ Infrastructure"])

    for tab, (cat, skills) in zip([tab1, tab2, tab3], skill_data.items()):
        with tab:
            for name, pct, color in skills:
                st.markdown(f"""
                <div style='margin-bottom:.9rem'>
                    <div style='display:flex;justify-content:space-between;font-size:.88rem;margin-bottom:.3rem'>
                        <span>{name}</span>
                        <span style='color:{color};font-weight:600'>{pct}%</span>
                    </div>
                    <div class='skill-bar-bg'>
                        <div class='skill-bar-fill' style='width:{pct}%;background:{color}'></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # Soft skills
    st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">// Soft Skills</p>', unsafe_allow_html=True)

    soft = {
        "Technical Writing": 4,
        "Team Leadership": 4,
        "System Design": 5,
        "Code Review": 5,
        "Mentoring": 4,
        "Agile / Scrum": 4,
        "Public Speaking": 3,
        "UX Thinking": 4,
    }

    cols = st.columns(4)
    for i, (skill, rating) in enumerate(soft.items()):
        stars = "★" * rating + "☆" * (5 - rating)
        with cols[i % 4]:
            st.markdown(f"""
            <div class="card" style='text-align:center;padding:1rem'>
                <div style='font-weight:600;font-size:.88rem;margin-bottom:.3rem'>{skill}</div>
                <div style='color:#F59E0B;font-size:1rem'>{stars}</div>
            </div>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════════
elif view == "GitHub Heatmap":
# ════════════════════════════════════════════════

    st.markdown('<p class="section-title">// Contribution Heatmap (Simulated)</p>', unsafe_allow_html=True)
    st.markdown('<p style="color:#8888AA;font-size:.85rem;margin-bottom:1rem">Visual representation of coding activity over the past year.</p>', unsafe_allow_html=True)

    # Simulated heatmap
    random.seed(42)
    weeks = 52
    days = 7
    data = [[random.choices([0,0,0,1,2,3,4], weights=[40,15,15,10,10,7,3])[0] for _ in range(days)] for _ in range(weeks)]

    colors = {0: "#161b22", 1: "#0e4429", 2: "#006d32", 3: "#26a641", 4: "#39d353"}
    month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec","Jan"]

    # Month label row
    month_html = '<div style="display:flex;gap:0;margin-left:20px;margin-bottom:4px">'
    for i, m in enumerate(month_labels):
        month_html += f'<div style="width:{(weeks//12)*14}px;font-size:.65rem;color:#8888AA">{m}</div>'
    month_html += '</div>'
    st.markdown(month_html, unsafe_allow_html=True)

    day_labels = ["Mon","","Wed","","Fri","","Sun"]
    grid_html = '<div style="display:flex;gap:4px">'
    grid_html += '<div style="display:flex;flex-direction:column;gap:2px;margin-right:4px">'
    for lbl in day_labels:
        grid_html += f'<div style="height:12px;font-size:.6rem;color:#8888AA;line-height:12px">{lbl}</div>'
    grid_html += '</div>'

    for week in data:
        grid_html += '<div style="display:flex;flex-direction:column;gap:2px">'
        for val in week:
            c = colors[val]
            tip = f"{val} contribution{'s' if val != 1 else ''}"
            grid_html += f'<div class="heat-cell" style="background:{c}" title="{tip}"></div>'
        grid_html += '</div>'
    grid_html += '</div>'

    st.markdown(f'<div class="card" style="overflow-x:auto">{grid_html}</div>', unsafe_allow_html=True)

    # Legend
    st.markdown("""
    <div style='display:flex;align-items:center;gap:.5rem;font-size:.75rem;color:#8888AA;margin-top:.3rem'>
        Less
        <div style='width:12px;height:12px;background:#161b22;border-radius:2px'></div>
        <div style='width:12px;height:12px;background:#0e4429;border-radius:2px'></div>
        <div style='width:12px;height:12px;background:#006d32;border-radius:2px'></div>
        <div style='width:12px;height:12px;background:#26a641;border-radius:2px'></div>
        <div style='width:12px;height:12px;background:#39d353;border-radius:2px'></div>
        More
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">// Language Usage (Past Year)</p>', unsafe_allow_html=True)

    langs = [("Python", 42, "#6C63FF"), ("TypeScript", 28, "#00D4FF"), ("Go", 12, "#34D399"),
             ("Shell", 10, "#F59E0B"), ("Other", 8, "#8888AA")]
    for name, pct, color in langs:
        st.markdown(f"""
        <div style='margin-bottom:.7rem'>
            <div style='display:flex;justify-content:space-between;font-size:.88rem;margin-bottom:.25rem'>
                <span style='display:flex;align-items:center;gap:.5rem'>
                    <span style='width:10px;height:10px;background:{color};border-radius:50%;display:inline-block'></span>
                    {name}
                </span>
                <span style='color:{color}'>{pct}%</span>
            </div>
            <div class='skill-bar-bg'>
                <div class='skill-bar-fill' style='width:{pct}%;background:{color}'></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ════════════════════════════════════════════════
elif view == "Tech Quiz":
# ════════════════════════════════════════════════

    st.markdown('<p class="section-title">// Tech Knowledge Quiz</p>', unsafe_allow_html=True)
    st.markdown('<p style="color:#8888AA;font-size:.88rem;margin-bottom:1.2rem">Test your knowledge! 5 questions on web dev & AI.</p>', unsafe_allow_html=True)

    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0
    if "quiz_done" not in st.session_state:
        st.session_state.quiz_done = False
    if "answers" not in st.session_state:
        st.session_state.answers = {}

    questions = [
        {
            "q": "What does RAG stand for in AI?",
            "opts": ["Rapid API Gateway", "Retrieval-Augmented Generation", "Random Attention Graph", "Recurrent Activation Gate"],
            "ans": "Retrieval-Augmented Generation",
        },
        {
            "q": "Which Python keyword is used to define an async function?",
            "opts": ["async", "await", "def async", "coroutine"],
            "ans": "async",
        },
        {
            "q": "What is the default port for a PostgreSQL database?",
            "opts": ["3306", "5432", "6379", "27017"],
            "ans": "5432",
        },
        {
            "q": "In React, which hook manages component state?",
            "opts": ["useEffect", "useContext", "useState", "useReducer"],
            "ans": "useState",
        },
        {
            "q": "What does 'K8s' stand for?",
            "opts": ["Kafka 8 systems", "Kubernetes", "K-8 server", "Key 8 store"],
            "ans": "Kubernetes",
        },
    ]

    if not st.session_state.quiz_done:
        for i, qdata in enumerate(questions):
            key = f"q{i}"
            st.markdown(f'<div class="card"><div style="font-weight:600;margin-bottom:.6rem">{i+1}. {qdata["q"]}</div>', unsafe_allow_html=True)
            st.session_state.answers[key] = st.radio("", qdata["opts"], key=key, label_visibility="collapsed")
            st.markdown('</div>', unsafe_allow_html=True)

        if st.button("🎯 Submit Quiz", use_container_width=True):
            score = 0
            for i, qdata in enumerate(questions):
                if st.session_state.answers.get(f"q{i}") == qdata["ans"]:
                    score += 1
            st.session_state.quiz_score = score
            st.session_state.quiz_done = True
            st.rerun()
    else:
        score = st.session_state.quiz_score
        pct = int(score / len(questions) * 100)
        emoji = "🏆" if score == 5 else "🎉" if score >= 3 else "📚"

        st.markdown(f"""
        <div class="card" style='text-align:center;border-color:#6C63FF;padding:2.5rem'>
            <div style='font-size:3rem'>{emoji}</div>
            <div style='font-family:"Space Mono",monospace;font-size:2.5rem;font-weight:700;color:#6C63FF;margin:.3rem 0'>
                {score}/{len(questions)}
            </div>
            <div style='font-size:1.1rem;color:#E8E8F0'>{pct}% — {'Perfect score! 🎯' if score==5 else 'Great job!' if score>=3 else 'Keep studying!'}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div style="margin-top:1rem">', unsafe_allow_html=True)
        for i, qdata in enumerate(questions):
            user_ans = st.session_state.answers.get(f"q{i}", "")
            correct = user_ans == qdata["ans"]
            icon = "✅" if correct else "❌"
            color = "#34D399" if correct else "#FF6B9D"
            st.markdown(f"""
            <div class="card" style='border-color:{color};padding:1rem;margin-bottom:.5rem'>
                <div style='font-size:.88rem;font-weight:600'>{icon} {qdata["q"]}</div>
                <div style='font-size:.82rem;color:#8888AA;margin-top:.2rem'>
                    Your answer: <span style='color:{color}'>{user_ans}</span>
                    {"" if correct else f" · Correct: <span style='color:#34D399'>{qdata['ans']}</span>"}
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        if st.button("🔄 Try Again"):
            st.session_state.quiz_done = False
            st.session_state.answers = {}
            st.session_state.quiz_score = 0
            st.rerun()


