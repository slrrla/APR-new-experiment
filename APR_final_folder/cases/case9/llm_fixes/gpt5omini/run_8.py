
from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    # Use the builder primitive (lowercase) so the builder records the instruction
    pulse.shift_phase(phase, pulse.drive_channel(0))

# Should now show the ShiftPhase instruction
print(phase_test_sched.instructions)
