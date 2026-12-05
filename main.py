
import streamlit as st
import re
from pypdf import PdfReader


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SkillMatch AI",
    page_icon="🎯",
    layout="wide"
)


st.markdown(
    """
    <style>
    /* Main app background */
    .stApp {
        background: linear-gradient(
            135deg,
            #F8F7FF 0%,
            #F2F4FF 50%,
            #F9FAFF 100%
        );
        color: #252642;
    }

    /* Main content width and spacing */
    .block-container {
        max-width: 1200px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #17172F 0%,
            #25234B 100%
        );
    }

    [data-testid="stSidebar"] * {
        color: #F5F3FF;
    }

    [data-testid="stSidebar"] hr {
        border-color: #45436B;
    }

    /* Main headings */
    h1 {
        color: #29264F !important;
        font-weight: 800 !important;
        letter-spacing: -1px;
    }

    h2, h3 {
        color: #35315F !important;
        font-weight: 700 !important;
    }

    /* Paragraph text */
    p, li, label {
        color: #50516F;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid #E7E5F5;
        border-radius: 18px;
        padding: 22px;
        box-shadow: 0 8px 24px rgba(50, 42, 110, 0.06);
    }

    [data-testid="stMetricLabel"] {
        color: #777694 !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #5B4BD8 !important;
        font-weight: 800;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(
            135deg,
            #7665F5,
            #5746D8
        );
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 1.4rem;
        font-weight: 700;
        box-shadow: 0 6px 16px rgba(91, 75, 216, 0.2);
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: linear-gradient(
            135deg,
            #6654E8,
            #4534C3
        );
        transform: translateY(-2px);
        box-shadow: 0 9px 20px rgba(91, 75, 216, 0.3);
    }

    /* Text areas and input fields */
    .stTextArea textarea,
    .stTextInput input {
        background-color: #FFFFFF;
        border: 1px solid #E2E1F2;
        border-radius: 12px;
        color: #29264F;
    }

    .stTextArea textarea:focus,
    .stTextInput input:focus {
        border-color: #7665F5;
        box-shadow: 0 0 0 2px rgba(118, 101, 245, 0.12);
    }

    /* PDF upload area */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.75);
        border: 1px dashed #B9B3EE;
        border-radius: 16px;
        padding: 12px;
    }

    /* Expanders and roadmap sections */
    [data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid #E7E5F5;
        border-radius: 14px;
        margin-bottom: 10px;
        box-shadow: 0 4px 14px rgba(50, 42, 110, 0.04);
    }

    [data-testid="stExpander"] summary {
        color: #35315F;
        font-weight: 600;
    }

    /* Progress bars */
    [data-testid="stProgress"] > div {
        background-color: #E8E5FC;
        border-radius: 20px;
    }

    [data-testid="stProgress"] > div > div {
        background: linear-gradient(
            90deg,
            #9B8CFF,
            #5B4BD8
        );
        border-radius: 20px;
    }

    /* Alerts */
    [data-testid="stAlert"] {
        border-radius: 14px;
        border: 1px solid #E7E5F5;
    }

    /* Dividers */
    hr {
        border-color: #E5E3F2;
    }

    /* Hide Streamlit's default top decoration */
    [data-testid="stHeader"] {
        background: transparent;
    }

    </style>
    """,
    unsafe_allow_html=True
)



# ==========================================
# 2. TECHNICAL SKILLS DATABASE
# ==========================================


