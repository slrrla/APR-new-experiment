from qiskit import QuantumCircuit
import qiskit_experiments
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis
)
from qiskit.providers.aer import AerSimulator
from qiskit.test.mock import FakeParis

backend = AerSimulator.from_backend(FakeParis())

circ = QuantumCircuit(1, 1)
circ.x(0)

# Define measurement and preparation qubits
measurement_qubits = [0]
preparation_qubits = [0]

tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    measurement_qubits=measurement_qubits,
    preparation_basis=PauliPreparationBasis(),
    preparation_qubits=preparation_qubits,
    basis_indices=None,
    qubits=None
)

print(f"There are {len(tomo.circuits())} circuits to run")

# This works
experiment = tomo.run(analysis=False, backend=backend).block_for_results()

# This should now work
experiment = tomo.run(analysis=True, backend=backend).block_for_results()