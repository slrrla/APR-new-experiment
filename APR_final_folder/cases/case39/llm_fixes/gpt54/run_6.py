from qiskit_ibm_runtime.visualization import plot_histogram


  from qiskit.visualization import plot_histogram
  

  job = Aer.get_backend('qasm_simulator').run(qc, shots=1024)
  

  tqc = transpile(qc, backend)
  job = backend.run(tqc, shots=1024)
  

from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer
import matplotlib.pyplot as plt

# Create circuit
qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)

# Measurements
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# Simulator backend
backend = Aer.get_backend("qasm_simulator")

# Transpile for backend compatibility
tqc = transpile(qc, backend)

# Run job
job = backend.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()

# Plot results
plot_histogram(counts)
plt.show()


    from qiskit.visualization import plot_histogram
    

    execute(qc, backend, shots=1024)
    

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=1024)
    


- **Plot display**
  - In notebooks, `plot_histogram(counts)` often renders automatically.
  - In scripts, add: