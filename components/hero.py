import streamlit as st


def show_hero():

    st.markdown(
        """
        <div class="hero-box">

            <h1>
            🎓 AI Learning Path Generator Pro
            </h1>

            <p>
            Generate personalized learning roadmaps powered by
            <b>Google Gemini AI</b> and discover the best YouTube resources.
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )