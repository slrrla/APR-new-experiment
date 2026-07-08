from qiskit import QuantumCircuit, transpile
from qiskit.test.mock import FakeAlmaden
from qiskit.compiler import assemble
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# Backend and model
backend = FakeAlmaden()
model = PulseSystemModel.from_backend(backend)

# Build circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile for the target backend first
transpiled_circ = transpile(circ, backend)

# Convert transpiled circuit into a pulse schedule
schedule = transpiled_circ.schedule(backend)  # legacy API in older Qiskit versions

# Simulate
backend_sim = PulseSimulator()
qobj = assemble(schedule, backend=backend_sim, meas_level=1, meas_return='avg', shots=1)

result = backend_sim.run(qobj, model).result()
print(result)
