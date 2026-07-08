
from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with pulse.build(backend=FakeAlmaden(), name='phase_test_sched') as phase_test_sched:
    # use the builder helper (either shift_phase or the ShiftPhase instruction/class)
    pulse.shift_phase(phase, pulse.drive_channel(0))

# now the schedule will contain the instruction
print(phase_test_sched.instructions)
