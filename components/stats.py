import streamlit as st


def show_stats(days, difficulty):

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "📅 Duration",
            f"{days} Days"
        )

    with c2:
        st.metric(
            "🎯 Level",
            difficulty
        )

    with c3:
        st.metric(
            "🤖 AI",
            "Gemini"
        )

    with c4:
        st.metric(
            "⚡ Status",
            "Ready"
        )