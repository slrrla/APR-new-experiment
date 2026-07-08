from qiskit_ibm_runtime.visualization import plot_histogram


  from qiskit_aer import Aer
  

  from qiskit.visualization import plot_histogram
  

from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer

# Create circuit
qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)

# Measure all qubits
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# Simulator backend
backend = Aer.get_backend("qasm_simulator")

# Transpile for backend compatibility
tqc = transpile(qc, backend)

# Run job
job = backend.run(tqc, shots=1024)
result = job.result()

# Get counts and plot
counts = result.get_counts()
plot_histogram(counts)


- If you want the histogram to display in a script, you may need: