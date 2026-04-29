import streamlit as st

st.set_page_config(page_title="Blog | Rena Valenzuela", page_icon="✍️", layout="wide")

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
.pill{display:inline-block;background:rgba(108,99,255,.18);color:var(--purple);border:1px solid rgba(108,99,255,.35);border-radius:999px;padding:.2rem .75rem;font-size:.78rem;font-weight:500;margin:.2rem .15rem;}

/* Featured post */
.post-featured{background:linear-gradient(135deg,#1A1A2E,#0F1930);border:1px solid #6C63FF;border-radius:20px;padding:2rem;margin-bottom:1.5rem;position:relative;overflow:hidden;}
.post-featured::before{content:'FEATURED';position:absolute;top:1rem;right:1rem;background:#6C63FF;color:#fff;font-size:.65rem;font-weight:700;letter-spacing:.1em;padding:.2rem .6rem;border-radius:6px;}

/* Regular post card */
.post-card{background:#1A1A2E;border:1px solid #2A2A42;border-radius:14px;padding:1.4rem;margin-bottom:.8rem;transition:border-color .3s,transform .2s;}
.post-card:hover{border-color:#6C63FF;transform:translateX(4px);}
.post-title{font-weight:700;font-size:1.05rem;line-height:1.3;margin-bottom:.3rem;}
.post-meta{font-size:.78rem;color:#8888AA;margin-bottom:.5rem;}
.post-excerpt{font-size:.87rem;color:#AAAACC;line-height:1.5;}
.reading-time{background:rgba(0,212,255,.1);color:#00D4FF;border-radius:6px;padding:.15rem .5rem;font-size:.72rem;font-weight:600;}
.tag-btn{background:rgba(108,99,255,.15);color:#6C63FF;border:1px solid rgba(108,99,255,.3);border-radius:999px;padding:.18rem .65rem;font-size:.75rem;cursor:pointer;transition:.2s;}
.stButton>button{background:linear-gradient(135deg,#6C63FF,#9B59B6);color:#fff;border:none;border-radius:8px;font-weight:600;padding:.4rem 1.2rem;transition:opacity .2s;}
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

    # Sidebar tags
    st.markdown('<div style="font-size:.8rem;color:#8888AA;margin-bottom:.5rem">TOPICS</div>', unsafe_allow_html=True)
    all_tags = ["All", "Python", "AI/ML", "DevOps", "React", "Career", "Open Source"]
    selected_tag = st.radio("", all_tags, label_visibility="collapsed")

# ── Data ──────────────────────────────────────────────────────
POSTS = [
    {
        "title": "Building RAG Pipelines with LangChain & pgvector",
        "date": "Apr 18, 2026",
        "read_time": "8 min",
        "tags": ["AI/ML", "Python"],
        "excerpt": "A practical guide to building production-grade Retrieval-Augmented Generation systems. We cover chunking strategies, embedding models, and query optimization that actually matters at scale.",
        "featured": True,
        "emoji": "🤖",
    },
    {
        "title": "Async Python in Production: Lessons Learned",
        "date": "Mar 29, 2026",
        "read_time": "12 min",
        "tags": ["Python"],
        "excerpt": "After running asyncio workloads in production for two years, here's what I wish I'd known — from event loop pitfalls to profiling mysterious latency spikes.",
        "featured": False,
        "emoji": "⚡",
    },
    {
        "title": "From Monolith to Microservices: A Gentle Migration",
        "date": "Mar 5, 2026",
        "read_time": "10 min",
        "tags": ["DevOps"],
        "excerpt": "We migrated a 200k-line Django monolith to microservices without downtime. Here's the strangler-fig pattern, seams we cut, and the one decision we regret.",
        "featured": False,
        "emoji": "🏗️",
    },
    {
        "title": "Fine-Tuning LLMs on a Budget with LoRA",
        "date": "Feb 14, 2026",
        "read_time": "15 min",
        "tags": ["AI/ML"],
        "excerpt": "LoRA lets you fine-tune a 7B model on a single A100. Walk through dataset prep, rank selection, and evaluation — then deploy to production in under an hour.",
        "featured": False,
        "emoji": "🧠",
    },
    {
        "title": "React Server Components: The Mental Model That Clicked",
        "date": "Jan 28, 2026",
        "read_time": "7 min",
        "tags": ["React"],
        "excerpt": "RSC confused me for months. This is the one analogy that finally made it click — and why you probably don't need as many client components as you think.",
        "featured": False,
        "emoji": "⚛️",
    },
    {
        "title": "How I Manage Open Source Burnout",
        "date": "Jan 10, 2026",
        "read_time": "5 min",
        "tags": ["Open Source", "Career"],
        "excerpt": "Maintaining popular repos is exhausting. Here's my system for triage, contributor onboarding, and knowing when to say 'not right now' without guilt.",
        "featured": False,
        "emoji": "🌱",
    },
]

# ── Header ────────────────────────────────────────────────────
st.markdown('<p class="hero-title">Blog & Writing</p>', unsafe_allow_html=True)
st.markdown('<p style="color:#8888AA;margin-bottom:1rem">Thoughts on engineering, AI, and the craft of building software.</p>', unsafe_allow_html=True)
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)

# Filter
visible = POSTS if selected_tag == "All" else [p for p in POSTS if selected_tag in p["tags"]]

# Search
search = st.text_input("🔍 Search posts", placeholder="Search by title or topic...")
if search:
    visible = [p for p in visible if search.lower() in p["title"].lower() or search.lower() in p["excerpt"].lower()]

st.markdown(f'<p style="color:#8888AA;font-size:.85rem;margin:.3rem 0 1.2rem">{len(visible)} post{"s" if len(visible) != 1 else ""} found</p>', unsafe_allow_html=True)

# ── Featured post ─────────────────────────────────────────────
featured = next((p for p in visible if p.get("featured")), None)
if featured:
    tags_html = " ".join(f'<span class="pill">{t}</span>' for t in featured["tags"])
    st.markdown(f"""
    <div class="post-featured">
        <div style='font-size:2.5rem;margin-bottom:.5rem'>{featured['emoji']}</div>
        <div style='font-size:1.4rem;font-weight:700;margin-bottom:.4rem'>{featured['title']}</div>
        <div style='font-size:.82rem;color:#8888AA;margin-bottom:.6rem'>
            📅 {featured['date']} &nbsp;·&nbsp; <span class='reading-time'>⏱ {featured['read_time']} read</span>
        </div>
        <div style='font-size:.92rem;color:#AAAACC;line-height:1.6;margin-bottom:.8rem'>{featured['excerpt']}</div>
        {tags_html}
    </div>
    """, unsafe_allow_html=True)

# ── Post list ─────────────────────────────────────────────────
st.markdown('<p class="section-title">// All Posts</p>', unsafe_allow_html=True)

non_featured = [p for p in visible if not p.get("featured")]

if not visible:
    st.markdown('<div style="text-align:center;padding:2rem;color:#8888AA">No posts match your search.</div>', unsafe_allow_html=True)

for post in non_featured:
    tags_html = " ".join(f'<span class="pill" style="font-size:.72rem">{t}</span>' for t in post["tags"])
    st.markdown(f"""
    <div class="post-card">
        <div style='display:flex;gap:1rem;align-items:flex-start'>
            <div style='font-size:2rem;flex-shrink:0'>{post['emoji']}</div>
            <div style='flex:1'>
                <div class='post-title'>{post['title']}</div>
                <div class='post-meta'>📅 {post['date']} &nbsp;·&nbsp; <span class='reading-time'>⏱ {post['read_time']} read</span></div>
                <div class='post-excerpt'>{post['excerpt']}</div>
                <div style='margin-top:.6rem'>{tags_html}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Newsletter signup ─────────────────────────────────────────
st.markdown('<hr class="glow-line">', unsafe_allow_html=True)
st.markdown('<p class="section-title">// Newsletter</p>', unsafe_allow_html=True)

st.markdown(f"""
<div style='background:linear-gradient(135deg,#1A1A2E,#0F1930);border:1px solid #2A2A42;
            border-radius:16px;padding:1.8rem;text-align:center;margin-bottom:1rem'>
    <div style='font-size:1.8rem;margin-bottom:.5rem'>📬</div>
    <div style='font-weight:700;font-size:1.1rem;margin-bottom:.3rem'>New posts in your inbox</div>
    <div style='font-size:.88rem;color:#8888AA;margin-bottom:1.2rem'>
        One email per week — no spam, unsubscribe anytime.
    </div>
</div>
""", unsafe_allow_html=True)

ncol1, ncol2 = st.columns([3, 1])
with ncol1:
    email = st.text_input("Email address", placeholder="you@example.com", label_visibility="collapsed")
with ncol2:
    if st.button("Subscribe ✉️", use_container_width=True):
        if email and "@" in email:
            st.success(f"Thanks! {email} is now subscribed. 🎉")
        else:
            st.error("Please enter a valid email address.")


