import streamlit as st


def show_video_card(video):

    col1, col2 = st.columns([1, 2])

    with col1:

        st.image(
            video["thumbnail"],
            use_container_width=True
        )

    with col2:

        st.subheader(video["title"])

        st.caption(
            f"📺 {video['channel']}"
        )

        st.link_button(
            "▶ Watch on YouTube",
            video["url"],
            use_container_width=True
        )

    st.divider()