SKILLS = [
    # Programming and software development
    "Python",
    "C++",
    "Java",
    "C",
    "C#",
    "JavaScript",
    "TypeScript",
    "SQL",
    "HTML",
    "CSS",
    "PHP",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "Streamlit",
    "REST API",
    "Git",
    "GitHub",
    "Linux",
    "Docker",
    "Data Structures",
    "Algorithms",
    "Operating Systems",
    "DBMS",
    "Cloud Computing",
    "AWS",
    "Azure",

    # AI, machine learning and data
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "Computer Vision",
    "Data Analysis",
    "Data Science",
    "Data Visualization",
    "Statistics",
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Power BI",
    "Tableau",
    "Excel",
    "Google Analytics",

    # Business and management
    "Business Analysis",
    "Business Development",
    "Project Management",
    "Product Management",
    "Market Research",
    "Strategic Planning",
    "Operations Management",
    "Customer Relationship Management",
    "CRM",
    "Sales",
    "Client Relations",
    "Entrepreneurship",

    # Marketing and content
    "Digital Marketing",
    "Social Media Marketing",
    "Search Engine Optimization",
    "SEO",
    "Search Engine Marketing",
    "SEM",
    "Content Marketing",
    "Content Writing",
    "Copywriting",
    "Email Marketing",
    "Brand Management",
    "Campaign Management",
    "Public Relations",
    "Google Ads",

    # Finance and accounting
    "Financial Analysis",
    "Accounting",
    "Financial Modeling",
    "Budgeting",
    "Bookkeeping",
    "Auditing",
    "Taxation",
    "Investment Analysis",
    "Financial Reporting",
    "Tally",

    # Human resources
    "Human Resources",
    "HR",
    "Recruitment",
    "Talent Acquisition",
    "Employee Engagement",
    "Payroll",
    "Training and Development",
    "Interviewing",

    # Design and creative
    "UI/UX Design",
    "User Experience",
    "User Research",
    "Figma",
    "Graphic Design",
    "Adobe Photoshop",
    "Adobe Illustrator",
    "Canva",
    "Wireframing",
    "Prototyping",
    "Video Editing",
    "Animation",

    # General professional skills
    "Communication",
    "Written Communication",
    "Verbal Communication",
    "Teamwork",
    "Leadership",
    "Problem Solving",
    "Critical Thinking",
    "Time Management",
    "Presentation Skills",
    "Creativity",
    "Research",
    "Attention to Detail",
    "Adaptability",
    "Negotiation",
    "Organization"
]
# ==========================================
# 3. SKILL EXTRACTION FUNCTION
# ==========================================


SKILL_ALIASES = {
    "Machine Learning": ["ML"],
    "Artificial Intelligence": ["AI"],
    "JavaScript": ["JS"],
    "Search Engine Optimization": ["SEO"],
    "Search Engine Marketing": ["SEM"],
    "Social Media Marketing": ["Social Media Management"],
    "Excel": ["MS Excel", "Microsoft Excel"],
    "Power BI": ["PowerBI"],
    "Data Analysis": ["Data Analytics"],
    "Human Resources": ["HR"],
    "Customer Relationship Management": ["CRM"],
    "Content Writing": ["Content Creation"],
    "Graphic Design": ["Visual Design"],
}


def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        terms = [skill] + SKILL_ALIASES.get(skill, [])

        for term in terms:
            pattern = (
                r"(?<!\w)"
                + re.escape(term)
                + r"(?!\w)"
            )

            if re.search(pattern, text, re.IGNORECASE):
                found_skills.append(skill)
                break

    return found_skills

def calculate_match(resume_skills, job_skills):

    matched_skills = []

    for skill in job_skills:
        if skill in resume_skills:
            matched_skills.append(skill)

    missing_skills = []

    for skill in job_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = round(
            len(matched_skills) / len(job_skills) * 100
        )

    return (
        matched_skills,
        missing_skills,
        match_percentage
    )

# ==========================================
# 5. LEARNING ROADMAP DATABASE
# ==========================================

