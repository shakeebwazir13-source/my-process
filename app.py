
import io
import re
import html
from datetime import datetime

import streamlit as st
from google import genai
from google.genai import types
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

st.set_page_config(
    page_title="AI Learning Roadmap Generator",
    page_icon="🎓",
    layout="wide"
)

MODEL = "gemini-2.5-flash"

FIELDS = [
    "Data Science", "Artificial Intelligence",
    "Machine Learning", "Python", "Web Development",
    "Cybersecurity", "Software Engineering", "Other"
]

st.markdown("""
<style>
.stApp {background-color:#f4f7fb;}
[data-testid="stSidebar"] {background:#14213d;}
[data-testid="stSidebar"] * {color:white;}
h1,h2,h3 {color:#14213d;}
.stButton button {
    background:#2563eb;color:white;
    border-radius:9px;font-weight:bold;
}
</style>
""", unsafe_allow_html=True)


def get_api_key():
    try:
        key = st.secrets["GOOGLE_API_KEY"]
        return key.strip() if key and key.strip() else None
    except Exception:
        return None


def generate_prompt(field, level, duration, hours, goal):
    months = int(duration.split()[0])
    weeks = months * 4

    return f"""
You are a professional AI educator and curriculum designer.

Create a detailed personalized learning roadmap.

STUDENT INFORMATION:
Learning Field: {field}
Skill Level: {level}
Duration: {duration}
Daily Study Time: {hours}
Learning Goal: {goal}

Generate exactly these eleven sections:

1. Introduction to the Selected Field
2. Personalized Step-by-Step Learning Roadmap
3. Week-by-Week Study Plan
4. Important Topics
5. Practical Projects
6. Recommended Tools and Technologies
7. Free Learning Resources with reliable URLs
8. Practice Exercises
9. Career Opportunities
10. Final Project Suggestions
11. Tips for Beginners

Create a {weeks}-week study schedule.

Requirements:
- Use simple English.
- Make the roadmap practical and realistic.
- Explain difficult concepts.
- Include weekly objectives and exercises.
- Recommend free resources.
- Include project descriptions.
- Consider the student's skill level.
- Respect the available daily study time.
- Use Markdown headings and bullet points.
- Do not guarantee employment.

Return the complete roadmap in Markdown.
"""


def generate_roadmap(prompt, key):
    client = genai.Client(api_key=key)

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.7,
            max_output_tokens=16000
        )
    )

    if not response or not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


def error_message(error):
    message = str(error).lower()

    if "401" in message or "api key" in message:
        return "Invalid API key. Check Google AI Studio."

    if "403" in message:
        return "API access denied. Check your API permissions."

    if "404" in message:
        return "Gemini model not found. Check model availability."

    if "429" in message or "quota" in message:
        return "API quota exceeded. Please try again later."

    if "connection" in message or "timeout" in message:
        return "Connection problem. Check your internet."

    return "An unexpected error occurred. Please try again."


def create_pdf(roadmap):
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Title"],
        textColor=colors.HexColor("#14213D"),
        fontSize=20,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "HeadingCustom",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#2563EB"),
        fontSize=13,
        spaceBefore=12,
        spaceAfter=7
    )

    body_style = ParagraphStyle(
        "BodyCustom",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=5
    )

    story = [
        Paragraph("AI Learning Roadmap Generator", title_style),
        Paragraph(
            "Generated: " + datetime.now().strftime("%Y-%m-%d"),
            body_style
        ),
        Spacer(1, 15)
    ]

    for line in roadmap.splitlines():
        line = line.strip()

        if not line:
            story.append(Spacer(1, 5))
            continue

        clean = re.sub(r"\*\*(.*?)\*\*", r"\1", line)
        clean = re.sub(r"\*(.*?)\*", r"\1", clean)
        clean = re.sub(r"`(.*?)`", r"\1", clean)
        clean = html.escape(clean)

        clean = clean.encode(
            "latin-1", errors="replace"
        ).decode("latin-1")

        if line.startswith("#"):
            heading = re.sub(r"^#+\s*", "", clean)
            story.append(Paragraph(heading, heading_style))

        elif line.startswith(("- ", "* ")):
            story.append(
                Paragraph("&#8226; " + clean[2:], body_style)
            )

        else:
            story.append(Paragraph(clean, body_style))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


