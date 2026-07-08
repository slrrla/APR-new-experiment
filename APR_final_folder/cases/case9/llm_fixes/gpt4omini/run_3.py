from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends import FakeAlmaden

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0), time=0)

print(phase_test_sched.instructions)  # This should now show the ShiftPhase instruction.