from qiskit import QuantumCircuit, schedule, pulse
from qiskit.compiler import assemble
from qiskit.qobj.utils import MeasLevel, MeasReturnType
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel
from qiskit.test.mock import FakeAlmaden

backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

sched = schedule(circ, backend, method="as_late_as_possible")

backend_sim = PulseSimulator()
system_model = PulseSystemModel.from_backend(backend)

qobj = assemble(
    sched,
    backend=backend_sim,
    meas_level=MeasLevel.CLASSIFIED,
    meas_return=MeasReturnType.AVERAGE,
    shots=1
)

result = backend_sim.run(qobj, system_model=system_model).result()
print(result)
