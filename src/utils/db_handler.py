import datetime
import sys
import traceback
from time import sleep
from typing import Tuple, List, Optional

import streamlit as st
from dotenv import load_dotenv
import os
import bcrypt
import logging
import requests

logger = logging.getLogger()
load_dotenv()

BACKEND_API_URL = f"http://{os.getenv("HOST", "0.0.0.0")}:{os.getenv("PORT", 8080)}"


def PrintExceptions(e):
    error_class = e.__class__.__name__  # 取得錯誤類型
    detail = ""
    if e.args and bool(e.args):
        detail = e.args[0]  # 取得詳細內容
    cl, exc, tb = sys.exc_info()  # 取得Call Stack
    lastCallStacks = traceback.extract_tb(tb)  # 取得Call Stack的最後一筆資料

    errMsg = str(detail) + "\n"
    for lastCallStack in reversed(lastCallStacks):
        fileName = lastCallStack[0]  # 取得發生的檔案名稱
        lineNum = lastCallStack[1]  # 取得發生的行號
        funcName = lastCallStack[2]  # 取得發生的函數名稱
        errMsg += f"File '{fileName}', line {lineNum}, in {funcName}: [{error_class}] \n"

    return errMsg


def exec_api(
        url_name="",
        req_type="",
        extend="",
        input_data={},
        retry_time=5,
        print_response=True,
        raise_error=True,
):
    base_url = BACKEND_API_URL
    status_code = None
    response = None
    if not base_url:
        logging.error(f"Invalid url_name: {url_name}")
    else:
        url = base_url + extend
        logging.info(f"{req_type}, {url}")
        while retry_time > 0:
            try:
                logging.info(f"{extend}, input_data: {input_data}")
                if req_type.lower() == "post":
                    x = requests.post(url, json=input_data, timeout=60, verify=False)
                elif req_type.lower() == "get":
                    x = requests.get(url, timeout=60, verify=False)
                elif req_type.lower() == "put":
                    x = requests.put(url, json=input_data, timeout=60, verify=False)
                elif req_type.lower() == "delete":
                    x = requests.delete(url, json=input_data, timeout=60, verify=False)
                # check status code for response received
                # success code - 200
                status_code = x.status_code

                response = x.json()

                if print_response:
                    logging.info(f"{extend}, status_code: {status_code}, response: {response}")
                else:
                    logging.info(f"{extend}, status_code: {status_code}")
                break

            except Exception as e:
                err_msg = [
                    f"At Date Time : {datetime.datetime.now().strftime('%Y-%m-%d-%H-%M')}",
                    f"Error occur when {req_type} {url}",
                    "Error MSG :",
                    PrintExceptions(e),
                ]
                # print(err_msg)
                logging.error(err_msg)
                retry_time -= 1
                if retry_time == 0 and raise_error is True:
                    raise e
                sleep(5)
    return status_code, response


def verify_duplicate_user(email):
    extend = f"/user/{email}"
    status_code, response = exec_api(
        url_name="", extend=extend, req_type="get"
    )

    return status_code != 404


def authenticate_user(email, password) -> Tuple[bool, dict]:
    extend = f"/user/{email}"
    status_code, response = exec_api(
        url_name="", extend=extend, req_type="get"
    )
    if status_code == 404:
        return False, response
    stored_hashed_password = response[0]['hash_password']
    # Compare the provided password with the stored hashed password
    check_result = bcrypt.checkpw(password.encode(), stored_hashed_password.encode())
    return check_result, response[0]


def save_user(email, password):
    extend = "/user"

    # Hash the password before saving
    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode('utf-8')
    logger.info(f"{hashed_password = }")
    input_data = {
        "email": email,
        "hash_pwd": hashed_password
    }

    status_code, response = exec_api(
        url_name="", extend=extend, req_type="post", input_data=input_data
    )  # Add extra input params to the columns and values lists
    if status_code != 200:
        logger.warning(f"{response['detail']}")
    else:
        logger.info(f"User {email} Signed Up Successfully!")
        logger.info(f"User ID: {response['user_id']}")
    return status_code == 200


def save_user_thread(email, thread_id):
    extend = "/user/threads"

    # Hash the password before saving
    input_data = {
        "email": email,
        "thread_id": thread_id
    }
    status_code, response = exec_api(
        url_name="", extend=extend, req_type="post", input_data=input_data
    )  # Add extra input params to the columns and values lists
    if status_code != 200:
        logger.warning(f"{response['detail']}")
    else:
        logger.info(f"User chat thread {thread_id} added Successfully")
    return status_code == 200

def delete_user_thread(email, thread_id):
    extend = "/user/threads"

    # Hash the password before saving
    input_data = {
        "email": email,
        "thread_id": thread_id
    }
    status_code, response = exec_api(
        url_name="", extend=extend, req_type="delete", input_data=input_data
    )  # Add extra input params to the columns and values lists
    if status_code != 200:
        logger.warning(f"{response['detail']}")
    else:
        logger.info(f"User chat thread {thread_id} added Successfully")
    return status_code == 200


def get_user_threads(email) -> Optional[List[dict]]:
    extend = f"/user/{email}/threads"

    status_code, response = exec_api(
        url_name="", extend=extend, req_type="get"
    )  # Add extra input params to the columns and values lists
    if status_code != 200:
        logger.warning(f"{response['detail']}")
        return None
    else:
        logger.info(f"GET User chat threads Successfully")
    return response['data']


# def get_users():
#     conn = psycopg2.connect(**db_params)
#     cur = conn.cursor()
#
#     cur.execute("SELECT * FROM users")
#     users = cur.fetchall()
#
#     cur.close()
#     conn.close()
#
#     return users


if __name__ == "__main__":
    logging.basicConfig(
        stream=sys.stdout,
        level=logging.DEBUG,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S", )
    email = "weilu_tzeng@phison.com"
    #print(verify_duplicate_user("weilu_tzeng@phison.com"))
    # print(save_user(email, "test"))
    #print(authenticate_user(email, "1234")[1]['email'])
    #print(get_user_threads(email))
    print(delete_user_thread(email, "2"))
