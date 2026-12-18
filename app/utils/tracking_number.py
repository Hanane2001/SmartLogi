import uuid
from datetime import datetime

def generate_tracking_number():
    date = datetime.now().strftime("%Y%m%d")
    unique_code = uuid.uuid4().hex[:8].upper()
    return f"SL-{date}-{unique_code}"