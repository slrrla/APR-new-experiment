import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden
from qiskit import Aer, execute
from qiskit import QuantumCircuit
from qiskit.circuit import Gate

from qiskit import pulse
from qiskit.ignis.characterization.calibrations import rabi_schedules, RabiFitter

from qiskit.pulse import DriveChannel
from qiskit.compiler import assemble
from qiskit.qobj.utils import MeasLevel, MeasReturnType
# The pulse simulator
from qiskit.providers.aer import PulseSimulator

# Object for representing physical models
from qiskit.providers.aer.pulse import PulseSystemModel

# Mock Almaden backend
from qiskit.test.mock.backends.fake_alamaden import FakeAlmaden

# backend = qiskit.providers.aer.PulseSimulator()
backend = FakeAlmaden()
print(backend.configuration().hamiltonian)

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

schedule = build_schedule(circ, backend, method="as_late_as_possible")

backend_sim = PulseSimulator()

# Assemble the schedule without measurement parameters
qobj = assemble(schedule)

# Execute the job on the simulator
job = backend_sim.run(qobj)
sim_result = job.result()

print('Simulation result:', sim_result)