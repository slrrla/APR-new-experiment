
from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

# Now phase_test_sched.instructions contains the ShiftPhase instruction
