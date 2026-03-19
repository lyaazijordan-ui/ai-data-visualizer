# app/auth.py
import streamlit as st
from google_auth_oauthlib.flow import Flow
import requests
import os

# These will come from Streamlit Cloud secrets
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI")

SCOPES = ["openid", "https://www.googleapis.com/auth/userinfo.email", 
          "https://www.googleapis.com/auth/userinfo.profile"]

def login():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
        st.session_state.user_email = None
        st.session_state.user_name = None

    if not st.session_state.logged_in:
        st.title("Login with Google")

        # Check if Google sent a code
        params = st.experimental_get_query_params()
        if "code" in params:
            code = params["code"][0]

            flow = Flow.from_client_config(
                client_config={
                    "web": {
                        "client_id": GOOGLE_CLIENT_ID,
                        "client_secret": GOOGLE_CLIENT_SECRET,
                        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                        "token_uri": "https://oauth2.googleapis.com/token",
                    }
                },
                scopes=SCOPES,
                redirect_uri=REDIRECT_URI,
            )
            flow.fetch_token(code=code)
            creds = flow.credentials

            # Get user info
            session = requests.Session()
            session.headers.update({"Authorization": f"Bearer {creds.token}"})
            userinfo = session.get("https://www.googleapis.com/oauth2/v2/userinfo").json()

            st.session_state.logged_in = True
            st.session_state.user_email = userinfo.get("email")
            st.session_state.user_name = userinfo.get("name")
            st.experimental_rerun()

        else:
            auth_url = (
                "https://accounts.google.com/o/oauth2/v2/auth"
                f"?client_id={GOOGLE_CLIENT_ID}"
                "&response_type=code"
                f"&scope={' '.join(SCOPES)}"
                f"&redirect_uri={REDIRECT_URI}"
            )
            st.markdown(f"[Login with Google]({auth_url})")
        return False
    return True

def logout():
    if st.session_state.get("logged_in", False):
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.user_email = None
            st.session_state.user_name = None
            st.experimental_rerun()