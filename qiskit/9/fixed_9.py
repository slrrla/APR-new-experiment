from qiskit.circuit import Parameter
from qiskit import pulse
# from qiskit.test.mock.backends.almaden import *
from qiskit.providers.fake_provider import FakeArmonk  # Saumya: Added this import for compatibilty for 0.45 version

phase = Parameter('phase')

#with pulse.build(FakeAlmaden()) as phase_test_sched: Saumya: Compatibility issue
with pulse.build(FakeArmonk()) as phase_test_sched:
    pulse.shift_phase(phase, pulse.drive_channel(0))
    
phase_test_sched.instructions # ()
print(phase_test_sched.instructions) ##Saumya: Added this line to check for the bug