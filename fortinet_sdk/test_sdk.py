"""
Minimal test harness for fortinet_sdk core modules.
Demonstrates device, object, policy, commit, and logging usage.
"""
from device.fortigate import FortiGate
from objects.address import AddressObject
from policies.policy import Policy
from commit.commit import Commit
from logging.log import Log

# Replace with your FortiGate details for real tests
device_params = {
    "host": "https://192.0.2.1",
    "username": "admin",
    "password": "password",
    "vdom": "root",
    "verify": False,
}

def main():
    # Device session context
    with FortiGate(**device_params) as fg:
        print("System status:", fg.get_system_status())
        print("Firmware version:", fg.get_firmware_version())

        # Address object CRUD
        addr = AddressObject(fg, vdom="root")
        print("All addresses:", addr.list())
        # Example: addr.create(name="test-addr", subnet="10.0.0.1 255.255.255.255")

        # Policy CRUD
        pol = Policy(fg, vdom="root")
        print("All policies:", pol.list())
        # Example: pol.create({"name": "test-policy", ...})

        # Commit/backup
        commit = Commit(fg, vdom="root")
        print("Backup config:", commit.backup())

        # Logging
        log = Log(fg, vdom="root")
        print("Traffic logs:", log.get_traffic_logs(limit=5))
        print("Event logs:", log.get_event_logs(limit=5))

if __name__ == "__main__":
    main()
