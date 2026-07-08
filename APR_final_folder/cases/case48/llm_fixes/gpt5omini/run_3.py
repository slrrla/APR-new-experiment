
import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden
from qiskit import QuantumCircuit
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel
from qiskit.compiler import assemble

# Construct/mock backend
backend = FakeAlmaden()
print(backend.configuration().hamiltonian)

# Build a simple circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile for the backend before scheduling (important)
transpiled = transpile(circ, backend=backend)

# Create schedule from the transpiled circuit
schedule = build_schedule(transpiled, backend=backend, method="as_late_as_possible")

# Create pulse simulator and a PulseSystemModel for the mock backend
backend_sim = PulseSimulator()
fakealmaden_model = PulseSystemModel.from_backend(backend)

# Assemble the schedule into a qobj for the pulse simulator
qobj = assemble(schedule,
                backend=backend_sim,
                meas_level=1,
                meas_return='avg',
                shots=1)

# Run the pulse simulator, passing the PulseSystemModel using the keyword argument
sim_result = backend_sim.run(qobj, pulse_system_model=fakealmaden_model).result()

print(sim_result)
