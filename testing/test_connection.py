import pyvisa

rm = pyvisa.ResourceManager("@py")

print("Scanning for connected instruments...\n")

resources = rm.list_resources()

if not resources:
    print("No instruments found.")
else:
    for resource in resources:
        print(resource)

rm.close()