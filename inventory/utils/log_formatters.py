from logging import Formatter
from datetime import datetime, timedelta
"""
class DayLabelFormatter(Formatter):
    def format(self, record):
        log_time = datetime.fromtimestamp(record.created).date()
        today = datetime.now().date()
        yesterday = today - timedelta(days=1)

        if log_time == today:
            day_label = "[TODAY]"
        elif log_time == yesterday:
            day_label = "[YESTERDAY]"
        else:
            day_label = f"[{log_time.isoformat()}]"

        original_msg = super().format(record)
        return f"{day_label} {original_msg}"
"""
class DayLabelFormatter(Formatter):
    def format(self, record):
        if not hasattr(record, 'day_label'):
            log_time = datetime.fromtimestamp(record.created).date()
            today = datetime.now().date()
            yesterday = today - timedelta(days=1)

            if log_time == today:
                record.day_label = "[TODAY]"
            elif log_time == yesterday:
                record.day_label = "[YESTERDAY]"
            else:
                record.day_label = f"[{log_time.isoformat()}]"

        return super().format(record)
