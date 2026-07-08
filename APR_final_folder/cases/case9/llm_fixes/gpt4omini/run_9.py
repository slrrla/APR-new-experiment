from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))  # Make sure to use the correct syntax to add the instruction

# Verify that the instructions are added to the schedule
print(phase_test_sched.instructions)