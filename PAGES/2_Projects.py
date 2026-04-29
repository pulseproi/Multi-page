import streamlit as st

st.set_page_config(page_title="Projects | Rena Valenzuela", page_icon="📂", layout="wide")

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
.pill{display:inline-block;background:rgba(108,99,255,.18);color:var(--purple);border:1px solid rgba(108,99,255,.35);border-radius:999px;padding:.2rem .75rem;font-size:.78rem;font-weight:500;margin:.2rem .15rem;}
.glow-line{height:2px;background:linear-gradient(90deg,transparent,var(--purple),var(--cyan),transparent);border:none;margin:1.5rem 0;}
.proj-card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:1.4rem;height:100%;transition:border-color .3s,transform .2s;margin-bottom:1rem;}
.proj-card:hover{border-color:var(--purple);transform:translateY(-3px);}
.proj-title{font-weight:700;font-size:1.05rem;margin-bottom:.3rem;}
.proj-desc{font-size:.87rem;color:#8888AA;margin-bottom:.8rem;line-height:1.5;}
.badge{display:inline-block;border-radius:6px;padding:.15rem .55rem;font-size:.72rem;font-weight:600;margin:.15rem;}
.badge-ai{background:rgba(108,99,255,.2);color:#6C63FF;}
.badge-web{background:rgba(0,212,255,.15);color:#00D4FF;}
.badge-tool{background:rgba(255,107,157,.15);color:#FF6B9D;}
.badge-oss{background:rgba(52,211,153,.15);color:#34D399;}
.stars{color:#F59E0B;font-size:.85rem;}
.stButton>button{background:linear-gradient(135deg,#6C63FF,#9B59B6);color:#fff;border:none;border-radius:8px;font-weight:600;padding:.4rem 1.2rem;transition:opacity .2s,transform .2s;font-size:.85rem;}
.stButton>button:hover{opacity:.85;transform:translateY(-1px);}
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

# ── Data ──────────────────────────────────────────────────────
PROJECTS = [
    {
        "name": "FlowAI Studio",
        "emoji": "🤖",
        "desc": "A visual drag-and-drop AI workflow builder. Chain LLM calls, tools, and data transformations without writing code.",
        "tags": ["AI", "React", "Python", "LangChain"],
        "category": "AI / ML",
        "stars": 3200,
        "status": "Active",
        "demo": "https://flowai.demo",
        "github": "https://github.com/Rena Valenzuela/flowai",
    },
    {
        "name": "StreamlineUI",
        "emoji": "🎨",
        "desc": "Open-source React component library with 60+ accessible, dark-mode-ready UI components for modern web apps.",
        "tags": ["React", "TypeScript", "Storybook", "Open Source"],
        "category": "Open Source",
        "stars": 4800,
        "status": "Active",
        "demo": "https://streamlineui.dev",
        "github": "https://github.com/Rena Valenzuela/streamlineui",
    },
    {
        "name": "PgVector Explorer",
        "emoji": "🔍",
        "desc": "Web UI for visualizing and querying PostgreSQL vector embeddings. Supports similarity search, clustering, and 2D/3D projections.",
        "tags": ["Python", "FastAPI", "PostgreSQL", "D3.js"],
        "category": "Developer Tools",
        "stars": 1100,
        "status": "Active",
        "demo": "",
        "github": "https://github.com/Rena Valenzuela/pgvector-explorer",
    },
    {
        "name": "BudgetBuddy",
        "emoji": "💰",
        "desc": "Personal finance tracker with AI-categorized transactions, smart budgeting insights, and a clean mobile-first PWA interface.",
        "tags": ["Next.js", "Prisma", "OpenAI", "PWA"],
        "category": "Web App",
        "stars": 620,
        "status": "Maintained",
        "demo": "https://budgetbuddy.app",
        "github": "https://github.com/Rena Valenzuela/budgetbuddy",
    },
    {
        "name": "DocuChat",
        "emoji": "📄",
        "desc": "Upload any PDF or doc and chat with it using RAG. Built with LangChain, pgvector, and a slick Streamlit frontend.",
        "tags": ["Python", "Streamlit", "LangChain", "RAG"],
        "category": "AI / ML",
        "stars": 890,
        "status": "Active",
        "demo": "https://docuchat.demo",
        "github": "https://github.com/Rena Valenzuela/docuchat",
    },
    {
        "name": "K8s Cost Radar",
        "emoji": "📊",
        "desc": "Kubernetes cost visibility tool that breaks down spend per namespace, deployment, and team using Prometheus metrics.",
        "tags": ["Go", "Prometheus", "Kubernetes", "Grafana"],
        "category": "Developer Tools",
        "stars": 730,
        "status": "Active",
        "demo": "",
        "github": "https://github.com/Rena Valenzuela/k8s-cost-radar",
    },
]

# ── Header ────────────────────────────────────────────────────
st.markdown('<p class="hero-title">My Projects</p>', unsafe_allow_html=True)
st.markdown('<p style="color:#8888AA;margin-bottom:1rem">Things I\'ve built, shipped, and open-sourced.</p>', unsafe_allow_html=True)
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

# ── Filters ───────────────────────────────────────────────────
st.markdown('<p class="section-title">// Filter & Search</p>', unsafe_allow_html=True)

fcol1, fcol2, fcol3 = st.columns([2, 2, 1])
with fcol1:
    search = st.text_input("🔍 Search projects", placeholder="e.g. React, AI, Kubernetes...")
with fcol2:
    categories = ["All"] + sorted(set(p["category"] for p in PROJECTS))
    cat_filter = st.selectbox("Category", categories)
with fcol3:
    sort_by = st.selectbox("Sort by", ["⭐ Stars", "Name"])

# Apply filters
filtered = PROJECTS
if search:
    q = search.lower()
    filtered = [p for p in filtered if q in p["name"].lower() or q in p["desc"].lower()
                or any(q in t.lower() for t in p["tags"])]
if cat_filter != "All":
    filtered = [p for p in filtered if p["category"] == cat_filter]
if sort_by == "⭐ Stars":
    filtered = sorted(filtered, key=lambda x: x["stars"], reverse=True)
else:
    filtered = sorted(filtered, key=lambda x: x["name"])

st.markdown(f'<p style="color:#8888AA;font-size:.85rem;margin:.5rem 0 1rem">Showing {len(filtered)} of {len(PROJECTS)} projects</p>', unsafe_allow_html=True)

# ── Project grid ──────────────────────────────────────────────
TAG_COLORS = {
    "AI": "badge-ai", "LangChain": "badge-ai", "OpenAI": "badge-ai", "RAG": "badge-ai",
    "React": "badge-web", "Next.js": "badge-web", "TypeScript": "badge-web",
    "Python": "badge-tool", "FastAPI": "badge-tool", "Go": "badge-tool",
    "Open Source": "badge-oss", "Kubernetes": "badge-oss",
}

def tag_badge(t):
    cls = TAG_COLORS.get(t, "badge-web")
    return f'<span class="badge {cls}">{t}</span>'

def star_fmt(n):
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)

def status_dot(s):
    color = "#34D399" if s == "Active" else "#F59E0B"
    return f'<span style="color:{color};font-size:.75rem">● {s}</span>'

if not filtered:
    st.markdown('<div style="text-align:center;padding:3rem;color:#8888AA">No projects match your search.</div>', unsafe_allow_html=True)
else:
    cols = st.columns(3, gap="medium")
    for i, proj in enumerate(filtered):
        with cols[i % 3]:
            badges = "".join(tag_badge(t) for t in proj["tags"])
            st.markdown(f"""
            <div class="proj-card">
                <div style='display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:.4rem'>
                    <div style='font-size:1.8rem'>{proj['emoji']}</div>
                    <div>{status_dot(proj['status'])}</div>
                </div>
                <div class="proj-title">{proj['name']}</div>
                <div class="proj-desc">{proj['desc']}</div>
                <div style='margin-bottom:.8rem'>{badges}</div>
                <div style='display:flex;justify-content:space-between;align-items:center'>
                    <div class='stars'>⭐ {star_fmt(proj['stars'])}</div>
                    <div style='font-size:.78rem;color:#8888AA'>{proj['category']}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ── GitHub stats banner ───────────────────────────────────────
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
st.markdown('<p class="section-title">// GitHub Overview</p>', unsafe_allow_html=True)

g1, g2, g3, g4 = st.columns(4)
gh_stats = [("12.3k", "Total Stars"), ("847", "Forks"), ("340", "Followers"), ("40+", "Repos")]
for col, (val, lbl) in zip([g1, g2, g3, g4], gh_stats):
    with col:
        st.markdown(f"""
        <div style='background:#1A1A2E;border:1px solid #2A2A42;border-radius:12px;padding:1.2rem;text-align:center'>
            <div style='font-family:"Space Mono",monospace;font-size:1.8rem;font-weight:700;color:#6C63FF'>{val}</div>
            <div style='font-size:.82rem;color:#8888AA'>{lbl}</div>
        </div>
        """, unsafe_allow_html=True)

