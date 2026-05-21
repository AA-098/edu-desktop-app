import streamlit as st
from googleapiclient.discovery import build
import wikipedia
import warnings

# ======================================================
# CLEAN SETTINGS
# ======================================================
warnings.filterwarnings("ignore")
st.set_option('client.showErrorDetails', False)

# ======================================================
# YOUTUBE API KEY
# ======================================================
YOUTUBE_API_KEY = "AIzaSyAAxCWDi9UikKJoMIdMBCKjYMu51MoZSV0"

youtube = build(
    "youtube",
    "v3",
    developerKey=YOUTUBE_API_KEY
)

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="Edu Desktop App",
    layout="wide"
)

# ======================================================
# CSS (ICON STYLE)
# ======================================================
st.markdown("""
<style>

[data-testid="stStatusWidget"] {
    visibility: hidden;
}

.block-container {
    padding-top: 1rem;
}

.small-video iframe {
    width: 100%;
    height: 200px;
    border-radius: 12px;
}

.note-icon button {
    width: 100%;
    height: 90px;
    border-radius: 15px;
    font-size: 15px;
    background-color: #eef3ff;
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# SESSION STATE
# ======================================================
if "notes" not in st.session_state:
    st.session_state.notes = []

if "opened_note" not in st.session_state:
    st.session_state.opened_note = None

# ======================================================
# TITLE
# ======================================================
st.title("📚 Edu Desktop App by Aarav")

# ======================================================
# LAYOUT
# ======================================================
notes_col, youtube_col, wiki_col = st.columns(3)

# ======================================================
# NOTES SECTION
# ======================================================
with notes_col:

    st.header("📝 Notes")

    title = st.text_input("Note Title")
    content = st.text_area("Write Note", height=180)

    if st.button("💾 Save Note"):
        if title and content:
            st.session_state.notes.append({
                "title": title,
                "content": content
            })
            st.success("Saved!")

    st.markdown("---")
    st.subheader("📁 Notes Icons")

    cols = st.columns(3)

    for i, note in enumerate(st.session_state.notes):

        with cols[i % 3]:

            if st.button(f"📄 {note['title']}", key=f"open_{i}"):
                st.session_state.opened_note = i

# ======================================================
# OPEN NOTE WINDOW + DELETE OPTION
# ======================================================
if st.session_state.opened_note is not None:

    idx = st.session_state.opened_note
    note = st.session_state.notes[idx]

    st.markdown("## 📖 Opened Note")
    st.info(note["title"])
    st.write(note["content"])

    col1, col2 = st.columns(2)

    # CLOSE BUTTON
    with col1:
        if st.button("❌ Close"):
            st.session_state.opened_note = None

    # DELETE BUTTON
    with col2:
        if st.button("🗑️ Delete Note"):
            st.session_state.notes.pop(idx)
            st.session_state.opened_note = None
            st.success("Note Deleted!")

# ======================================================
# YOUTUBE SECTION
# ======================================================
with youtube_col:

    st.header("🎥 YouTube Learning")

    query = st.text_input("Search Videos", "Python Programming")
    max_results = st.slider("Videos", 1, 6, 3)

    request = youtube.search().list(
        q=query,
        part="snippet",
        type="video",
        maxResults=max_results
    )

    response = request.execute()

    for item in response["items"]:

        title = item["snippet"]["title"]
        video_id = item["id"]["videoId"]

        st.write("###", title)

        st.markdown(f"""
        <div class="small-video">
            <iframe src="https://www.youtube.com/embed/{video_id}"
            frameborder="0" allowfullscreen></iframe>
        </div>
        """, unsafe_allow_html=True)

# ======================================================
# WIKIPEDIA SECTION
# ======================================================
with wiki_col:

    st.header("🌍 Wikipedia")

    topic = st.text_input("Search Topic", "Artificial Intelligence")

    try:
        summary = wikipedia.summary(topic, sentences=4)
        st.write(summary)
    except:
        st.error("No result found")