SKILL_ROADMAP = {

    "SQL": [
        "Learn SELECT, WHERE and ORDER BY",
        "Practise GROUP BY and aggregate functions",
        "Learn JOINs and subqueries",
        "Complete 10 beginner SQL problems"
    ],

    "Scikit-learn": [
        "Learn train_test_split",
        "Practise Linear Regression and Decision Trees",
        "Learn model evaluation metrics",
        "Build a small prediction project"
    ],

    "Statistics": [
        "Study mean, median and mode",
        "Understand variance and standard deviation",
        "Learn probability and distributions",
        "Practise statistics using Python"
    ],

    "Machine Learning": [
        "Understand supervised and unsupervised learning",
        "Learn regression and classification",
        "Practise model training and evaluation",
        "Build a machine learning project"
    ],

    "Python": [
        "Practise Python basics and functions",
        "Learn lists, dictionaries and file handling",
        "Understand object-oriented programming",
        "Solve beginner Python coding problems"
    ],

    "Git": [
        "Learn git init, add and commit",
        "Understand branches",
        "Practise push and pull",
        "Upload a project to GitHub"
    ],

    "Data Structures": [
        "Learn arrays and strings",
        "Practise stacks and queues",
        "Study linked lists and trees",
        "Solve beginner DSA problems"
    ],

    "Deep Learning": [
        "Learn the basics of neural networks",
        "Understand activation and loss functions",
        "Practise training a simple neural network",
        "Build a small deep learning project"
    ],

    "Pandas": [
        "Learn Series and DataFrames",
        "Practise filtering and sorting data",
        "Learn handling missing values",
        "Analyse a dataset using Pandas"
    ],

    "NumPy": [
        "Learn NumPy arrays",
        "Practise array indexing and slicing",
        "Understand vectorisation",
        "Complete a small numerical project"
    ],

    "Java": [
        "Revise variables, loops and conditions",
        "Learn classes and objects",
        "Practise inheritance and polymorphism",
        "Solve beginner Java problems"
    ],

    "C++": [
        "Revise variables, loops and functions",
        "Learn arrays and strings",
        "Practise STL vectors and maps",
        "Solve beginner C++ problems"
    ],

    "Operating Systems": [
        "Learn processes and threads",
        "Understand CPU scheduling",
        "Study memory management",
        "Learn deadlocks and synchronization"
    ],

    "DBMS": [
        "Learn tables and relational databases",
        "Understand primary and foreign keys",
        "Study normalization",
        "Practise SQL queries"
    ],

    "HTML": [
        "Learn common HTML tags",
        "Understand forms and tables",
        "Practise semantic HTML",
        "Create a simple webpage"
    ],

    "CSS": [
        "Learn selectors and properties",
        "Practise Flexbox and Grid",
        "Understand responsive design",
        "Style a personal portfolio webpage"
    ],

    "JavaScript": [
        "Learn variables and functions",
        "Understand arrays and objects",
        "Practise DOM manipulation",
        "Add interactivity to a webpage"
    ],

    "Data Analysis": [
        "Learn data cleaning",
        "Practise exploratory data analysis",
        "Create charts and visualisations",
        "Complete a dataset analysis project"
    ],

    "Artificial Intelligence": [
        "Learn the foundations of AI",
        "Understand search and decision-making",
        "Study machine learning fundamentals",
        "Build a small AI application"
    ]
}


# ==========================================
# 6. LEARNING RECOMMENDATION FUNCTION
# ==========================================

def get_learning_recommendations(missing_skills):

    recommendations = {}

    for skill in missing_skills:

        if skill in SKILL_ROADMAP:

            recommendations[skill] = SKILL_ROADMAP[skill]

        else:

            recommendations[skill] = [
                f"Study the fundamentals of {skill}",
                f"Practise beginner exercises in {skill}",
                f"Build a small project using {skill}"
            ]

    return recommendations


# ==========================================
# 7. APPLICATION HEADER
# ==========================================

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🎯 SkillMatch AI")

    st.write(
        "Resume and internship skill matching "
        "for students and early-career developers."
    )

    st.divider()

    st.subheader("How it works")

    st.write("1. Upload your resume PDF")
    st.write("2. Paste an internship description")
    st.write("3. Analyse your skill match")
    st.write("4. Review missing skills")
    st.write("5. Download your report")

    st.divider()

    st.caption(
        "Built with Python and Streamlit"
    )

    st.caption(
        "SkillMatch AI • Student Project"
    )



