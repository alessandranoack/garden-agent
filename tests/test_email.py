# Tests the email module by sending a test watering advice email.

import sys
sys.path.append(".")
from email_sender import send_watering_email

test_advice = "This is a test email from your garden agent! 🌱"

send_watering_email(test_advice)