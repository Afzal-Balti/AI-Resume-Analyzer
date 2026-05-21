"""
AI Resume Analyzer - Beginner-friendly Streamlit app.
Upload a PDF resume and get simple feedback using keyword matching.
"""

from __future__ import annotations

import io
import re

import pdfplumber
import streamlit as st

# Skills we look for in the resume (case-insensitive matching)
SKILL_KEYWORDS = [
    "python",
    "java",
    "javascript",
    "machine learning",
    "ml",
    "ai",
    "data science",
    "sql",
    "react",
    "docker",
    "aws",
    "git",
    "html",
    "css",
    "node",
    "tensorflow",
    "pytorch",
    "excel",
    "tableau",
]

# Default keywords employers often want to see
DEFAULT_KEYWORDS = [
    "teamwork",
    "leadership",
    "problem solving",
    "communication",
    "project",
    "agile",
    "collaboration",
    "analytical",
]


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Read PDF from memory and return all page text joined together."""
    text_parts = []
    # BytesIO lets pdfplumber read uploaded file bytes without saving to disk
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts).strip()


def detect_skills(text: str) -> list[str]:
    """Find which skills from our list appear in the resume."""
    text_lower = text.lower()
    found = []
    for skill in SKILL_KEYWORDS:
        if skill in text_lower:
            found.append(skill.title() if len(skill) > 2 else skill.upper())
    return found


def calculate_experience_level(text: str, skill_count: int) -> tuple[str, float]:
    """
    Simple score from years mentioned, role words, and skill count.
    Returns label (Beginner/Intermediate/Advanced) and the numeric score.
    """
    text_lower = text.lower()
    score = 0.0

    # Add points for years of experience mentioned (e.g. "3 years", "5+ years")
    year_matches = re.findall(r"(\d+)\+?\s*years?", text_lower)
    for match in year_matches:
        score += min(int(match), 10)

    senior_words = ["senior", "lead", "manager", "principal", "director"]
    junior_words = ["intern", "fresher", "student", "junior", "entry"]

    for word in senior_words:
        if word in text_lower:
            score += 2

    for word in junior_words:
        if word in text_lower:
            score -= 1

    # More skills often means broader experience (capped contribution)
    score += min(skill_count * 0.5, 5)

    if score < 3:
        level = "Beginner"
    elif score <= 7:
        level = "Intermediate"
    else:
        level = "Advanced"

    return level, round(score, 1)


def match_keywords(text: str, keywords: list[str]) -> tuple[list[str], list[str], float]:
    """Compare resume text to a keyword list. Returns matched, missing, and percentage."""
    text_lower = text.lower()
    matched = []
    missing = []

    for keyword in keywords:
        kw = keyword.strip().lower()
        if not kw:
            continue
        if kw in text_lower:
            matched.append(keyword.strip())
        else:
            missing.append(keyword.strip())

    total = len(matched) + len(missing)
    percent = (len(matched) / total * 100) if total > 0 else 0.0
    return matched, missing, round(percent, 1)


def parse_custom_keywords(raw: str) -> list[str]:
    """Turn comma-separated user input into a clean keyword list."""
    if not raw.strip():
        return []
    return [part.strip() for part in raw.split(",") if part.strip()]


def main() -> None:
    """Run the Streamlit web app."""
    st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

    st.title("AI Resume Analyzer")
    st.caption("Upload a PDF resume — get simple feedback. No paid APIs or heavy AI models.")

    uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])

    st.sidebar.header("Keyword settings")
    custom_kw_input = st.sidebar.text_area(
        "Add extra keywords (comma-separated)",
        placeholder="e.g. innovation, research, mentoring",
    )
    use_defaults = st.sidebar.checkbox("Include default keywords", value=True)

    if uploaded_file is None:
        st.info(
            "Upload a PDF to start. See **samples/sample_resume.txt** for example content. "
            "Save that text as a PDF to test the app."
        )
        return

    # Build keyword list for matching
    keywords_to_check = []
    if use_defaults:
        keywords_to_check.extend(DEFAULT_KEYWORDS)
    keywords_to_check.extend(parse_custom_keywords(custom_kw_input))
    # Remove duplicates while keeping order
    seen = set()
    unique_keywords = []
    for kw in keywords_to_check:
        key = kw.lower()
        if key not in seen:
            seen.add(key)
            unique_keywords.append(kw)

    try:
        pdf_bytes = uploaded_file.read()
        resume_text = extract_text_from_pdf(pdf_bytes)
    except Exception as e:
        st.error(f"Could not read the PDF: {e}")
        return

    if not resume_text:
        st.warning(
            "No text found in this PDF. It may be a scanned image. "
            "Try a PDF created from Word/Google Docs with selectable text."
        )
        return

    # Run analysis
    skills_found = detect_skills(resume_text)
    experience_level, exp_score = calculate_experience_level(resume_text, len(skills_found))
    matched_kw, missing_kw, match_percent = match_keywords(resume_text, unique_keywords)

    # Show results
    st.success("Analysis complete!")

    col1, col2, col3 = st.columns(3)
    col1.metric("Skills found", len(skills_found))
    col2.metric("Experience level", experience_level)
    col3.metric("Keyword match", f"{match_percent}%")

    st.info(
        f"Experience score: **{exp_score}** — Based on years mentioned, role keywords, "
        f"and skills found. ({experience_level})"
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Skills detected")
        if skills_found:
            for skill in skills_found:
                st.write(f"- {skill}")
        else:
            st.write("No skills from our list were found. Add more technical terms to your resume.")

    with right:
        st.subheader("Keyword matching")
        if unique_keywords:
            st.write("**Matched:**", ", ".join(matched_kw) if matched_kw else "None")
            st.write("**Missing:**", ", ".join(missing_kw) if missing_kw else "None")
        else:
            st.write("Add keywords in the sidebar to run keyword matching.")

    with st.expander("View extracted text from PDF"):
        st.text_area("Resume text", resume_text, height=300)

    st.divider()
    st.markdown("**Simple feedback**")
    if len(skills_found) < 3:
        st.write("- Consider adding more technical skills relevant to your target job.")
    if match_percent < 50 and unique_keywords:
        st.write("- Try to include more of the target keywords naturally in your summary and experience.")
    if experience_level == "Beginner":
        st.write("- Highlight projects, internships, or coursework to strengthen your profile.")
    elif experience_level == "Advanced":
        st.write("- Strong profile! Keep bullets focused on impact and measurable results.")
    else:
        st.write("- Good progress. Add specific projects and years of experience where possible.")


if __name__ == "__main__":
    main()
