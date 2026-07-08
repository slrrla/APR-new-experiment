import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden
from qiskit import Aer, IBMQ, execute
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

# backend = qiskit.providers.aer.PulseSimulator()
backend = PulseSimulator()  # Use PulseSimulator directly
print(backend.configuration().hamiltonian)

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

schedule = build_schedule(circ, backend, method="as_late_as_possible")
# schedule.draw(channels=[pulse.DriveChannel(0), pulse.DriveChannel(1)])

# No need for a separate backend_sim
qobj = assemble(schedule,
                 shots=1,
                 meas_level=1,
                 meas_return='avg')

print('line 45')
# Remove model creation as it is unnecessary with the PulseSimulator
sim_result = backend.run(qobj).result()
print('line 47')