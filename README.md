# FIRE Laser Power Control

**Automated Laser Power Control System for Laser-Induced Crystallization**

Spring 2027 Freshman Introduction to Research in Engineering (FIRE)  
Pickel Lab | Walker Department of Mechanical Engineering | The University of Texas at Austin

**Faculty Advisor:** Dr. Andrea D. Pickel  
**Graduate Student Mentor:** Junyi Lin  
**Research Area:** Thermal/Fluid Systems

> **Project status:** Mentor-led preliminary feasibility testing, before the student research project begins. This repository is not yet a validated laser power control system.

## Overview

Precise and reproducible energy delivery is essential for investigating localized heat transfer and thermally driven material transformations. Laser-induced crystallization provides a platform for studying these processes through controlled optical heating.

This project aims to develop a programmable laser power control system using a motorized filter mount equipped with a continuously variable neutral density (ND) filter. By experimentally characterizing the relationship between filter angular position and transmitted optical power, the system will enable automated delivery of user-defined laser power to support ongoing research in the Pickel Lab.

The project introduces undergraduate researchers to optical instrumentation, scientific programming, hardware communication, experimental calibration, data analysis, and automated control systems.

## Hardware

| Equipment | Function | Communication |
| --- | --- | --- |
| Thorlabs ELL22 | Motorized ND filter wheel mount | Elliptec serial protocol (planned) |
| Continuously variable ND filter | Variable optical attenuation | Mechanical rotation |
| Thorlabs PM100D2 | Optical power meter console | USB / SCPI via PyVISA-py |
| Compatible optical power sensor | Measures transmitted optical power | Connected to PM100D2 |
| Laboratory computer | Instrument control and data acquisition | Python |

The ND filter model, sensor head specifications, laser wavelength, and usable power and angular ranges must be verified for the actual experimental configuration.

## Project Roadmap

The student research project begins in the second week of the Spring 2027 semester (January 19–22). The first instructional week is reserved for students to settle into their courses. Dates below are flexible target windows, not rigid weekly deadlines. Core deliverables take precedence over bonus objectives.

### Preliminary Feasibility Testing — Graduate Student Mentor

Before student onboarding, the mentor will verify hardware availability, safe optical setup, instrument communication, and preliminary feasibility of angle-dependent optical attenuation. The existing PM100D2 scripts in `testing/` are mentor-led proof-of-concept scripts, not student research deliverables or evidence of a fully validated system. ELL22 communication, combined instrument operation, and preliminary optical testing remain to be verified.

| Stage | Research objectives | Target window | Status |
| --- | --- | --- | --- |
| Preliminary Feasibility Testing | Mentor-led hardware checks, communication proof of concept, safety preparation, and preliminary optical testing | Before Jan 19, 2027 | In progress |
| 0 — Orientation and Training | Laboratory safety, research background, Python environment, Git, and fundamental optics | Jan 19–22 | Planned |
| 1 — Hardware Communication and Control | Develop and test student-written ELL22 positioning and PM100D2 communication and optical power acquisition interfaces | Jan 25–Feb 19 | Planned |
| 2 — Experimental Characterization and Calibration | Integrate both instruments, acquire timestamped angle–power data, and validate a calibration model | Feb 22–Mar 26 (excluding Spring Break) | Planned |
| 3 — Automated Laser Power Delivery | Implement inverse calibration and basic target-power control; validate performance within the calibrated range | Mar 29–Apr 9 | Planned |
| Buffer / Bonus Development | Resolve outstanding core tasks first; pursue optional extensions only if the core system is validated | Apr 12–16 | Reserved |
| Final Documentation and Presentation | Complete documentation, performance summary, presentation, and software handover | Apr 19–26 | Planned |

### Week-by-week plan

| Academic week | Dates | Research tasks / expected outcome |
| --- | --- | --- |
| 1 | Jan 11–15 | No required FIRE activities. |
| 2 | Jan 19–22 | Kickoff, project introduction, required safety training, Python and Git setup. |
| 3 | Jan 25–29 | Review both instruments, communication protocols, and basic Python interfaces; establish initial connections. |
| 4 | Feb 1–5 | Develop ELL22 angular positioning and PM100D2 power acquisition functions. |
| 5 | Feb 8–12 | Continue both hardware modules; test positioning, wavelength configuration, readback, error handling, and safe operating limits. |
| 6 | Feb 15–19 | Flexible hardware troubleshooting and validation; demonstrate both communication interfaces. |
| 7 | Feb 22–26 | Integrate both devices and develop timestamped step-and-measure acquisition. |
| 8 | Mar 1–5 | Conduct preliminary calibration scans and refine the measurement procedure. |
| 9 | Mar 8–12 | Acquire repeat calibration data and begin analysis. |
| 10 | Mar 15–20 | Spring Break — no required research activities. |
| 11 | Mar 22–26 | Calibration completion, repeatability assessment, model validation, and catch-up time. |
| 12 | Mar 29–Apr 2 | Implement inverse calibration and basic target-power control. |
| 13 | Apr 5–9 | Validate target-power accuracy and repeatability; refine the core controller. |
| 14 | Apr 12–16 | Reserved for delays, troubleshooting, additional validation, or bonus work. |
| 15 | Apr 19–23 | Complete documentation, organize results, and prepare the final presentation. |
| 16 | Apr 26 | Proposed final demonstration and handover, subject to the FIRE program schedule. |

