
# your_app/middleware/api_logger.py
from datetime import datetime,timedelta
import logging
import time 

logger = logging.getLogger('django.request')

class APILogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time  # Time taken in seconds

       
       
        if request.path.startswith('/api/'):
            status_code = response.status_code
            status_label = "SUCCESS" if 200 <= status_code < 300 else "FAILURE"
            logger.info(f"{request.method} {request.path} -> {status_code} ({status_label}) | Time: {duration:.2f}s")

        return response



        
        
"""

        # your_app/middleware/api_logger.py

import time
import logging
from django.utils.timezone import now

# Use a custom logger
logger = logging.getLogger('api_logger')

class APILogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time

        if request.path.startswith('/api/'):
            status_code = response.status_code
            status_label = "SUCCESS" if 200 <= status_code < 300 else "FAILURE"
            ip = request.META.get('REMOTE_ADDR', '')
            user = getattr(request, 'user', None)
            user_info = user.username if user and user.is_authenticated else "Anonymous"

            logger.info(
                f"[{now().isoformat()}] {request.method} {request.path} "
                f"-> {status_code} ({status_label}) | User: {user_info} | IP: {ip} | Time: {duration:.2f}s"
            )

        return response
"""