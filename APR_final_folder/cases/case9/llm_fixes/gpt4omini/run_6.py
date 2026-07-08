from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends import FakeAlmaden

phase = Parameter('phase')

# Define the duration of the pulse
duration = 100  # duration in dt units

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0), duration=duration)

# Now we can see the instructions in the schedule
print(phase_test_sched.instructions)