The schedule follows the [UT Austin academic calendar](https://registrar.utexas.edu/calendars/26-27). The final FIRE presentation date is subject to program confirmation. Documentation should be maintained throughout the semester.

### Bonus Objectives (Optional)

The following are not required for successful project completion. Select only those that fit the students' interests, available time, equipment, and mentor approval after the core system is validated.

- Programmable time-dependent power profiles (steps, ramps, or dwell periods).
- A graphical user interface (GUI).
- Closed-loop power regulation, if a suitable continuous optical sampling configuration is available.
- Integration with the laboratory's existing ScopeFoundry platform.
- Supervised integration into the crystallization setup and exploratory crystallization experiments, subject to sample-plane power verification and experimental readiness.

### System concept

```mermaid
flowchart TD
    U["User-defined target power"] --> C["Inverse calibration / power controller"]
    C --> M["ELL22 motorized mount"]
    L["Laser source"] --> N["Continuously variable ND filter"]
    M --> N
    N --> O["Transmitted optical power"]
    O --> P["PM100D2 + sensor (during calibration)"]
    M --> D["Timestamped angle–power data"]
    P --> D
    D --> F["Calibration model"]
    F --> C
```

During calibration, the power meter measures the transmitted beam at a defined measurement plane. During sample experiments, actual sample-plane power must be established through appropriate optical measurements or a separately validated transfer calibration. Simultaneous feedback requires a suitable optical sampling configuration.

## Repository Structure

Currently available mentor-led preliminary feasibility test scripts:

```text
FIRE-Laser-Power-Control/
├── README.md
└── testing/
    ├── test_connection.py
    ├── test_identification.py
    └── test_power_reading.py
```

Planned expansion during the semester:

```text
hardware/       # ELL22 and PM100D2 hardware interfaces
calibration/    # Data acquisition, analysis, and calibration models
control/        # Target-power control algorithms
config/         # Instrument and experiment configuration
data/           # Approved example data and calibration results
docs/           # Setup instructions, procedures, and user manual
tests/          # Automated software tests
```

The planned directories are not required to run the current communication scripts. The scripts in `testing/` are manual instrument checks, not automated unit tests.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Joe-Lin2002/FIRE-Laser-Power-Control.git
cd FIRE-Laser-Power-Control
```

### 2. Set up Python

Python 3.12 is recommended as a starting point. A dedicated environment is recommended to avoid conflicts with existing laboratory software.

Using Conda (macOS or Windows):

```bash
conda create -n fire python=3.12 -y
conda activate fire
conda install -c conda-forge libusb -y
python -m pip install pyvisa pyvisa-py pyusb
```

Alternatively, on macOS with Homebrew:

```bash
brew install libusb
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pyvisa pyvisa-py pyusb
```

Additional packages for future development may include `pyserial`, `numpy`, `scipy`, `pandas`, `matplotlib`, and `pytest`.

The current scripts explicitly use the PyVISA-py backend (`@py`). USB access depends on the operating system, USB driver configuration, and libusb availability. Windows may require an appropriate USB driver/backend configuration. Hardware compatibility on each platform must be verified; a successful Python installation alone does not establish instrument compatibility.

### 3. Connect the PM100D2

1. Connect an appropriate optical sensor to the PM100D2.
2. Power on the instrument and connect it to the computer using a USB data cable.
3. Keep the laser off for initial communication testing.
4. Open a terminal in the repository root and activate the Python environment.

## Preliminary Feasibility Testing — PM100D2

These scripts were developed by the graduate student mentor to investigate instrument communication before the semester. They are reference and diagnostic tools, not a substitute for student-written hardware modules. Run the following scripts in order.

| Script | Purpose |
| --- | --- |
| [test_connection.py](testing/test_connection.py) | Lists available VISA resources. |
| [test_identification.py](testing/test_identification.py) | Searches for the expected USB vendor/product IDs and queries instrument identification using `*IDN?`. |
| [test_power_reading.py](testing/test_power_reading.py) | Identifies a PM100D2, sets the requested measurement wavelength, and continuously reads optical power. |

### Step 1 — Discover connected instruments

```bash
python testing/test_connection.py
```

### Step 2 — Identify the instrument

```bash
python testing/test_identification.py
```

The identification script accepts hexadecimal and decimal representations of the expected USB IDs. If the instrument is not found, inspect the resource list before changing the connection code.

### Step 3 — Configure wavelength and acquire power

In `testing/test_power_reading.py`, edit the wavelength constant to match the actual laser wavelength:

```python
wavelength = 975  # Wavelength in nm
```

Run:

```bash
python testing/test_power_reading.py
```

The script prints elapsed time in seconds and optical power in milliwatts. It queries the instrument repeatedly with a 0.5-second delay between iterations; the actual sampling interval also includes communication time. Press **Ctrl+C** to stop acquisition.

The current script requests the wavelength setting but does not query it back for verification. Verify the setting on the instrument before collecting quantitative data. The current script prints measurements to the terminal; CSV logging and synchronized motor position acquisition are future development tasks.

### SCPI command reference

| Command | Description |
| --- | --- |
| `*IDN?` | Query instrument identification |
| `SENS:CORR:WAV 975` | Request a measurement wavelength of 975 nm |
| `SENS:CORR:WAV?` | Query the current wavelength setting |
| `MEAS:POW?` | Query optical power in watts; the script converts to milliwatts |

Wavelength correction changes the sensor calibration used to calculate optical power; it does not change the laser wavelength or spectrally filter the incident beam.

## Calibration and Control (Planned)

The calibration procedure will use a step-and-measure approach:

1. Move the ND filter to a specified angular position within its validated operating region.
2. Wait for motor and sensor settling.
3. Record the actual angular position and timestamped optical power measurements.
4. Repeat across the usable angular range and in both rotational directions.
5. Evaluate repeatability, measurement uncertainty, and calibration accuracy.

The experimental relationship will be represented as:

```text
P = f(theta)
theta_target = f_inverse(P_target)
```

where `P` is optical power and `theta` is filter angular position. Inverse interpolation will be restricted to a validated monotonic calibration region; extrapolation beyond the calibrated power range is not permitted.

The primary deliverable is validated calibration-based feedforward control within a defined measurement plane and operating range. Closed-loop feedback, programmable power profiles, graphical interfaces, ScopeFoundry integration, and actual crystallization experiments are optional bonus objectives, not requirements for successful project completion.

## Troubleshooting

| Issue | Suggested check |
| --- | --- |
| Python cannot open the script | Run from the repository root and use the relative paths above. |
| `ModuleNotFoundError` | Check the active environment and install dependencies using `python -m pip`. |
| No VISA resources found | Verify the USB data cable, instrument power, PyUSB, and libusb backend. |
| PM100D2 not found | Inspect all VISA resources and confirm the instrument identity and USB IDs. |
| Instrument query times out | Check the USB interface, driver/backend, resource address, and competing software. |
| Unexpected power readings | Verify wavelength correction, sensor head, zero offset, range, averaging, and optical alignment. |

Useful diagnostic commands:

```bash
python --version
python -m pip show pyvisa pyvisa-py pyusb
pyvisa-info
```

On macOS, use `system_profiler SPUSBDataType` to inspect detected USB devices.

## Laboratory Safety

- Complete all required UT Austin and laboratory-specific safety training before operating laser equipment.
- Initial communication and motor-motion tests must be conducted with the laser disabled or independently blocked.
- Confirm the ND filter and sensor are suitable for the operating wavelength and incident power density.
- Use approved beam enclosures, beam dumps, protective eyewear, shutters, and other safeguards as required by the laboratory SOP.
- A variable ND filter is not a safety shutter. Software limits do not replace physical safety controls.
- Do not use experimental software to control live laser exposure until the mentor has reviewed the operating range, movement behavior, fault handling, and safety procedures.

## Contribution Guidelines

Students are expected to develop and understand their own implementations, document experimental decisions, and participate in code review.

- Work on a dedicated Git branch for each task.
- Use descriptive commit messages (e.g., `feat: add ELL22 position retrieval`).
- Document instrument settings, assumptions, units, and errors.
- Keep hardware-specific settings separate from calibration and control logic.
- Do not commit credentials, personal identifiers, restricted laboratory information, or unapproved experimental data.
- Review and test changes before merging into `main`.

## Core Expected Deliverables

- Reusable ELL22 and PM100D2 communication modules.
- Synchronized angular position–power measurement program.
- Experimental calibration dataset and validated calibration model.
- Automated user-defined laser power control software.
- System performance evaluation, technical documentation, and final research presentation.

## Resources

- [Thorlabs Elliptec Communication Protocol](https://www.thorlabs.com/Software/Elliptec/Communications_Protocol/ELLx%20modules%20protocol%20manual_Issue9.pdf)
- [Thorlabs PM100D2/D3 User Manual](https://media.thorlabscms.cn/globalassets/items/p/pm/pm1/pm100d2/doc-102793.pdf)
- [Thorlabs Light Analysis Programming Examples](https://github.com/Thorlabs/Light_Analysis_Examples)
- [PyVISA documentation](https://pyvisa.readthedocs.io/en/latest/)
- [PyVISA-py documentation](https://pyvisa.readthedocs.io/projects/pyvisa-py/en/stable/)
- [PySerial documentation](https://pyserial.readthedocs.io/en/latest/)
- [UT Austin Environmental Health and Safety](https://ehs.utexas.edu/)

---

Developed as part of the Spring 2027 FIRE Program in the Pickel Lab at The University of Texas at Austin.
