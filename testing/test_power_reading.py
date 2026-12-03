import pyvisa
import time

# Adjusting Constants
wavelength = 975 # Wavelength in nm

# Initialize PyVISA
rm = pyvisa.ResourceManager("@py")

try:
    # Discover instruments
    resources = rm.list_resources()

    print("Detected VISA resources:")
    for resource in resources:
        print(resource)

    # Find Thorlabs USB devices
    candidates = []

    for resource in resources:
        parts = resource.split("::")

        if resource.startswith("USB") and len(parts) >= 4:
            try:
                if int(parts[1], 0) == 0x1313:
                    candidates.append(resource)
            except ValueError:
                continue

    address = None

    # Identify PM100D2
    for resource in candidates:
        try:
            with rm.open_resource(resource) as device:
                device.timeout = 5000
                device.write_termination = "\n"
                device.read_termination = "\n"

                identity = device.query("*IDN?").strip()
                print("Detected instrument:", identity)

                if "PM100D2" in identity.upper():
                    address = resource
                    break

        except Exception as error:
            print(f"Communication error: {error}")

    if address is None:
        raise RuntimeError("PM100D2 not found.")

    # Connect to PM100D2
    with rm.open_resource(address) as pm:

        pm.timeout = 5000
        pm.write_termination = "\n"
        pm.read_termination = "\n"
        pm.write(f"SENS:CORR:WAV {wavelength}")

        print("\nConnected successfully!")
        print("Address:", address)
        print("Instrument:", pm.query("*IDN?").strip())
        print(f"Wavelength: {wavelength:.1f} nm")

        print("\nReading optical power...")
        print("Press Ctrl+C to stop.\n")

        start_time = time.perf_counter()

        while True:

            power_W = float(pm.query("MEAS:POW?"))
            power_mW = power_W * 1000

            elapsed = time.perf_counter() - start_time

            print(
                f"Time: {elapsed:8.3f} s | "
                f"Power: {power_mW:12.6f} mW"
            )

            time.sleep(0.5)

except KeyboardInterrupt:
    print("\nMeasurement stopped.")

finally:
    rm.close()
    print("Connection closed.")