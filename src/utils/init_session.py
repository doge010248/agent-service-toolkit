import streamlit as st
import logging

logger = logging.getLogger()
def init_session():
    logger.critical("INIT SESSION")
    if 'authenticated' not in st.session_state:
        st.session_state['authenticated'] = False
    if 'page' not in st.session_state:
        st.session_state['page'] = 'login'
    if 'guest_mode' not in st.session_state:
        st.session_state['guest_mode'] = False
    if 'verifying' not in st.session_state:
        st.session_state['verifying'] = False
    if 'email' not in st.session_state:
        st.session_state['email'] = ""
    if 'cur_user' not in st.session_state:
        st.session_state['cur_user'] = ""
    if 'password' not in st.session_state:
        st.session_state['password'] = ""
    if 'password' not in st.session_state:
        st.session_state['thread_id'] = ""
    if 'extra_input_params' not in st.session_state:
        st.session_state['extra_input_params'] = {}
    if 'history_chats' not in st.session_state:
        st.session_state['history_chats'] = []
    if 'current_chat_index' not in st.session_state:
        st.session_state['current_chat_index'] = 0

    

def reset_session():
    st.session_state['authenticated'] = False
    st.session_state['page'] = 'login'
    st.session_state['cur_user'] = ''
    st.session_state['guest_mode'] = False
    st.session_state['verifying'] = False
    st.session_state['email'] = ""
    st.session_state['password'] = ""
    st.session_state['thread_id'] = ""
    st.session_state['history_chats'] = []
    st.session_state['current_chat_index'] = 0
    if "extra_input_params" not in st.session_state:
        st.session_state['extra_input_params'] = {}

    for input_param in st.session_state['extra_input_params'].keys():
        if input_param not in st.session_state:
            st.session_state[input_param] = None
