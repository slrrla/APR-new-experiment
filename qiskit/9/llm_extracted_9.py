from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

# Create the phase parameter
phase = Parameter('phase')

# Build the schedule with a concrete phase value
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# Bind the phase parameter to a concrete value
phase_test_sched = phase_test_sched.bind_parameters({phase: 1.57})  # Example: binding to π/2

# Display the instructions
print(phase_test_sched.instructions)
