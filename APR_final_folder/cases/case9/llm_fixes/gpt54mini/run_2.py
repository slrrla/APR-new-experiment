from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeAlmaden

phase = Parameter('phase')

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

# Inspect the schedule block directly
print(phase_test_sched)

# If you need concrete instructions, convert/flatten as appropriate
sched = pulse.transforms.block_to_schedule(phase_test_sched)
print(sched.instructions)
