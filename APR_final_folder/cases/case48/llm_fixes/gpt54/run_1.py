from qiskit import QuantumCircuit, assemble
from qiskit.compiler import schedule
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel
from qiskit.test.mock import FakeAlmaden

backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

sched = schedule(circ, backend=backend)

backend_sim = PulseSimulator()
system_model = PulseSystemModel.from_backend(backend)

qobj = assemble(
    sched,
    backend=backend_sim,
    meas_level=1,
    meas_return='avg',
    shots=1
)

result = backend_sim.run(qobj, system_model=system_model).result()
print(result)
