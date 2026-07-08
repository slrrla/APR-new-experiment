from qiskit.pulse import Parameter, ShiftPhase, DriveChannel, build
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with build(FakeAlmaden()) as phase_test_sched:
    # use the pulse-level ShiftPhase and pulse Parameter
    ShiftPhase(phase, DriveChannel(0))

# the schedule now contains the ShiftPhase instruction
print(phase_test_sched.instructions)
