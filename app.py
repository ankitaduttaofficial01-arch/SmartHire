
import streamlit as st
from src.matching import rank_resumes, load_models

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="SmartHire | Recruitment Platform",
    page_icon="S",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DESIGN SYSTEM ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #0B1120;
    color: #E2E8F0;
}

.block-container {
    max-width: 1350px;
    padding: 2rem 3rem 2rem 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #101B2D;
    border-right: 1px solid #23364F;
}

[data-testid="stSidebar"] h2 {
    color: #F8FAFC;
    letter-spacing: -0.5px;
}

[data-testid="stSidebar"] p {
    color: #94A3B8;
}

/* Typography */
h1, h2, h3, h4 {
    color: #F8FAFC !important;
    letter-spacing: -0.5px;
}

p, label, .stMarkdown {
    color: #CBD5E1;
}

/* Hero */
.hero {
    background: linear-gradient(115deg, #172554 0%, #115E59 100%);
    border: 1px solid #245B66;
    border-radius: 18px;
    padding: 34px 38px;
    margin-bottom: 28px;
}

.hero-label {
    color: #99F6E4;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    color: #FFFFFF;
    font-size: 38px;
    font-weight: 750;
    margin: 12px 0 8px 0;
}

.hero-description {
    color: #D5E9EA;
    font-size: 15px;
    margin: 0;
}

/* Section headings */
.section-label {
    color: #5EEAD4;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(145deg, #15243A, #111D30);
    border: 1px solid #293D56;
    border-radius: 15px;
    padding: 21px;
    min-height: 115px;
}

.metric-title {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 500;
}

.metric-value {
    color: #F8FAFC;
    font-size: 27px;
    font-weight: 700;
    margin-top: 12px;
}

.metric-note {
    color: #5EEAD4;
    font-size: 12px;
    margin-top: 4px;
}

/* Input fields */
.stTextArea textarea {
    background: #101C30 !important;
    color: #F8FAFC !important;
    border: 1px solid #30445E !important;
    border-radius: 11px !important;
    padding: 14px !important;
}

.stTextArea textarea:focus {
    border-color: #14B8A6 !important;
    box-shadow: 0 0 0 1px #14B8A6 !important;
}

/* Buttons */
.stButton button {
    background: #0F9F91;
    color: #FFFFFF;
    border: 1px solid #14B8A6;
    border-radius: 9px;
    min-height: 44px;
    font-weight: 650;
    transition: 0.2s ease;
}

.stButton button:hover {
    background: #0D9488;
    border-color: #5EEAD4;
    color: white;
}

/* Candidate containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #121F33;
    border: 1px solid #2A405A;
    border-radius: 15px;
    padding: 13px;
}

/* Metrics inside candidate cards */
[data-testid="stMetric"] {
    background: #172940;
    border: 1px solid #30445E;
    border-radius: 11px;
    padding: 13px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
}

[data-testid="stMetricValue"] {
    color: #5EEAD4 !important;
}

/* Slider */
.stSlider [data-baseweb="slider"] {
    color: #14B8A6;
}

/* Divider */
hr {
    border-color: #263A52;
}

/* Captions */
.stCaption, [data-testid="stCaptionContainer"] {
    color: #94A3B8 !important;
}

/* Download button */
.stDownloadButton button {
    background: #172940;
    color: #5EEAD4;
    border: 1px solid #2F5965;
    border-radius: 9px;
    min-height: 42px;
}

.stDownloadButton button:hover {
    background: #1B3B4A;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL DATA ----------------

@st.cache_resource
def get_resume_data():
    _, _, data = load_models()
    return data

resume_data = get_resume_data()
total_resumes = len(resume_data)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## SmartHire")
    st.caption("Recruitment Intelligence")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        ["Dashboard", "Resume Screening", "About"],
        label_visibility="visible"
    )

    st.divider()

    st.caption("PLATFORM STATUS")
    st.markdown("**Matching engine**")
    st.caption("TF-IDF + Cosine Similarity")

    st.write("")
    st.write("")
    st.caption("SmartHire | Recruitment Platform")

# ---------------- REUSABLE HEADER ----------------

def show_header():

    st.markdown("""
    <div class="hero">
        <div class="hero-label">Recruitment Intelligence Platform</div>
        <div class="hero-title">Find the right talent.</div>
        <p class="hero-description">
            Screen resumes, compare job requirements and discover
            relevant candidates through intelligent text matching.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    show_header()

    st.markdown('<div class="section-label">OVERVIEW</div>',
                unsafe_allow_html=True)

    st.subheader("Recruitment Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Total Resumes</div>
            <div class="metric-value">{total_resumes:,}</div>
            <div class="metric-note">Available in dataset</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Matching Technology</div>
            <div class="metric-value">TF-IDF</div>
            <div class="metric-note">Text representation</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Ranking Method</div>
            <div class="metric-value">Cosine</div>
            <div class="metric-note">Similarity measurement</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.markdown('<div class="section-label">CANDIDATE DISCOVERY</div>',
                unsafe_allow_html=True)

    st.subheader("Start a new screening")

    st.caption(
        "Provide the job requirements to identify the most relevant resumes."
    )

    with st.container(border=True):

        st.markdown("### Job requirements")

        job_description = st.text_area(
            "Job description",
            height=190,
            placeholder=(
                "Example:\n\n"
                "We are looking for a Python Developer with experience "
                "in Python, SQL, Machine Learning, Pandas and Scikit-learn. "
                "Candidates should have good problem-solving skills..."
            ),
            label_visibility="collapsed"
        )

        st.write("")

        col1, col2 = st.columns([2, 1])

        with col1:
            top_n = st.slider(
                "Number of candidates to shortlist",
                min_value=1,
                max_value=20,
                value=5
            )

        with col2:
            st.write("")
            st.write("")
            search_clicked = st.button(
                "Run Candidate Screening",
                use_container_width=True
            )

    if search_clicked:

        if job_description.strip():

            with st.spinner("Analyzing resumes and ranking candidates..."):

                results = rank_resumes(job_description, top_n)

                st.session_state["results"] = results

        else:
            st.warning("Please enter a job description first.")

    # ---------------- RESULTS ----------------

    if "results" in st.session_state:

        results = st.session_state["results"]

        st.write("")
        st.divider()

        st.markdown(
            '<div class="section-label">SCREENING RESULTS</div>',
            unsafe_allow_html=True
        )

        st.subheader("Recommended candidates")

        st.caption(
            f"{len(results)} candidates ranked by resume text similarity."
        )

        for rank, (_, candidate) in enumerate(
            results.iterrows(), start=1
        ):

            score = float(candidate["similarity_score"])

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"### Candidate {rank}")
                    st.caption(f"Candidate ID: {candidate['id']}")

                with col2:
                    st.metric(
                        "Resume similarity",
                        f"{score:.2f}%"
                    )

                st.divider()

                col1, col2 = st.columns(2)

                with col1:
                    st.caption("PROFESSIONAL CATEGORY")
                    st.write(candidate["category"])

                with col2:
                    st.caption("EXPERIENCE")
                    st.write(candidate["experience"])

                st.write("")
                st.caption("SKILLS AND QUALIFICATIONS")
                st.write(candidate["skills"])

                st.progress(
                    max(0.0, min(score / 100, 1.0))
                )

        st.write("")

        csv_data = results.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Candidate Shortlist",
            data=csv_data,
            file_name="SmartHire_Shortlist.csv",
            mime="text/csv"
        )

        st.caption(
            "Note: Similarity scores indicate text similarity, "
            "not hiring probability or candidate suitability."
        )

# ---------------- RESUME SCREENING PAGE ----------------

elif page == "Resume Screening":

    st.markdown('<div class="section-label">WORKSPACE</div>',
                unsafe_allow_html=True)

    st.title("Resume Screening")

    st.write(
        "Use the Dashboard to create a job-specific candidate shortlist."
    )

    st.metric("Available resumes", f"{total_resumes:,}")

    st.info(
        "Resume upload and individual resume analysis can be added "
        "as the next development stage."
    )

# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.markdown('<div class="section-label">ABOUT THE PLATFORM</div>',
                unsafe_allow_html=True)

    st.title("About SmartHire")

    st.write(
        "SmartHire is a resume screening and job matching application "
        "designed to help recruiters identify resumes relevant to "
        "their job requirements."
    )

    st.divider()

    st.subheader("Technology stack")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Programming and interface**")
        st.write("Python")
        st.write("Streamlit")
        st.write("Pandas")

    with col2:
        st.markdown("**Machine learning and NLP**")
        st.write("Natural Language Processing")
        st.write("NLTK")
        st.write("TF-IDF")
        st.write("Cosine Similarity")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "SmartHire | Resume Screening & Job Matching"
)