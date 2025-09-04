import datetime
import logging
import os
from pathlib import Path


# %%
class LogUtility:
    def __init__(self, script_name):
        self.script_title = script_name.replace(".py", "")
        self.log_folder = ""
        self.log_path = ""
        self.start_time = ""

    def logger_init(self):
        self.start_time = datetime.datetime.now()
        timestamp = self.start_time.strftime("%Y-%m-%d_%H-%M-%S")
        day_timestamp = datetime.datetime.now().strftime("%Y-%m-%d")
        self.log_folder = os.path.join("system_logs", self.script_title, day_timestamp)
        log_name = f"{self.script_title}_{timestamp}.log"
        self.log_path = os.path.join(self.log_folder, log_name)
        Path(self.log_folder).mkdir(parents=True, exist_ok=True)

        root_Logger = logging.getLogger()
        file_log_Formatter = logging.Formatter(
            "%(asctime)s.%(msecs)03d | %(levelname)-7.7s| %(module)-15s| %(lineno)d | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        console_log_Formatter = logging.Formatter("%(levelname)-7.7s| %(message)s")
        # logFormatter = logging.Formatter("%(asctime)s DT: %(relativeCreated)09d ms - %(levelname)-7.7s| %(message)s")
        # Setting File size Rotating
        file_Handler = logging.FileHandler(self.log_path, encoding="utf-8-sig")
        file_Handler.setFormatter(file_log_Formatter)
        file_Handler.setLevel(logging.DEBUG)
        root_Logger.addHandler(file_Handler)
        # Settign Console format
        console_Handler = logging.StreamHandler()
        console_Handler.setFormatter(console_log_Formatter)
        console_Handler.setLevel(logging.INFO)
        root_Logger.addHandler(console_Handler)
        root_Logger.setLevel(logging.DEBUG)
