from qiskit_ibm_runtime.visualization import plot_histogram


  from qiskit.visualization import plot_histogram
  

  Aer.get_backend('qasm_simulator').run(qc, shots=1024)
  

from qiskit import QuantumCircuit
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

# Measure all qubits
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# Run on Aer simulator
backend = Aer.get_backend("qasm_simulator")
job = backend.run(qc, shots=1024)
result = job.result()
counts = result.get_counts(qc)

# Plot results
plot_histogram(counts)
plt.show()


    from qiskit.visualization import plot_histogram
    

    execute(qc, backend, shots=1024)
    

    backend.run(qc, shots=1024)