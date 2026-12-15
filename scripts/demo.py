import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.infrai_client import SmsClient
from src.legal_alerts import Matter, send_matter_alert


matter = Matter(
    matter_id="MAT-1042",
    client_phone=os.environ["DEMO_CLIENT_PHONE"],
    signed_document=True,
    days_to_deadline=1,
)
print(send_matter_alert(matter, SmsClient()))
