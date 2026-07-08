from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeOpenPulse2Q  # pulse-capable fake backend

phase = Parameter("phase")

backend = FakeOpenPulse2Q()

with pulse.build(backend) as phase_test_sched:
    ch0 = pulse.drive_channel(0)
    pulse.shift_phase(phase, ch0)

print(phase_test_sched.instructions)