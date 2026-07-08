preparation_basis=PauliMeasurementBasis()


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)

# Create simulator from a fake backend
backend = AerSimulator.from_backend(FakeParis())

# Simple 1-qubit X gate circuit
circ = QuantumCircuit(1)
circ.x(0)

# Correct tomography experiment:
# - measurement basis: PauliMeasurementBasis
# - preparation basis: PauliPreparationBasis
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    measurement_indices=None,
    preparation_basis=PauliPreparationBasis(),
    preparation_indices=None,
    basis_indices=None,
    physical_qubits=None,
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
data_no_analysis = tomo.run(analysis=False, backend=backend).block_for_results()
print("Run without analysis completed.")

# Run with analysis
data_with_analysis = tomo.run(analysis=True, backend=backend).block_for_results()
print("Run with analysis completed.")
print(data_with_analysis.analysis_results())


Pauli6PreparationBasis()