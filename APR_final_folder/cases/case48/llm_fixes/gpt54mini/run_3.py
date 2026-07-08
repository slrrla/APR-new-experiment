from qiskit import QuantumCircuit, transpile
from qiskit.pulse import schedule as build_schedule
from qiskit.compiler import assemble
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel
from qiskit.providers.fake_provider import FakeAlmaden

# Use a fake backend that provides a configuration for pulse modeling
backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile first so the circuit is compatible with the backend basis
transpiled = transpile(circ, backend=backend)

# Build pulse schedule from the transpiled circuit
schedule = build_schedule(transpiled, backend=backend, method="alap")

backend_sim = PulseSimulator()
pulse_model = PulseSystemModel.from_backend(backend)

qobj = assemble(
    schedule,
    backend=backend_sim,
    meas_level=1,
    meas_return="avg",
    shots=1
)

result = backend_sim.run(qobj, pulse_model).result()
print(result)
