import pyvisa
import sys

print("Python interpreter:", sys.executable)

rm = pyvisa.ResourceManager("@py")

try:
    print("\nScanning for connected instruments...")

    resources = rm.list_resources()

    print("Detected resources:", resources)

    address = None

    for resource in resources:

        parts = resource.split("::")

        if not resource.startswith("USB") or len(parts) < 4:
            continue

        try:
            vendor_id = int(parts[1], 0)
            product_id = int(parts[2], 0)

            if vendor_id == 0x1313 and product_id == 0x8099:
                address = resource
                break

        except ValueError:
            continue

    if address is None:
        raise RuntimeError("PM100D2 not found.")

    print("\nPM100D2 detected:")
    print(address)

    with rm.open_resource(address) as pm:

        pm.timeout = 5000
        pm.write_termination = "\n"
        pm.read_termination = "\n"

        print("\nInstrument identification:")
        print(pm.query("*IDN?"))

        print("\nCommunication successful!")

finally:
    rm.close()