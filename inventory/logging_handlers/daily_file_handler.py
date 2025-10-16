import os
import logging
from datetime import datetime
from logging.handlers import BaseRotatingHandler


class DailyFileHandler(BaseRotatingHandler):
    def __init__(self, directory, filename_prefix, encoding=None, delay=False):
        self.directory = directory
        self.filename_prefix = filename_prefix
        self.current_date = datetime.now().date()
        filename = self._get_filename()

        super().__init__(filename, 'a', encoding, delay)

    def _get_filename(self):
        date_str = self.current_date.strftime('%Y-%m-%d')
        return os.path.join(self.directory, f"{self.filename_prefix}_{date_str}.log")

    def shouldRollover(self, record):
        current_date = datetime.now().date()
        return current_date != self.current_date

    def doRollover(self):
        self.current_date = datetime.now().date()
        self.baseFilename = self._get_filename()
        if self.stream:
            self.stream.close()
            self.stream = self._open()
