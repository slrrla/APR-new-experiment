from qiskit import QuantumCircuit, transpile, schedule
from qiskit.test.mock import FakeAlmaden
from qiskit.compiler import assemble
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

tcirc = transpile(circ, backend)
sched = schedule(tcirc, backend, method="as_late_as_possible")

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
