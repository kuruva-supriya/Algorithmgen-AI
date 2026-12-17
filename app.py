import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# =========================================================
# LOAD API KEY
# =========================================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY not found. Please check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AlgoGen AI",
    page_icon="🧠",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* =====================================================
       MAIN TITLE
       ===================================================== */

    .algogen-title {
        text-align: center;
        font-size: 60px;
        font-weight: 800;
        margin-top: 5px;
        margin-bottom: 5px;
        background: linear-gradient(90deg, #7C3AED, #2563EB);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -1px;
    }

    /* =====================================================
       SUBTITLE
       ===================================================== */

    .algogen-subtitle {
        text-align: center;
        font-size: 21px;
        font-weight: 500;
        color: #667085;
        margin-bottom: 32px;
    }

    /* =====================================================
       LEARNING MODE TITLE
       ===================================================== */

    .learning-title {
        text-align: center;
        font-size: 28px;
        font-weight: 700;
        margin-top: 28px;
        margin-bottom: 20px;
        background: linear-gradient(90deg, #7C3AED, #2563EB);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    /* =====================================================
       BUTTON BASE STYLE
       ===================================================== */

    div.stButton > button {
        border-radius: 14px !important;
        min-height: 58px !important;
        font-size: 17px !important;
        font-weight: 600 !important;
        border: none !important;
        color: white !important;
        background: linear-gradient(
            90deg,
            #7C3AED 0%,
            #2563EB 100%
        ) !important;
        box-shadow: 0px 4px 12px rgba(79, 70, 229, 0.18);
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0px 8px 20px rgba(79, 70, 229, 0.28);
    }

    /* =====================================================
       TEXT AREA
       ===================================================== */

    div[data-testid="stTextArea"] textarea {
        border-radius: 12px !important;
        border: 1px solid #D0D5DD !important;
    }

    div[data-testid="stTextArea"] textarea:focus {
        border: 2px solid #6366F1 !important;
        box-shadow: 0 0 0 1px #6366F1 !important;
    }

    /* =====================================================
       SUCCESS BOX
       ===================================================== */

    .success-box {
        padding: 20px;
        border-radius: 14px;
        background: linear-gradient(
            90deg,
            #ECFDF3,
            #DFF7EA
        );
        color: #027A48;
        border: 1px solid #ABEFC6;
        text-align: center;
        font-weight: 600;
        font-size: 18px;
        margin-top: 10px;
    }

    /* =====================================================
       OUTPUT CONTAINERS
       ===================================================== */

    .ai-output {
        line-height: 1.7;
    }

    /* =====================================================
       SUBHEADINGS
       ===================================================== */

    h2, h3 {
        color: #30344A;
    }

    /* =====================================================
       FOOTER
       ===================================================== */

    .footer {
        text-align: center;
        color: #667085;
        font-size: 15px;
        margin-top: 35px;
        padding: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# SESSION STATE
# =========================================================

if "mode" not in st.session_state:
    st.session_state.mode = "analysis"

if "problem" not in st.session_state:
    st.session_state.problem = ""

if "analysis_response" not in st.session_state:
    st.session_state.analysis_response = ""

# =========================================================
# TITLE
# =========================================================

st.markdown(
    '<div class="algogen-title">🧠 AlgoGen AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="algogen-subtitle">'
    'From problem statement to algorithmic thinking'
    '</div>',
    unsafe_allow_html=True
)

# =========================================================
# PROBLEM INPUT
# =========================================================

problem = st.text_area(
    "💻 Paste your coding problem",
    height=220,
    placeholder="Paste any LeetCode or coding interview problem here..."
)

# =========================================================
# ANALYZE PROBLEM
# =========================================================

if st.button("🚀 Analyze Problem", use_container_width=True):

    if problem.strip() == "":
        st.warning("Please paste a coding problem first.")

    else:

        st.session_state.problem = problem
        st.session_state.mode = "analysis"

        analyze_prompt = f"""
You are a DSA problem classification expert.

Analyze ONLY the structure of this coding problem.

Do NOT solve the problem.
Do NOT give code.
Do NOT give step-by-step solution.
Do NOT give time complexity.
Do NOT give space complexity.

Return exactly in this format:

**Recommended Algorithm:**
Answer

**Pattern:**
Answer

**Difficulty:**
Easy / Medium / Hard

**Interview Frequency:**
Low / Medium / High

**Why this pattern:**

- Short reason
- Short reason

**Recognition Signals:**

- Short signal
- Short signal
- Short signal

**What to Notice:**

- Short point
- Short point

Keep the answer under 120 words.

Problem:
{problem}
"""

        with st.spinner("🧠 Analyzing problem..."):

            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=analyze_prompt
            )

            text = response.text

        st.session_state.analysis_response = text

        st.markdown(
            '<div class="success-box">'
            '✅ Analysis completed successfully!'
            '</div>',
            unsafe_allow_html=True
        )

# =========================================================
# MODE SELECTION
# =========================================================

st.markdown(
    '<div class="learning-title">✨ Choose Learning Mode</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:

    if st.button(
        "🎯 Optimal Solution",
        use_container_width=True
    ):

        st.session_state.mode = "optimal"

with col2:

    if st.button(
        "🎤 Interview Focused",
        use_container_width=True
    ):

        st.session_state.mode = "interview"

with col3:

    if st.button(
        "⚡ Fast Revision",
        use_container_width=True
    ):

        st.session_state.mode = "revision"

# =========================================================
# OUTPUT
# =========================================================

if st.session_state.problem:

    # =====================================================
    # ANALYSIS MODE
    # =====================================================

    if st.session_state.mode == "analysis":

        st.markdown(
            '<div class="mode-analysis-marker"></div>',
            unsafe_allow_html=True
        )

        st.subheader("📊 Problem Dashboard")

        with st.container(border=True):

            st.markdown(
                '<div class="ai-output">',
                unsafe_allow_html=True
            )

            st.markdown(
                st.session_state.analysis_response
            )

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

    # =====================================================
    # OPTIMAL SOLUTION
    # =====================================================

    elif st.session_state.mode == "optimal":

        st.markdown(
            '<div class="mode-optimal-marker"></div>',
            unsafe_allow_html=True
        )

        optimal_prompt = f"""
You are an expert DSA problem-solving teacher.

Solve this coding problem using the most optimal approach.

This section is ONLY about solving the problem.

Do NOT repeat problem classification.
Do NOT give interview advice.
Do NOT give memory tricks.

Return exactly in this format:

**Recommended Algorithm:**
Answer

**Pattern to Use:**
Answer

**Core Idea:**
Explain the central idea in 2-3 sentences.

**Why This Approach:**

- Reason 1
- Reason 2
- Reason 3

**Step-by-Step Algorithm:**

1. First step
2. Second step
3. Third step
4. Fourth step
5. Fifth step
6. Sixth step

**Edge Cases:**

- Edge case 1
- Edge case 2
- Edge case 3
- Edge case 4

**Time Complexity:**
Answer

**Space Complexity:**
Answer

Keep the answer under 300 words.

Problem:
{st.session_state.problem}
"""

        with st.spinner("🎯 Generating optimal solution..."):

            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=optimal_prompt
            )

            text = response.text

        st.subheader("🎯 Optimal Solution")

        with st.container(border=True):

            st.markdown(
                '<div class="ai-output">',
                unsafe_allow_html=True
            )

            st.markdown(text)

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

    # =====================================================
    # INTERVIEW MODE
    # =====================================================

    elif st.session_state.mode == "interview":

        st.markdown(
            '<div class="mode-interview-marker"></div>',
            unsafe_allow_html=True
        )

        interview_prompt = f"""
You are a technical interview coach.

Help the candidate explain this DSA problem clearly.

Do NOT give the full solution.
Do NOT give code.
Do NOT repeat the step-by-step algorithm.

Return exactly:

**How I Recognized It:**
2 short sentences.

**30-Second Explanation:**
A natural answer the candidate can speak.

**Key Insight:**
1 short point.

**Common Mistake:**
1 short point.

**Follow-Up Questions:**

1. One likely question.
2. One harder question.

**Interview Tip:**
1 short point.

Keep under 130 words.

Problem:
{st.session_state.problem}
"""

        with st.spinner("🎤 Preparing interview answer..."):

            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=interview_prompt
            )

            text = response.text

        st.subheader("🎤 Interview Focus")

        with st.container(border=True):

            st.markdown(
                '<div class="ai-output">',
                unsafe_allow_html=True
            )

            st.markdown(text)

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

    # =====================================================
    # FAST REVISION
    # =====================================================

    elif st.session_state.mode == "revision":

        st.markdown(
            '<div class="mode-revision-marker"></div>',
            unsafe_allow_html=True
        )

        revision_prompt = f"""
Create a last-minute DSA revision card.

Do NOT explain the complete solution.
Do NOT give step-by-step instructions.
Do NOT give interview questions.

Return exactly:

**Algorithm:**
Answer

**Pattern:**
Answer

**When to Use:**
Answer

**Key Insight:**
Answer

**Time:**
Answer

**Space:**
Answer

**3 Interview Keywords:**
Keyword 1, Keyword 2, Keyword 3

**Memory Trick:**
Answer

Keep the entire answer under 80 words.

Use short phrases, not long explanations.

Problem:
{st.session_state.problem}
"""

        with st.spinner("⚡ Creating revision sheet..."):

            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=revision_prompt
            )

            text = response.text

        st.subheader("⚡ Fast Revision")

        with st.container(border=True):

            st.markdown(
                '<div class="ai-output">',
                unsafe_allow_html=True
            )

            st.markdown(text)

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

# =========================================================
# FOOTER
# =========================================================

st.markdown(
    '<div class="footer">'
    '🧠 AlgoGen AI • Algorithm Thinking Coach'
    '</div>',
    unsafe_allow_html=True
)