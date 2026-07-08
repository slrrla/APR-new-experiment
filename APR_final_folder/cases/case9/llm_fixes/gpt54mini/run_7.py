from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.providers.fake_provider import FakeAlmaden

phase = Parameter("phase")

with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

print(phase_test_sched.instructions)


from qiskit.circuit import Parameter
from qiskit import pulse

phase = Parameter("phase")

with pulse.build() as phase_test_sched:
    pulse.ShiftPhase(phase, pulse.DriveChannel(0))

print(phase_test_sched.instructions)