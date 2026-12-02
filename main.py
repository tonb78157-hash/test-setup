import sys
from datetime import datetime

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"Xin chào! Môi trường của tôi đã sẵn sàng cho khóa học AI Agent 101! ({now})")