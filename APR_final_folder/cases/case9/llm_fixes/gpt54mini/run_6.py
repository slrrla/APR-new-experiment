from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeAlmaden

phase = Parameter("phase")

backend = FakeAlmaden()

with pulse.build(backend) as phase_test_sched:
    ch0 = pulse.drive_channel(0)
    pulse.shift_phase(phase, ch0)

print(phase_test_sched.instructions)