# The Gaming Journey — Browser Version

This folder contains a browser-playable version of the original Python story.

## Run it on your computer

1. Install Python 3 if you do not already have it.
2. Open Terminal and navigate into this folder.
3. Install the dependencies:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

4. Start the website:

   ```bash
   python3 -m streamlit run app.py
   ```

5. Your browser should open automatically. If it does not, Terminal will show a local address (usually http://localhost:8501).

## Publish it so other people can play

The easiest route is Streamlit Community Cloud:

1. Create a GitHub account at https://github.com/.
2. Create a new public repository.
3. Upload `app.py`, `game.py`, and `requirements.txt` from this folder.
4. Go to https://share.streamlit.io/ and sign in with GitHub.
5. Choose **Create app**, select your repository, and set the main file path to `app.py`.
6. Deploy. Streamlit will give you a shareable web address.

Players only need a modern web browser. They do not need Python.

## Notes

- `game.py` is your original story script; its story text, choices, branches, and endings are kept intact.
- `app.py` provides the browser interface and converts the original numbered prompts into clickable buttons.
- This first browser conversion replays the script from the beginning whenever a player makes a choice. It is suitable for this small, single-player story, but a later version could be refactored into a more conventional web app.
