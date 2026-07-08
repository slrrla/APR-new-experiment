from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeAlmaden

phase = Parameter('phase')

backend = FakeAlmaden()

with pulse.build(backend) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

print(phase_test_sched.instructions)