st.html("""
<div style="background: linear-gradient(120deg, #29264F, #6554D9);
            padding: 34px; border-radius: 22px; margin-bottom: 24px;
            box-shadow: 0 10px 28px rgba(91, 75, 216, 0.18);">

    <p style="color: #CFC9FF; font-size: 12px; font-weight: 700;
              letter-spacing: 2px; margin-bottom: 10px;">
        YOUR AI CAREER COMPANION
    </p>

    <h1 style="color: white; font-size: 40px; font-weight: 800;
               margin: 0;">
        SkillMatch AI
    </h1>

    <p style="color: #E5E2FF; font-size: 17px; margin-top: 14px;
              margin-bottom: 18px; max-width: 650px;">
        Understand your strengths, discover skill gaps,
        and prepare confidently for your next internship.
    </p>

    <div style="display: inline-block;
                background: rgba(255,255,255,0.14);
                border: 1px solid rgba(255,255,255,0.25);
                color: white; padding: 8px 14px;
                border-radius: 30px; font-size: 12px;">
        ✦ STUDENT BETA VERSION
    </div>

</div>
""")

st.info(
    "Welcome to SkillMatch AI! Upload a text-based PDF resume "
    "and paste an internship description to begin. "
    "This beta provides automated skill matching, not a hiring "
    "prediction or professional ATS audit."
)

st.caption(
    "Privacy note: Please upload only a resume you are comfortable "
    "using for this beta. Avoid including sensitive personal "
    "information that is not needed for skill analysis."
)


st.write(
    "Upload your resume and compare your skills "
    "with an internship description."
)

st.divider()

# ==========================================
# 8. RESUME UPLOAD
# ==========================================



st.markdown(
    """
    <h3 style="margin-bottom: 4px;">Start your skill analysis</h3>
    <p style="color: #777; margin-top: 0;">
        Complete both steps below to discover your internship readiness.
    </p>
    """,
    unsafe_allow_html=True
)

left_column, right_column = st.columns(2, gap="large")

with left_column:

    with st.container(border=True):

        st.markdown("### 01  Resume")

        resume = st.file_uploader(
            "Upload your resume",
            type=["pdf"],
            help="Upload a text-based PDF resume."
        )

        st.caption(
            "PDF format only • Use a readable, text-based PDF"
        )

with right_column:

    with st.container(border=True):

        st.markdown("### 02  Internship details")

        job_description = st.text_area(
            "Job description",
            placeholder=(
                "Paste the internship role, required skills, "
                "qualifications and responsibilities here..."
            ),
            height=220,
            help="Include the full job description for better matching."
        )

        st.caption(
            "Tip: Include the technical skills and requirements."
        )

# ==========================================
# 10. ANALYSE BUTTON
# ==========================================

