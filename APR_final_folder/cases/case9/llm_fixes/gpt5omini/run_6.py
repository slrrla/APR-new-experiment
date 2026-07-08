
from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with pulse.build(backend=FakeAlmaden()) as phase_test_sched:
    # use the builder helper (lower-case) so the builder records the instruction
    pulse.shift_phase(phase, pulse.drive_channel(0))

# now the schedule contains the ShiftPhase instruction
phase_test_sched.instructions
