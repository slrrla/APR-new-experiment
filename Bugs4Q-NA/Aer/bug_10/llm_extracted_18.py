import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden
from qiskit import Aer, IBMQ, execute
from qiskit import QuantumCircuit
from qiskit.circuit import Gate
from qiskit import pulse
from qiskit.compiler import assemble
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# Use the backend model directly instead of FakeAlmaden
backend = PulseSimulator()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

schedule = build_schedule(circ, backend, method="as_late_as_possible")

# Commenting out the model from FakeAlmaden as it’s not needed
# fakealmaden_model = PulseSystemModel.from_backend(backend)

qobj = assemble(schedule,
                 backend=backend,
                 meas_level=1,
                 meas_return='avg',
                 shots=1)

sim_result = backend.run(qobj).result()
print('Simulation result:', sim_result)