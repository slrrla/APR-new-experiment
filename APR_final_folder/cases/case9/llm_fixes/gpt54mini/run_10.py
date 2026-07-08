from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeArmonk

phase = Parameter("phase")

backend = FakeArmonk()

# Build a pulse schedule using the backend's drive channel.
with pulse.build(backend) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

print(phase_test_sched.instructions)