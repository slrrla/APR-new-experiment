from qiskit.circuit import Parameter
from qiskit import pulse
from qiskit.test.mock.backends.almaden import FakeAlmaden

phase = Parameter('phase')

# Define a duration for the pulse
duration = 100  # example duration in nanoseconds
amplitude = 0.1  # example amplitude

# Create a pulse schedule with a defined waveform
with pulse.build(FakeAlmaden()) as phase_test_sched:
    pulse.play(pulse.Constant(100, amplitude), pulse.drive_channel(0))
    pulse.ShiftPhase(phase, pulse.drive_channel(0))

# Display the instructions
print(phase_test_sched.instructions)