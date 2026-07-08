
from qiskit import transpile, QuantumCircuit
from qiskit.compiler import schedule as build_schedule, assemble
from qiskit.test.mock import FakeArmonk
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# Use a pulse-enabled fake backend (Armonk is pulse-enabled and single qubit)
backend = FakeArmonk()

# Build a 1-qubit circuit to match FakeArmonk
circ = QuantumCircuit(1, 1)
circ.x(0)
circ.measure(0, 0)

# Transpile to the backend first, then build a pulse schedule
transpiled = transpile(circ, backend=backend)
schedule = build_schedule(transpiled, backend=backend, method="as_late_as_possible")

# Create pulse simulator and assemble the schedule
backend_sim = PulseSimulator()
qobj = assemble(schedule, backend=backend_sim, meas_level=1, meas_return='avg', shots=1)

# Build the PulseSystemModel from the pulse-enabled backend
pulse_model = PulseSystemModel.from_backend(backend)

# Run and get results
result = backend_sim.run(qobj, pulse_model).result()
print(result)
