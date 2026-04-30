import sys

class CustomException(Exception):
    def _init_(self, error_message, error_detail: sys):
        super()._init_(error_message)
        self.error_message = self.get_detailed_error_message(error_message, error_detail)

    @staticmethod
    def get_detailed_error_message(error_message, error_detail: sys):
        _, _, exc_tb = error_detail.exc_info()
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown"
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown"
        return f"Error occurred in script: {file_name} at line {line_number} → {error_message}"

    def _str_(self):
        return self.error_message