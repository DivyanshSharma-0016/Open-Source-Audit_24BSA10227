import platform
import getpass
from datetime import datetime

def show_system_info():
    print("\n===== SYSTEM INFORMATION =====")
    print("User:", getpass.getuser())
    print("OS:", platform.system())
    print("Version:", platform.version())
    print("Machine:", platform.machine())
    print("Date:", datetime.now())