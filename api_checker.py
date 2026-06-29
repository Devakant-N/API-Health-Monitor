# ==========================================
# API Checker Module
# ==========================================

import requests
import time

from logger import log_info, log_error


def check_api(api_name, api_url, timeout):

    print(f"\nChecking {api_name}...")

    try:

        # Start timer
        start_time = time.time()

        # Send GET request
        response = requests.get(api_url, timeout=timeout)

        # Stop timer
        end_time = time.time()

        # Calculate response time
        response_time = round(end_time - start_time, 3)

        # HTTP Status Code
        status_code = response.status_code

        # Check whether response is JSON
        try:
            response.json()
            json_status = "Valid JSON"

        except ValueError:
            json_status = "Invalid JSON"

        # Decide API status
        if status_code == 200:

            status = "UP"

            log_info(f"{api_name} is UP")

        else:

            status = "DOWN"

            log_error(f"{api_name} returned HTTP {status_code}")

        return {

            "API": api_name,

            "Status": status,

            "HTTP Code": status_code,

            "Response Time": response_time,

            "JSON": json_status

        }

    except requests.exceptions.Timeout:

        log_error(f"{api_name} Timeout")

        return {

            "API": api_name,

            "Status": "TIMEOUT",

            "HTTP Code": "-",

            "Response Time": "-",

            "JSON": "-"

        }

    except requests.exceptions.ConnectionError:

        log_error(f"{api_name} Connection Error")

        return {

            "API": api_name,

            "Status": "CONNECTION ERROR",

            "HTTP Code": "-",

            "Response Time": "-",

            "JSON": "-"

        }

    except Exception as e:

        log_error(str(e))

        return {

            "API": api_name,

            "Status": "ERROR",

            "HTTP Code": "-",

            "Response Time": "-",

            "JSON": "-"

        }