if st.button(
    "Analyse My Resume",
    type="primary"
):

    if resume is None:

        st.warning(
            "Please upload your resume first."
        )

    elif not job_description.strip():

        st.warning(
            "Please enter an internship description."
        )

    else:

        try:

            # ----------------------------------
            # Extract PDF text
            # ----------------------------------

            reader = PdfReader(resume)

            resume_text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

            if not resume_text.strip():

                st.warning(
                    "No readable text found in this PDF. "
                    "Please upload a text-based PDF."
                )

            else:

                st.success(
                    "Resume uploaded and text extracted!"
                )

                # ----------------------------------
                # Resume preview
                # ----------------------------------

                st.header("3. Resume Preview")

                st.text_area(
                    "Extracted resume text",
                    resume_text,
                    height=250
                )

                # ----------------------------------
                # Extract resume skills
                # ----------------------------------

                st.header("4. Skills Detected")

                resume_skills = extract_skills(
                    resume_text
                )
                # ----------------------------------
                # Skill Categories
                # ----------------------------------

                st.subheader("🧩 Skills by Category")

                skill_categories = {
                    "Programming": [
                        "Python", "C++", "Java", "C",
                        "JavaScript"
                    ],

                    "AI & Machine Learning": [
                        "Artificial Intelligence",
                        "Machine Learning",
                        "Deep Learning",
                        "Scikit-learn",
                        "TensorFlow",
                        "PyTorch",
                        "Natural Language Processing",
                        "Computer Vision"
                    ],

                    "Data & Analytics": [
                        "SQL", "Pandas", "NumPy",
                        "Data Analysis", "Statistics",
                        "Excel", "Power BI",
                        "Tableau", "Matplotlib",
                        "Data Visualization"
                    ],

                    "Development Tools": [
                        "Git", "GitHub", "Docker",
                        "Linux", "Flask", "Streamlit",
                        "REST API", "AWS", "Azure"
                    ],

                    "Web Development": [
                        "HTML", "CSS", "JavaScript"
                    ]
                }

                for category, category_skills in (
                    skill_categories.items()
                ):

                    detected = [
                        skill for skill in category_skills
                        if skill in resume_skills
                    ]

                    if detected:

                        with st.expander(
                            f"{category} ({len(detected)})"
                        ):

                            st.write(
                                ", ".join(detected)
                            )


                if resume_skills:

                    st.success(
                        f"Found {len(resume_skills)} skills"
                    )

                    st.write(
                        ", ".join(resume_skills)
                    )

                else:

                    st.warning(
                        "No technical skills detected "
                        "from your resume."
                    )

                # ----------------------------------
                # Extract job skills
                # ----------------------------------

                st.header("5. Internship Skills")

                job_skills = extract_skills(
                    job_description
                )

                if job_skills:

                    st.write(
                        ", ".join(job_skills)
                    )

                else:

                    st.warning(
                        "No recognised technical skills "
                        "found in the job description."
                    )

                # ----------------------------------
                # Compare skills
                # ----------------------------------

                st.header("6. Resume Compatibility")

                (
                    matched_skills,
                    missing_skills,
                    match_percentage
                ) = calculate_match(
                    resume_skills,
                    job_skills
                )

                # ----------------------------------
                # Recommended Internship Roles
                # ----------------------------------

                st.header("💼 Recommended Internship Roles")

                role_requirements = {
                    "Python Developer Intern": [
                        "Python", "Git", "SQL"
                    ],

                    "Data Analyst Intern": [
                        "Python", "SQL", "Pandas",
                        "NumPy", "Statistics",
                        "Data Analysis", "Excel"
                    ],

                    "Machine Learning Intern": [
                        "Python", "Machine Learning",
                        "Scikit-learn", "Statistics",
                        "Pandas", "NumPy"
                    ],

                    "AI Intern": [
                        "Python", "Artificial Intelligence",
                        "Machine Learning",
                        "Data Analysis"
                    ],

                    "Web Development Intern": [
                        "HTML", "CSS", "JavaScript",
                        "Python", "Git"
                    ]
                }

                role_scores = []

                resume_skill_set = set(resume_skills)

                for role, required_skills in (
                    role_requirements.items()
                ):

                    matched_role_skills = [
                        skill for skill in required_skills
                        if skill in resume_skill_set
                    ]

                    role_score = (
                        len(matched_role_skills)
                        / len(required_skills)
                    ) * 100

                    role_scores.append(
                        (
                            role,
                            round(role_score, 2),
                            matched_role_skills
                        )
                    )

                role_scores.sort(
                    key=lambda item: item[1],
                    reverse=True
                )

                for role, score, skills in (
                    role_scores[:3]
                ):

                    st.subheader(role)

                    st.progress(int(score))

                    st.write(
                        f"Role Skill Match: {score}%"
                    )

                    st.caption(
                        "Skills detected: "
                        + (
                            ", ".join(skills)
                            if skills
                            else "No matching skills detected"
                        )
                    )


                # ----------------------------------
                # Visual Skill Dashboard
                # ----------------------------------

                st.header("📊 Visual Skill Dashboard")

                if job_skills:

                    chart_data = {
                        "Category": [
                            "Matched Skills",
                            "Missing Skills"
                        ],
                        "Count": [
                            len(matched_skills),
                            len(missing_skills)
                        ]
                    }

                    st.bar_chart(
                        chart_data,
                        x="Category",
                        y="Count"
                    )

                    st.caption(
                        "This chart compares the skills "
                        "you have with the skills required."
                    )


                # ----------------------------------
                # Match score
                # ----------------------------------

                if job_skills:

                    st.metric(
                        label="Skill Match Score",
                        value=f"{match_percentage}%"
                    )

                    # ----------------------------------
                    # Match Score Interpretation
                    # ----------------------------------

                    if match_percentage >= 80:

                        st.success(
                            "Strong skill match! Your resume "
                            "covers most of the recognised "
                            "technical skills for this role."
                        )

                    elif match_percentage >= 50:

                        st.info(
                            "Moderate skill match. You have "
                            "a useful foundation, but improving "
                            "some missing skills could help."
                        )

                    else:

                        st.warning(
                            "Your current skill match is low. "
                            "Focus on the required skills and "
                            "build relevant projects."
                        )

                    if missing_skills:

                        st.write(
                            "Suggested next focus: "
                            + ", ".join(missing_skills[:3])
                        )

                    st.progress(
                        int(match_percentage)
                    )
                                        # ----------------------------------
                    # Quick Stats
                    # ----------------------------------

                    stat1, stat2, stat3 = st.columns(3)

                    with stat1:
                        st.metric(
                            "Matched",
                            len(matched_skills)
                        )

                    with stat2:
                        st.metric(
                            "To Learn",
                            len(missing_skills)
                        )

                    with stat3:
                        st.metric(
                            "Match Score",
                            f"{match_percentage}%"
                        )

                    st.caption(
                        "This score compares recognised "
                        "technical skills only. It is not "
                        "an actual hiring probability."
                    )

                # ----------------------------------
                # Matched skills
                # ----------------------------------

                st.subheader("✅ Matching Skills")

                if matched_skills:

                    st.write(
                        ", ".join(matched_skills)
                    )

                else:

                    st.write(
                        "No matching skills found yet."
                    )

                # ----------------------------------
                # Missing Skills
                # ----------------------------------

                st.subheader("📚 Skills to Improve")

                if missing_skills:

                    with st.container(border=True):

                        st.warning(
                            f"{len(missing_skills)} recognised "
                            "skills could strengthen your profile."
                        )

                        st.write(
                            ", ".join(missing_skills)
                        )

                elif job_skills:

                    st.success(
                        "You have all the recognised "
                        "skills listed in this job description!"
                    )
                # ----------------------------------
                # Learning recommendations
                # ----------------------------------

                # ----------------------------------
                # Resume Improvement Tips
                # ----------------------------------

                st.header("📝 Resume Improvement Tips")

                resume_lower = resume_text.lower()

                resume_tips = []

                if "@" not in resume_text:
                    resume_tips.append(
                        "Add a professional email address "
                        "to your resume."
                    )

                if "github" not in resume_lower:
                    resume_tips.append(
                        "Add your GitHub profile to showcase "
                        "your coding projects."
                    )

                if "linkedin" not in resume_lower:
                    resume_tips.append(
                        "Add your LinkedIn profile."
                    )

                if "project" not in resume_lower:
                    resume_tips.append(
                        "Include a Projects section with "
                        "your academic or personal projects."
                    )

                if "education" not in resume_lower:
                    resume_tips.append(
                        "Add an Education section with "
                        "your degree and university."
                    )

                if "experience" not in resume_lower:
                    resume_tips.append(
                        "If you have relevant experience, "
                        "add an Experience section. You can "
                        "also include workshops or volunteering."
                    )

                if resume_tips:

                    for tip in resume_tips:
                        st.write("• " + tip)

                else:

                    st.success(
                        "Your resume includes several "
                        "important sections. Keep it updated!"
                    )

                st.header("7. Your Learning Roadmap")

                if job_skills:

                    recommendations = (
                        get_learning_recommendations(
                            missing_skills
                        )
                    )

                    if recommendations:

                        for skill, tasks in (
                            recommendations.items()
                        ):

                            with st.expander(
                                f"Learn {skill}"
                            ):

                                for task in tasks:

                                    st.write(
                                        f"• {task}"
                                    )

                    else:

                        st.success(
                            "No missing skills! Keep practising "
                            "and building projects."
                        )

                else:

                    st.info(
                        "Add recognised technical skills "
                        "to the internship description "
                        "to generate a learning roadmap."
                    )

                # ----------------------------------
                # Final message
                # ----------------------------------

                st.divider()

                st.info(
                    "SkillMatch AI analysis completed! "
                    "Your resume has been compared "
                    "with the internship requirements."
                )

                # ----------------------------------
                # Download Analysis Report
                # ----------------------------------

                st.subheader("8. Download Your Report")

                
                report_lines = [
                    "SKILLMATCH AI",
                    "PERSONAL RESUME & CAREER ANALYSIS REPORT",
                    "=" * 50,
                    "",
                    "REPORT SUMMARY",
                    "-" * 50,
                    f"Overall Skill Match Score: {match_percentage}%",
                    f"Recognised Resume Skills: {len(resume_skills)}",
                    f"Matched Skills: {len(matched_skills)}",
                    f"Skills to Improve: {len(missing_skills)}",
                    "",
                    "ABOUT THIS SCORE",
                    "This score compares recognised technical skills",
                    "in your resume with skills found in the job description.",
                    "It is not a hiring probability or guarantee.",
                    "",
                    "RESUME SKILLS",
                    "-" * 50,
                    ", ".join(resume_skills) or "None detected",
                    "",
                    "SKILLS REQUIRED BY THE ROLE",
                    "-" * 50,
                    ", ".join(job_skills) or "None detected",
                    "",
                    "MATCHED SKILLS",
                    "-" * 50,
                    ", ".join(matched_skills) or "None",
                    "",
                    "SKILLS TO IMPROVE",
                    "-" * 50,
                    ", ".join(missing_skills) or "None",
                    "",
                    "RECOMMENDED INTERNSHIP ROLES",
                    "-" * 50,
                ]

                for role, skills in role_requirements.items():

                    role_matches = [
                        skill for skill in skills
                        if skill in resume_skills
                    ]

                    role_score = (
                        int(len(role_matches) / len(skills) * 100)
                        if skills
                        else 0
                    )

                    report_lines.append(
                        f"{role}: {role_score}% skill match"
                    )

                report_lines.extend([
                    "",
                    "LEARNING ROADMAP",
                    "-" * 50,
                ])

                for skill in missing_skills:

                    report_lines.append(
                        f"- Learn and practise {skill}"
                    )

                if not missing_skills:

                    report_lines.append(
                        "No recognised missing skills identified."
                    )

                report_lines.extend([
                    "",
                    "RESUME IMPROVEMENT TIPS",
                    "-" * 50,
                ])

                for tip in resume_tips:

                    report_lines.append(
                        "- " + tip
                    )

                if not resume_tips:

                    report_lines.append(
                        "Your resume passed the basic checklist."
                    )

                report_lines.extend([
                    "",
                    "=" * 50,
                    "Generated by SkillMatch AI",
                    "AI Career Companion",
                ])


                report_text = "\n".join(report_lines)

                st.download_button(
                    label="📥 Download Analysis Report",
                    data=report_text,
                    file_name="SkillMatch_AI_Report.txt",
                    mime="text/plain"
                )


        except Exception as error:

            st.error(
                f"An error occurred while analysing "
                f"your resume: {error}"
            )
