import logging
from pathlib import Path

import streamlit as st
from utils.db_handler import authenticate_user
import time
logger = logging.getLogger("streamlit_app")

# Pages
def login_page(guest_mode=False):
    with st.empty().container(border=True):
        col1, _, col2 = st.columns([1, 1, 10])

        # with col1:
        #     st.write("")
        #     st.write("")
        #     # st.video("data/demo.mp4", autoplay=True, loop=True, muted=True)
        #     image_1 = Image.open('data/demo.png')
        #     logging.warning(image_1)
        #
        #     #st.image(image_1)

        with col2:
            st.title("Login Page")

            email = st.text_input("E-mail")
            password = st.text_input("Password", type="password")
            _, bt1, bt2 = st.columns([2, 1, 1])

            with bt1:
                if st.button("Login"):
                    time.sleep(2)
                    if not (email and password):
                        st.error("Please provide email and password")
                    else:
                        check_result, response = authenticate_user(email, password)
                        if check_result:
                            st.session_state['authenticated'] = True
                            st.session_state['page'] = 'app'
                            logger.info(f"response = ")
                            st.session_state['cur_user'] = f"{response['email']}"
                            st.rerun()
                        else:
                            st.error("Invalid login credentials")
            with bt2:
                if st.button("Sign Up"):
                    st.session_state['page'] = 'signup'
                    st.rerun()


