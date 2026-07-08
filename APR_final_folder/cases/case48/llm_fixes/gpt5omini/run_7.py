
from qiskit import transpile
from qiskit.compiler import schedule as build_schedule
from qiskit.test.mock.backends.armonk.fake_armonk import FakeArmonk
from qiskit import QuantumCircuit
from qiskit.compiler import assemble
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# Use a pulse-capable mock backend
backend = FakeArmonk()

# Build a 1-qubit circuit to match FakeArmonk
circ = QuantumCircuit(1, 1)
circ.x(0)
circ.measure(0, 0)

# Transpile for the hardware backend, then schedule
transpiled = transpile(circ, backend=backend)
schedule = build_schedule(transpiled, backend=backend, method="as_late_as_possible")

# Create the pulse simulator and corresponding system model
backend_sim = PulseSimulator()
system_model = PulseSystemModel.from_backend(backend)

# Assemble the schedule into a pulse qobj using the hardware backend (so dt, channels, meas config are correct)
qobj = assemble(schedule,
                backend=backend,           # IMPORTANT: use the hardware backend here
                meas_level=1,
                meas_return='avg',
                shots=1)

# Run on the simulator supplying the hardware model
sim_result = backend_sim.run(qobj, system_model).result()
print(sim_result)
