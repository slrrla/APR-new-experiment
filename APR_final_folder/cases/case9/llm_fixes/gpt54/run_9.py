with pulse.build(FakeArmonk()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))


phase_test_sched.instructions


from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeArmonk

phase = Parameter("phase")
backend = FakeArmonk()

with pulse.build(backend=backend, name="phase_test_sched") as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))

print(phase_test_sched.instructions)