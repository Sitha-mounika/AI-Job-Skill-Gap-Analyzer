
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.jd_analyzer import analyze_job_description
from modules.resume_parser import extract_resume_text
from modules.skill_extractor import extract_candidate_skills
from modules.skill_matcher import compare_skills
from modules.recommendations import create_learning_roadmap
from modules.pdf_report import create_pdf_report

from database.db import (
    initialize_database,
    save_analysis,
    get_recent_analyses
)


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="AI Job Skill Gap Analyzer",
    page_icon="🎯",
    layout="wide"
)


# =========================================
# INITIALIZE DATABASE
# =========================================

initialize_database()


# =========================================
# SESSION STATE
# =========================================

if "jd_result" not in st.session_state:
    st.session_state.jd_result = None

if "jd_text" not in st.session_state:
    st.session_state.jd_text = ""

if "match_result" not in st.session_state:
    st.session_state.match_result = None

if "candidate_skills" not in st.session_state:
    st.session_state.candidate_skills = []


# =========================================
# HELPER FUNCTIONS
# =========================================

def display_list(items):

    if not items:
        st.info("No information available.")
        return

    for item in items:

        if isinstance(item, dict):
            item = item.get("name", str(item))

        st.markdown(f"- {item}")


def show_skill_chart(title, skills):

    st.subheader(title)

    if not skills:
        st.info("No skills available.")
        return

    chart_data = []

    for skill in skills:

        if isinstance(skill, dict):

            name = skill.get("name", "Unknown")

            try:
                importance = float(
                    skill.get("importance_percent", 0)
                )
            except (ValueError, TypeError):
                importance = 0

        else:
            name = str(skill)
            importance = 0

        chart_data.append({
            "Skill": name,
            "Importance": importance
        })

    df = pd.DataFrame(chart_data)

    fig = px.bar(
        df,
        x="Importance",
        y="Skill",
        orientation="h",
        title=title
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Importance (%)",
        yaxis_title="Skills"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================
# SIDEBAR
# =========================================

st.sidebar.title("🎯 Skill Gap Analyzer")

st.sidebar.write("Welcome!")

st.sidebar.markdown("### Project Features")

features = [
    "Job Description Analysis",
    "Technical Skill Extraction",
    "Soft Skill Extraction",
    "Resume PDF Analysis",
    "Skill Gap Identification",
    "Skill Match Percentage",
    "Personalized Learning Roadmap",
    "PDF Report Download",
    "Analysis History"
]

for feature in features:
    st.sidebar.markdown(f"- {feature}")

st.sidebar.divider()

st.sidebar.caption(
    "Powered by Python, Streamlit, Gemini AI and SQLite"
)


# =========================================
# MAIN TITLE
# =========================================

st.title("🎯 AI-Powered Job Skill Gap Analyzer")

st.write(
    "Analyze job descriptions, identify required skills, "
    "compare your resume and discover your skill gaps using AI."
)

st.divider()


# =========================================
# TABS
# =========================================

tab1, tab2 = st.tabs([
    "🔍 Job Analysis",
    "📋 Analysis History"
])


# =========================================
# TAB 1: JOB ANALYSIS
# =========================================

with tab1:

    st.header("📝 Job Description Analysis")

    job_description = st.text_area(
        "Paste your Job Description here",
        value=st.session_state.jd_text,
        height=200,
        placeholder="Paste the complete job description here..."
    )

    if st.button(
        "🚀 Analyze Job Description",
        use_container_width=True
    ):

        if not job_description.strip():

            st.warning(
                "Please enter a job description first."
            )

        else:

            try:

                with st.spinner(
                    "Gemini AI is analyzing the job description..."
                ):

                    result = analyze_job_description(
                        job_description
                    )

                    st.session_state.jd_result = result
                    st.session_state.jd_text = job_description

                    # Clear previous comparison
                    st.session_state.match_result = None
                    st.session_state.candidate_skills = []

                st.success(
                    "Job Description analyzed successfully!"
                )

            except Exception as error:

                st.error(
                    f"Job analysis failed: {error}"
                )


    # =====================================
    # DISPLAY JOB ANALYSIS
    # =====================================

    result = st.session_state.jd_result

    if result:

        st.divider()

        st.header("📊 Job Description Results")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Job Role",
                result.get("job_title", "Not available")
            )

        with col2:

            st.metric(
                "Experience Required",
                result.get(
                    "experience_required",
                    "Not specified"
                )
            )

        st.divider()

        # Technical skills

        technical_skills = result.get(
            "technical_skills", []
        )

        show_skill_chart(
            "💻 Technical Skills",
            technical_skills
        )

        # Soft skills

        soft_skills = result.get(
            "soft_skills", []
        )

        show_skill_chart(
            "🤝 Soft Skills",
            soft_skills
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Required Skills")

            display_list(
                result.get("required_skills", [])
            )

        with col2:

            st.subheader("⭐ Preferred Skills")

            display_list(
                result.get("preferred_skills", [])
            )

        st.divider()

        st.subheader("📌 Job Responsibilities")

        display_list(
            result.get("responsibilities", [])
        )

        st.divider()

        st.subheader("🛠️ Tools and Technologies")

        display_list(
            result.get("tools_and_technologies", [])
        )


        # =================================
        # RESUME ANALYSIS
        # =================================

        st.divider()

        st.header("📄 Resume Analysis")

        st.write(
            "Upload your resume PDF to compare your skills "
            "with the job requirements."
        )

        uploaded_resume = st.file_uploader(
            "Upload your Resume PDF",
            type=["pdf"],
            key="resume_uploader"
        )

        if st.button(
            "📊 Compare Resume with Job",
            use_container_width=True
        ):

            if uploaded_resume is None:

                st.warning(
                    "Please upload your resume PDF."
                )

            else:

                try:

                    with st.spinner(
                        "Analyzing your resume and comparing skills..."
                    ):

                        # Extract resume text

                        resume_text = extract_resume_text(
                            uploaded_resume
                        )

                        # Extract candidate skills

                        candidate_skills = extract_candidate_skills(
                            resume_text
                        )

                        # Compare candidate skills with job skills

                        match_result = compare_skills(
                            result,
                            candidate_skills
                        )

                        # Store results in session state

                        st.session_state.candidate_skills = (
                            candidate_skills
                        )

                        st.session_state.match_result = (
                            match_result
                        )

                    # Save analysis to SQLite

                    try:

                        save_analysis(
                            result.get(
                                "job_title",
                                "Unknown Role"
                            ),

                            match_result.get(
                                "match_percentage",
                                0
                            ),

                            match_result.get(
                                "matched_skills",
                                []
                            ),

                            match_result.get(
                                "missing_skills",
                                []
                            )
                        )

                        st.success(
                            "Resume analysis completed and saved successfully!"
                        )

                    except Exception as database_error:

                        st.warning(
                            "Analysis completed, but database saving failed: "
                            f"{database_error}"
                        )

                except Exception as error:

                    st.error(
                        f"Resume analysis failed: {error}"
                    )


        # =================================
        # SKILL GAP ANALYSIS
        # =================================

        match_result = st.session_state.match_result

        if match_result:

            st.divider()

            st.header("📈 Skill Gap Analysis")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Skill Match Percentage",
                    f"{match_result.get('match_percentage', 0)}%"
                )

            with col2:

                st.metric(
                    "Total Job Skills",
                    match_result.get(
                        "total_job_skills",
                        0
                    )
                )

            match_value = float(
                match_result.get("match_percentage", 0)
            )

            st.progress(
                min(max(match_value / 100, 0), 1)
            )

            st.caption(
                "This is an estimated skill coverage score, "
                "not a probability of getting selected."
            )

            st.divider()

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("✅ Matched Skills")

                matched_skills = match_result.get(
                    "matched_skills",
                    []
                )

                display_list(matched_skills)

            with col2:

                st.subheader("❌ Missing Skills")

                missing_skills = match_result.get(
                    "missing_skills",
                    []
                )

                display_list(missing_skills)


            # =================================
            # PERSONALIZED LEARNING ROADMAP
            # =================================

            st.divider()

            st.header("🗺️ Personalized Learning Roadmap")

            roadmap = create_learning_roadmap(
                missing_skills
            )

            if roadmap:

                for item in roadmap:

                    skill = item.get(
                        "skill",
                        "Unknown Skill"
                    )

                    with st.expander(
                        f"📚 Learn {skill}"
                    ):

                        st.write("Why should you learn this?")

                        st.write(
                            item.get("why", "")
                        )

                        st.write("Topics to learn:")

                        display_list(
                            item.get("topics", [])
                        )

                        st.write("Practice Project:")

                        st.info(
                            item.get("project", "")
                        )

            else:

                st.success(
                    "Congratulations! No missing skills found."
                )


            # =================================
            # PDF REPORT DOWNLOAD
            # =================================

            st.divider()

            st.header("📥 Download Analysis Report")

            try:

                pdf_data = create_pdf_report(
                    job_title=result.get(
                        "job_title",
                        "Unknown Role"
                    ),

                    match_percentage=match_result.get(
                        "match_percentage",
                        0
                    ),

                    candidate_skills=st.session_state.candidate_skills,

                    matched_skills=match_result.get(
                        "matched_skills",
                        []
                    ),

                    missing_skills=match_result.get(
                        "missing_skills",
                        []
                    ),

                    roadmap=roadmap
                )

                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_data,
                    file_name="Job_Skill_Gap_Analysis_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as error:

                st.error(
                    f"Unable to generate PDF report: {error}"
                )

    else:

        st.info(
            "Paste a job description and click Analyze "
            "Job Description to get started."
        )


# =========================================
# TAB 2: ANALYSIS HISTORY
# =========================================

with tab2:

    st.header("🕒 Previous Analysis History")

    try:

        history = get_recent_analyses()

        if history:

            history_df = pd.DataFrame(history)

            history_df = history_df.rename(
                columns={
                    "Analysis Date": "Date",
                    "Match Percentage": "Skill Match Percentage"
                }
            )

            history_df = history_df[
                [
                    "Date",
                    "Job Title",
                    "Skill Match Percentage"
                ]
            ]

            st.dataframe(
                history_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No analysis history available yet."
            )

    except Exception as error:

        st.error(
            f"Unable to load analysis history: {error}"
        )


# =========================================
# FOOTER
# =========================================

st.divider()

st.caption(
    "AI-Powered Job Skill Gap Analyzer | "
    "Developed using Python, Streamlit, Gemini AI and SQLite"
)
