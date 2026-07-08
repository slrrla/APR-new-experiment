from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import *

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))  # Create the instruction
    pulse.schedule(pulse.ShiftPhase(phase, pulse.drive_channel(0)))  # Add the instruction to the schedule

# Now the schedule should have the instruction
print(phase_test_sched.instructions)  # Output will now show the instructions