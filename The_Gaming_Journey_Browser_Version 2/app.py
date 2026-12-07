import builtins
import contextlib
import io
import re
import runpy
from pathlib import Path

import streamlit as st


GAME_FILE = Path(__file__).parent / "game.py"


class WaitingForInput(Exception):
    def __init__(self, prompt):
        self.prompt = prompt


def run_until_next_input(answers):
    """Replay the original script with saved answers until it needs the next choice."""
    output = io.StringIO()
    answer_index = 0
    original_input = builtins.input

    def scripted_input(prompt=""):
        nonlocal answer_index
        if answer_index < len(answers):
            answer = answers[answer_index]
            answer_index += 1
            return answer
        raise WaitingForInput(prompt)

    try:
        builtins.input = scripted_input
        with contextlib.redirect_stdout(output):
            runpy.run_path(str(GAME_FILE), run_name="__main__")
        return output.getvalue(), None
    except WaitingForInput as waiting:
        return output.getvalue(), waiting.prompt
    finally:
        builtins.input = original_input


def latest_numbered_options(transcript):
    """Find the final numbered option list printed by the original game."""
    lines = transcript.rstrip().splitlines()
    found = []
    for line in reversed(lines):
        match = re.match(r"^\s*(\d+)\.\s+(.*)$", line)
        if not match:
            if found:
                break
            continue
        found.append((int(match.group(1)), match.group(2).strip()))
    found.reverse()
    return [label for _, label in found]


def make_links_clickable(text):
    # Keep the original story text; make its research URLs clickable in the browser.
    return re.sub(
        r"(?<!\()(?<!\[)(https?://[^\s]+)",
        lambda m: f"[{m.group(1)}]({m.group(1)})",
        text,
    )


st.set_page_config(
    page_title="The Gaming Journey",
    page_icon="🎮",
    layout="centered",
)

st.markdown(
    """
    <style>
      .stApp {
        background:
          radial-gradient(circle at 12% 8%, rgba(163, 119, 206, .13), transparent 30%),
          radial-gradient(circle at 90% 30%, rgba(91, 158, 155, .12), transparent 28%);
      }
      .block-container { max-width: 850px; padding-top: 3rem; padding-bottom: 4rem; }
      .story-card {
        background: rgba(255,255,255,.045);
        border: 1px solid rgba(128,128,128,.25);
        border-radius: 16px;
        padding: 1.5rem 1.6rem;
        line-height: 1.8;
        margin: .7rem 0 1.4rem 0;
      }
      .eyebrow {
        letter-spacing: .16em;
        text-transform: uppercase;
        font-size: .75rem;
        opacity: .7;
      }
      div.stButton > button {
        width: 100%;
        min-height: 3rem;
        border-radius: 11px;
        text-align: left;
        white-space: normal;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

if "answers" not in st.session_state:
    st.session_state.answers = []
if "finished" not in st.session_state:
    st.session_state.finished = False

with st.sidebar:
    st.markdown("### 🎮 The Gaming Journey")
    st.caption("A choose-your-own-adventure story about gender and gaming.")
    st.markdown("---")
    st.write(f"Choices made: **{sum(1 for a in st.session_state.answers if a != '')}**")
    if st.button("↻ Restart story", use_container_width=True):
        st.session_state.answers = []
        st.session_state.finished = False
        st.rerun()
    st.markdown("---")
    st.caption("Your choices shape the story. There are no right or wrong endings.")

st.markdown('<div class="eyebrow">A choose-your-own-adventure story</div>', unsafe_allow_html=True)
st.title("The Gaming Journey")
st.markdown(
    "Growing up with video games means discovering new worlds, finding communities, "
    "and sometimes realizing that not everyone thinks gaming is meant for you."
)

transcript, next_prompt = run_until_next_input(st.session_state.answers)

st.markdown("---")
st.markdown("### Your story")
st.markdown(
    '<div class="story-card">' + make_links_clickable(transcript).replace("\n", "  \n") + "</div>",
    unsafe_allow_html=True,
)

if next_prompt is None:
    st.success("You reached the end. Thank you for playing!")
    if st.button("Play again", type="primary", use_container_width=True):
        st.session_state.answers = []
        st.session_state.finished = False
        st.rerun()
else:
    st.markdown("### Your choice")
    if "Press ENTER to continue" in next_prompt:
        if st.button("Continue →", type="primary", use_container_width=True):
            st.session_state.answers.append("")
            st.rerun()
    else:
        options = latest_numbered_options(transcript)
        if not options:
            st.error(
                "The game reached a prompt, but its choices could not be read. "
                "Please let the game creator know."
            )
        else:
            for index, option in enumerate(options, start=1):
                if st.button(option, key=f"choice_{len(st.session_state.answers)}_{index}"):
                    st.session_state.answers.append(str(index))
                    st.rerun()

st.markdown("---")
st.caption("The Gaming Journey · Interactive story")
