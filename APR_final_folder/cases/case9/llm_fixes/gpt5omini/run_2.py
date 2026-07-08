
from qiskit.pulse import Parameter, build, ShiftPhase, drive_channel
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with build(backend=FakeAlmaden()) as phase_test_sched:
    ShiftPhase(phase, drive_channel(0))

# inspect instructions
print(phase_test_sched.instructions)
