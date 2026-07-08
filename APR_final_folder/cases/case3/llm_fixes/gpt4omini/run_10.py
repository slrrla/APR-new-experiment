from qiskit import QuantumCircuit
import qiskit_experiments
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliPreparationBasis,
    PauliMeasurementBasis
)

from qiskit.providers.aer import AerSimulator
from qiskit.test.mock import FakeParis

# Setup the backend
backend = AerSimulator.from_backend(FakeParis())

# Create a quantum circuit
circ = QuantumCircuit(1, 1)
circ.x(0)

# Setup the process tomography with correct bases
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    measurement_qubits=None,
    preparation_basis=PauliPreparationBasis(),  # Changed to PauliPreparationBasis
    preparation_qubits=None,
    basis_indices=None,
    qubits=None
)

print(f"There are {len(tomo.circuits())} circuits to run")

# This works
experiment = tomo.run(analysis=False, backend=backend).block_for_results()

# This should work now
experiment = tomo.run(analysis=True, backend=backend).block_for_results()