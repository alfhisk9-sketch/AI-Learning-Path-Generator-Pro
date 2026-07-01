import streamlit as st

from services.gemini_service import generate_learning_path
from services.youtube_service import search_youtube

from components.hero import show_hero
from components.stats import show_stats
from components.video_card import show_video_card
from components.footer import show_footer


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Learning Path Generator Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# Load CSS
# --------------------------------------------------
def load_css():
    with open("styles/style.css") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# --------------------------------------------------
# Hero Section
# --------------------------------------------------
show_hero()


# --------------------------------------------------
# Sidebar
# --------------------------------------------------
with st.sidebar:

    st.title("⚙️ Configuration")

    st.divider()

    difficulty = st.selectbox(
        "🎯 Difficulty Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    days = st.slider(
        "📅 Study Duration (Days)",
        min_value=1,
        max_value=90,
        value=30
    )

    st.divider()

    st.success("✅ Gemini AI Connected")

    st.success("✅ YouTube API Connected")

    st.info("📄 PDF Export\nComing Soon")

    st.info("💾 Save History\nComing Soon")

    st.info("📊 Analytics Dashboard\nComing Soon")

    st.info("🌙 Dark Mode\nComing Soon")


# --------------------------------------------------
# Statistics Dashboard
# --------------------------------------------------
show_stats(days, difficulty)

st.write("")


# --------------------------------------------------
# User Input
# --------------------------------------------------
goal = st.text_area(
    "📝 What do you want to learn?",
    placeholder="Example: Learn Python for AI in 30 Days",
    height=140
)


# --------------------------------------------------
# Generate Button
# --------------------------------------------------
generate = st.button(
    "🚀 Generate Learning Path",
    use_container_width=True,
    type="primary"
)


# --------------------------------------------------
# Generate Roadmap
# --------------------------------------------------
if generate:

    if not goal.strip():

        st.warning("⚠ Please enter your learning goal.")

    else:

        with st.spinner("🤖 Gemini AI is generating your personalized roadmap..."):

            roadmap = generate_learning_path(
                goal,
                days,
                difficulty
            )

        with st.spinner("🎥 Searching YouTube for the best learning resources..."):

            videos = search_youtube(goal)

        st.success("🎉 Learning Path Generated Successfully!")

        st.divider()

        roadmap_tab, video_tab = st.tabs(
            [
                "📚 Learning Roadmap",
                "🎥 Recommended Videos"
            ]
        )

        # ------------------------------------------
        # Roadmap
        # ------------------------------------------
        with roadmap_tab:

            st.markdown(roadmap)

        # ------------------------------------------
        # Videos
        # ------------------------------------------
        with video_tab:

            if videos:

                st.metric(
                    "Videos Found",
                    len(videos)
                )

                st.write("")

                for video in videos:

                    show_video_card(video)

            else:

                st.warning(
                    "No relevant YouTube videos were found."
                )


# --------------------------------------------------
# Footer
# --------------------------------------------------
show_footer()