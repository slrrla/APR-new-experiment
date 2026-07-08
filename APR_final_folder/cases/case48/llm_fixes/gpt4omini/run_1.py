import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden
from qiskit import Aer, execute
from qiskit import QuantumCircuit
from qiskit import pulse
from qiskit.pulse import DriveChannel
from qiskit.compiler import assemble
from qiskit.providers.aer import PulseSimulator

# Use the PulseSimulator directly
backend_sim = PulseSimulator()

# Create a quantum circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile the circuit for the simulator
transpiled_circ = transpile(circ, backend=backend_sim)

# Build the schedule
schedule = build_schedule(transpiled_circ, backend=backend_sim, method="as_late_as_possible")

# Assemble the schedule for the simulator
qobj = assemble(schedule, backend=backend_sim, shots=1)

# Run the simulation
sim_result = backend_sim.run(qobj).result()

print(sim_result.get_counts())