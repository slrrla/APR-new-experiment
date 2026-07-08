
from qiskit import QuantumCircuit, Aer, execute
import math

qc = QuantumCircuit(1)
qc.x(0)
# If you need a delay on real hardware or to model timing, convert seconds -> dt ticks:
# backend = Aer.get_backend('statevector_simulator')
# dt = backend.configuration().dt  # seconds per dt tick (float)
# ticks = int(1e-6 / dt)           # convert 1 microsecond to integer dt ticks
# qc.delay(ticks, 0)

qc.rx(math.pi, 0)

backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()
state = result.get_statevector(qc)     # decimals argument is deprecated; get raw vector
print(state)
