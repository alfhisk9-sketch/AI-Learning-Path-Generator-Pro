import streamlit as st


def show_footer():

    st.markdown(
        """
        <hr>

        <center>

        Built with ❤️ using

        <b>Google Gemini AI</b> •
        <b>Streamlit</b> •
        <b>YouTube Data API</b>

        </center>

        """,
        unsafe_allow_html=True
    )