import html
import base64
from pathlib import Path
from urllib.parse import urlparse

import streamlit as st


st.set_page_config(
    page_title="My Profile",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #17231d;
        --muted: #64736a;
        --green: #2f6349;
        --mint: #e8f0e9;
        --paper: #f7f8f5;
        --line: #e3e8e1;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 86% 2%, rgba(216, 231, 214, .55), transparent 30rem),
            var(--paper);
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }
    h1, h2, h3, p, a, span, div { font-family: 'DM Sans', sans-serif; }
    h1, h2, h3 { color: var(--ink); }
    [data-testid="stSidebar"] {
        background: #f0f3ee;
        border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 { font-family: 'Manrope', sans-serif; }
    .block-container { max-width: 1080px; padding-top: 2rem; padding-bottom: 3rem; }
    .eyebrow {
        color: var(--green);
        font-size: .75rem;
        font-weight: 700;
        letter-spacing: .16em;
        text-transform: uppercase;
        margin-bottom: .7rem;
    }
    .hero {
        background: linear-gradient(120deg, #edf3ec 0%, #f8f8f4 65%, #f3eee2 100%);
        border: 1px solid #e1e8df;
        border-radius: 28px;
        padding: clamp(1.5rem, 5vw, 3.5rem);
        margin: .5rem 0 3rem;
        position: relative;
        overflow: hidden;
    }
    .hero:after {
        content: '';
        width: 230px;
        height: 230px;
        border: 1px solid rgba(47, 99, 73, .13);
        border-radius: 50%;
        position: absolute;
        right: -72px;
        top: -110px;
        box-shadow: 0 0 0 28px rgba(47, 99, 73, .035), 0 0 0 58px rgba(47, 99, 73, .025);
        pointer-events: none;
    }
    .hero-top {
        display: flex;
        align-items: center;
        gap: 1.5rem;
        position: relative;
        z-index: 1;
    }
    .avatar {
        width: 88px;
        height: 88px;
        min-width: 88px;
        border-radius: 26px;
        overflow: hidden;
        background: var(--green);
        color: white;
        font-family: 'Manrope', sans-serif;
        font-size: 1.8rem;
        font-weight: 800;
        letter-spacing: -.06em;
        box-shadow: 0 12px 28px rgba(47, 99, 73, .2);
    }
    .avatar img {
        width: 100%;
        height: 100%;
        display: block;
        object-fit: cover;
        object-position: 50% 28%;
    }
    .heritage {
        max-width: 88px;
        margin-top: .65rem;
        color: var(--green);
        font-size: .72rem;
        font-weight: 800;
        line-height: 1.35;
        text-align: center;
        letter-spacing: .02em;
    }
    .hero h1 {
        font-family: 'Manrope', sans-serif;
        font-size: clamp(2.2rem, 6vw, 4rem);
        line-height: 1.05;
        letter-spacing: -.065em;
        margin: 0;
    }
    .hero .role { color: var(--green); font-size: 1.05rem; font-weight: 600; margin: .55rem 0 0; }
    .hero .bio {
        color: #53635a;
        font-size: 1.08rem;
        line-height: 1.8;
        max-width: 690px;
        margin: 1.7rem 0 1.4rem;
        position: relative;
        z-index: 1;
    }
    .meta-row, .social-row { display: flex; flex-wrap: wrap; align-items: center; gap: .65rem; position: relative; z-index: 1; }
    .meta-pill {
        display: inline-flex;
        border-radius: 999px;
        background: rgba(255,255,255,.72);
        border: 1px solid #e1e8df;
        color: #506056;
        padding: .48rem .85rem;
        font-size: .84rem;
    }
    .social-row { margin-top: 1.35rem; gap: 1.2rem; }
    .social-row a {
        color: var(--green);
        font-size: .9rem;
        font-weight: 700;
        text-decoration: none;
    }
    .social-row a:hover { text-decoration: underline; }
    .section-heading { margin: 2.8rem 0 1rem; }
    .section-heading h2 {
        font-family: 'Manrope', sans-serif;
        font-size: 1.75rem;
        letter-spacing: -.045em;
        margin: 0;
    }
    .section-heading p { color: var(--muted); margin: .35rem 0 0; }
    .project-card {
        height: 100%;
        min-height: 200px;
        border: 1px solid var(--line);
        border-radius: 20px;
        background: rgba(255,255,255,.76);
        padding: 1.35rem;
        transition: transform .18s ease, box-shadow .18s ease;
    }
    .project-card:hover { transform: translateY(-3px); box-shadow: 0 14px 34px rgba(34, 55, 39, .08); }
    .project-number { color: #819187; font-size: .75rem; font-weight: 700; letter-spacing: .12em; }
    .project-card h3 {
        font-family: 'Manrope', sans-serif;
        font-size: 1.15rem;
        letter-spacing: -.025em;
        margin: .8rem 0 .45rem;
    }
    .project-card p { color: var(--muted); font-size: .93rem; line-height: 1.65; margin: 0; }
    .project-card a { color: var(--green); font-weight: 700; font-size: .88rem; text-decoration: none; display: inline-block; margin-top: 1rem; }
    .skill-list { display: flex; flex-wrap: wrap; gap: .6rem; }
    .skill {
        display: inline-block;
        padding: .58rem .9rem;
        background: var(--mint);
        border: 1px solid #dce8dd;
        border-radius: 999px;
        color: #315d43;
        font-size: .88rem;
        font-weight: 600;
    }
    .travel-card {
        border: 1px solid var(--line);
        border-radius: 20px;
        background: rgba(255,255,255,.76);
        padding: 1.35rem;
    }
    .travel-list {
        margin: 0;
        padding-left: 1.25rem;
        columns: 2;
        column-gap: 2rem;
    }
    .travel-place {
        color: #5a604f;
        font-size: .88rem;
        font-weight: 600;
        margin: .28rem 0;
    }
    .love-list {
        margin: 0;
        padding-left: 1.25rem;
        columns: 2;
        column-gap: 2rem;
    }
    .love-item {
        color: #5a604f;
        font-size: .88rem;
        font-weight: 600;
        margin: .28rem 0;
    }
    @media (max-width: 600px) {
        .travel-list { columns: 1; }
        .love-list { columns: 1; }
    }
    .footer {
        border-top: 1px solid var(--line);
        color: var(--muted);
        font-size: .85rem;
        margin-top: 4rem;
        padding-top: 1.4rem;
        text-align: center;
    }
    @media (max-width: 600px) {
        .hero-top { align-items: flex-start; flex-direction: column; gap: 1rem; }
        .avatar { width: 68px; height: 68px; min-width: 68px; border-radius: 20px; font-size: 1.4rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def safe_link(value):
    value = value.strip()
    parsed = urlparse(value)
    if parsed.scheme in {"https", "http"} and parsed.netloc:
        return value
    return ""


def escaped(value):
    return html.escape(value.strip(), quote=True)


with st.sidebar:
    st.markdown("## ✦ Profile editor")
    st.caption("Make it yours. Your changes update the page instantly.")
    name = st.text_input("Name", "Dhyl Magada")
    role = st.text_input("Headline", "Developer & lifelong learner")
    location = st.text_input("Location", "Your city, country")
    email = st.text_input("Email", "hello@example.com")
    bio = st.text_area(
        "About you",
        "I enjoy turning ideas into useful, well-crafted digital experiences. "
        "I'm always curious, always learning, and happiest when I'm building something meaningful.",
        height=130,
    )
    skills_input = st.text_input(
        "Skills (comma separated)",
        "Python, Streamlit, UI Design, Problem Solving",
    )
    travelled_places_input = st.text_input(
        "Travelled places (comma separated)",
        "Japan, Korea, Singapore, Australia, Thailand",
        placeholder="Philippines, Japan, Singapore",
    )
    loves_input = st.text_input(
        "What I love (comma separated)",
        "Socializing, Vlogging, Cycling, Running, Travelling, Vlogging, Editing, Cinematography",
        placeholder="Socializing, Vlogging, Cycling",
    )

    st.markdown("### Profile picture")
    uploaded_avatar = st.file_uploader(
        "Upload a profile picture",
        type=["png", "jpg", "jpeg", "webp"],
        label_visibility="collapsed",
    )

    st.markdown("### Social links")
    github = st.text_input("GitHub URL", placeholder="https://github.com/username")
    linkedin = st.text_input("LinkedIn URL", placeholder="https://linkedin.com/in/username")

    st.markdown("### Featured projects")
    projects = []
    for index in range(1, 4):
        with st.expander(f"Project {index}", expanded=(index == 1)):
            project_name = st.text_input(
                "Project name",
                "A little project" if index == 1 else "",
                key=f"project_name_{index}",
                placeholder="Give it a name",
            )
            project_description = st.text_area(
                "Short description",
                "A place to share something you made and why it matters."
                if index == 1
                else "",
                key=f"project_description_{index}",
                height=80,
                placeholder="What did you build?",
            )
            project_url = st.text_input(
                "Project URL",
                key=f"project_url_{index}",
                placeholder="https://...",
            )
            if project_name.strip():
                projects.append((project_name, project_description, project_url))


initials = "".join(part[0] for part in name.split()[:2] if part) or "?"
skill_list = [skill.strip() for skill in skills_input.split(",") if skill.strip()]
travelled_places = [
    place.strip()
    for place in travelled_places_input.split(",")
    if place.strip()
]
loves = [love.strip() for love in loves_input.split(",") if love.strip()]
social_links = [
    (label, safe_link(url))
    for label, url in (("GitHub ↗", github), ("LinkedIn ↗", linkedin))
    if safe_link(url)
]
contact_email = email.strip()
email_is_valid = "@" in contact_email and "." in contact_email.rsplit("@", 1)[-1]

if uploaded_avatar is not None:
    avatar_bytes = uploaded_avatar.getvalue()
    avatar_mime = uploaded_avatar.type or "image/jpeg"
else:
    avatar_bytes = (Path(__file__).parent / "dhylan.jpg").read_bytes()
    avatar_mime = "image/jpeg"

avatar_src = (
    f"data:{avatar_mime};base64,"
    f"{base64.b64encode(avatar_bytes).decode('ascii')}"
)

st.markdown(
    f"""
    <div class="eyebrow">A little introduction</div>
    <section class="hero">
      <div class="hero-top">
        <div>
          <div class="avatar">
            <img src="{avatar_src}" alt="{escaped(name or 'Your profile picture')}" />
          </div>
          <div class="heritage">HALF PINOY HALF JAPANESE = JAPANOY</div>
        </div>
        <div>
          <h1>{escaped(name or "Your Name")}</h1>
          <p class="role">{escaped(role or "Add a headline in the profile editor")}</p>
        </div>
      </div>
      <p class="bio">{escaped(bio or "Add a few words about yourself in the profile editor.")}</p>
      <div class="meta-row">
        <span class="meta-pill">⌖ &nbsp;{escaped(location or "Add your location")}</span>
        {f'<a class="meta-pill" href="mailto:{escaped(contact_email)}">✉ &nbsp;{escaped(contact_email)}</a>' if email_is_valid else ""}
      </div>
      <div class="social-row">
        {''.join(f'<a href="{escaped(url)}" target="_blank" rel="noopener noreferrer">{escaped(label)}</a>' for label, url in social_links)}
      </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-heading">
      <h2>Selected work</h2>
      <p>A few things I've been making.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if projects:
    columns = st.columns(len(projects), gap="medium")
    for index, (project_name, project_description, project_url) in enumerate(projects):
        project_link = safe_link(project_url)
        link_markup = (
            f'<a href="{escaped(project_link)}" target="_blank" rel="noopener noreferrer">Explore project ↗</a>'
            if project_link
            else ""
        )
        with columns[index]:
            st.markdown(
                f"""
                <article class="project-card">
                  <span class="project-number">0{index + 1} / PROJECT</span>
                  <h3>{escaped(project_name)}</h3>
                  <p>{escaped(project_description or "Add a short description in the profile editor.")}</p>
                  {link_markup}
                </article>
                """,
                unsafe_allow_html=True,
            )
else:
    st.info("Add a project in the profile editor to show it here.")

st.markdown(
    """
    <div class="section-heading">
      <h2>Things I work with</h2>
      <p>Tools and skills I enjoy using.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
if skill_list:
    skills_markup = "".join(
        f'<span class="skill">{escaped(skill)}</span>' for skill in skill_list
    )
    st.markdown(
        f'<div class="skill-list">{skills_markup}</div>',
        unsafe_allow_html=True,
    )
else:
    st.caption("Add a few skills in the profile editor.")

st.markdown(
    """
    <div class="section-heading">
      <h2>TRAVELLED PLACES</h2>
    </div>
    """,
    unsafe_allow_html=True,
)
if travelled_places:
    places_markup = "".join(
        f'<li class="travel-place">{escaped(place)}</li>'
        for place in travelled_places
    )
    st.markdown(
        f'<div class="travel-card"><ul class="travel-list">{places_markup}</ul></div>',
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        '<div class="travel-card"><span style="color:#64736a;">Add places in the profile editor.</span></div>',
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="section-heading">
      <h2>WHAT I LOVE</h2>
    </div>
    """,
    unsafe_allow_html=True,
)
if loves:
    loves_markup = "".join(
        f'<li class="love-item">{escaped(love)}</li>'
        for love in loves
    )
    st.markdown(
        f'<div class="travel-card"><ul class="love-list">{loves_markup}</ul></div>',
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        '<div class="travel-card"><span style="color:#64736a;">Add interests in the profile editor.</span></div>',
        unsafe_allow_html=True,
    )

st.markdown(
    '<div class="footer">Made with care · Built with Streamlit</div>',
    unsafe_allow_html=True,
)