# SIDEBAR
with st.sidebar:
    st.title("🎓 AI Roadmap")
    st.markdown("---")
    st.subheader("About")
    st.write("Generate personalized learning roadmaps using Gemini AI.")
    st.markdown("---")
    st.write("🐍 Python")
    st.write("🎨 Streamlit")
    st.write("✨ Gemini AI")
    st.write("📄 PDF Export")


# MAIN HEADER
st.title("🎓 AI Learning Roadmap Generator")

st.write(
    "Create your personalized learning journey "
    "with the power of Google Gemini AI."
)

col1, col2, col3 = st.columns(3)

col1.metric("Learning Fields", "8")
col2.metric("Skill Levels", "3")
col3.metric("AI Powered", "Gemini")

st.divider()

# INPUT FORM
st.header("📚 Create Your Learning Roadmap")

with st.form("roadmap_form"):

    col1, col2 = st.columns(2)

    with col1:
        field = st.selectbox("Learning Field", FIELDS)

        level = st.selectbox(
            "Skill Level",
            ["Beginner", "Intermediate", "Advanced"]
        )

        duration = st.selectbox(
            "Learning Duration",
            ["1 Month", "3 Months", "6 Months", "12 Months"]
        )

    with col2:
        hours = st.selectbox(
            "Daily Study Time",
            ["1 Hour", "2 Hours", "3 Hours", "4 Hours"]
        )

        other_field = ""

        if field == "Other":
            other_field = st.text_input("Enter Your Learning Field")

        st.info("Choose a realistic study schedule.")

    goal = st.text_area(
        "Describe Your Learning Goal",
        placeholder="Example: I want to learn Python and AI...",
        height=120,
        max_chars=1500
    )

    submitted = st.form_submit_button(
        "🚀 Generate My Learning Roadmap",
        use_container_width=True
    )


# GENERATION
if submitted:

    if not goal.strip() or len(goal.strip()) < 10:
        st.error("Please enter a detailed learning goal.")

    elif field == "Other" and not other_field.strip():
        st.error("Please enter your learning field.")

    else:
        key = get_api_key()

        if not key:
            st.error("GOOGLE_API_KEY is missing in Streamlit Secrets.")

        else:
            selected_field = (
                other_field.strip() if field == "Other" else field
            )

            try:
                prompt = generate_prompt(
                    selected_field,
                    level,
                    duration,
                    hours,
                    goal.strip()
                )

                with st.spinner(
                    "Gemini AI is generating your roadmap..."
                ):
                    roadmap = generate_roadmap(prompt, key)

                st.session_state["roadmap"] = roadmap
                st.session_state["field"] = selected_field
                st.session_state["level"] = level
                st.session_state["duration"] = duration
                st.session_state["hours"] = hours

                st.success("Your roadmap was generated successfully!")

            except Exception as error:
                st.error(error_message(error))
                st.caption(str(error))


# RESULTS
if "roadmap" in st.session_state:

    roadmap = st.session_state["roadmap"]

    st.divider()
    st.header("✨ Your Personalized Learning Roadmap")

    c1, c2, c3 = st.columns(3)

    c1.metric("Learning Field", st.session_state["field"])
    c2.metric("Skill Level", st.session_state["level"])
    c3.metric("Duration", st.session_state["duration"])

    daily_hours = int(st.session_state["hours"].split()[0])
    months = int(st.session_state["duration"].split()[0])

    total_hours = daily_hours * 30 * months

    st.subheader("📈 Study Commitment")
    st.metric("Estimated Total Study Hours", f"{total_hours} Hours")

    st.progress(daily_hours / 4, text="Daily Study Commitment")

    st.divider()
    st.subheader("📖 Complete Roadmap")

    st.markdown(roadmap)

    st.divider()
    st.subheader("📥 Download Your Roadmap")

    col1, col2 = st.columns(2)

    with col1:
        txt_content = (
            "AI LEARNING ROADMAP\n\n"
            + roadmap
        )

        st.download_button(
            "📄 Download TXT",
            data=txt_content.encode("utf-8"),
            file_name="AI_Learning_Roadmap.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:
        try:
            pdf_data = create_pdf(roadmap)

            st.download_button(
                "📕 Download PDF",
                data=pdf_data,
                file_name="AI_Learning_Roadmap.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as error:
            st.error("PDF generation failed.")
            st.caption(str(error))

st.divider()

st.markdown(
    "<center>AI Learning Roadmap Generator | "
    "Python + Streamlit + Gemini AI</center>",
    unsafe_allow_html=True
)
