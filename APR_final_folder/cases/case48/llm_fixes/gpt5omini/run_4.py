
import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock.backends.armonk.fake_armonk import FakeArmonk
from qiskit import QuantumCircuit
from qiskit.qobj.utils import MeasLevel, MeasReturnType
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel
from qiskit.compiler import assemble

# Use the Armonk mock (single-qubit, pulse-enabled)
backend = FakeArmonk()

# Build a simple circuit
circ = QuantumCircuit(1, 1)
circ.x(0)
circ.measure(0, 0)

# Transpile first for the target backend
transpiled = transpile(circ, backend=backend)

# Build the schedule for the transpiled circuit
schedule = build_schedule(transpiled, backend, method="as_late_as_possible")

# Create a simulator and a PulseSystemModel from the same backend
backend_sim = PulseSimulator()
system_model = PulseSystemModel.from_backend(backend)

# Assemble into a Qobj appropriate for pulse experiments
qobj = assemble(
    schedule,
    backend=backend_sim,
    meas_level=MeasLevel.KERNELED,               # or MeasLevel.CLASSIFIED depending on needs
    meas_return=MeasReturnType.AVERAGE,          # Use enum for clarity
    shots=1
)

# Run the pulse simulation, passing the system model by keyword
job = backend_sim.run(qobj, system_model=system_model)
result = job.result()
print(result)
