
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden, FakeArmonk
from qiskit import QuantumCircuit
from qiskit.pulse import DriveChannel
from qiskit.compiler import assemble
from qiskit.qobj.utils import MeasLevel, MeasReturnType
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# Choose a pulse-capable mock backend. For single-qubit pulse testing, FakeArmonk works:
backend = FakeArmonk()    # use a pulse-enabled mock backend
# backend = FakeAlmaden() # only use if you know it exposes pulse instruction schedules

# Build a simple circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# 1) Transpile to backend first (map logical->physical qubits and decompose to basis gates)
transpiled = transpile(circ, backend=backend)

# 2) Create a pulse schedule from the transpiled circuit
schedule = build_schedule(transpiled, backend=backend, method="as_late_as_possible")

# 3) Create PulseSimulator and assemble qobj using enums (not raw strings)
backend_sim = PulseSimulator()
qobj = assemble(schedule,
                backend=backend_sim,
                meas_level=MeasLevel.KERNELED,
                meas_return=MeasReturnType.AVERAGE,
                shots=1)

# 4) Build the PulseSystemModel from the same backend and run
pulse_model = PulseSystemModel.from_backend(backend)
result = backend_sim.run(qobj, pulse_model).result()

print(result)
