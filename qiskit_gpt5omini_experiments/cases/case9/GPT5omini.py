from qiskit.pulse import Parameter, shift_phase, drive_channel, build
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

with build(FakeAlmaden()) as phase_test_sched:
    shift_phase(phase, drive_channel(0))

# Now the schedule contains the ShiftPhase instruction
phase_test_sched.instructions
