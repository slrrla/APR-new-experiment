preparation_basis=PauliMeasurementBasis()


circ = QuantumCircuit(1, 1)


from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2

# Backend
backend = AerSimulator.from_backend(FakeParisV2())

# Circuit under test
circ = QuantumCircuit(1)
circ.x(0)

# Build ProcessTomography with the correct basis types
# Use version-compatible argument names where possible.
try:
    # Newer qiskit-experiments API
    tomo = ProcessTomography(
        circuit=circ,
        measurement_basis=PauliMeasurementBasis(),
        measurement_indices=None,
        preparation_basis=PauliPreparationBasis(),
        preparation_indices=None,
        basis_indices=None,
        physical_qubits=None,
    )
except TypeError:
    # Older qiskit-experiments API
    tomo = ProcessTomography(
        circuit=circ,
        measurement_basis=PauliMeasurementBasis(),
        measurement_qubits=None,
        preparation_basis=PauliPreparationBasis(),
        preparation_qubits=None,
        basis_indices=None,
        qubits=None,
    )

print(f"There are {len(tomo.circuits())} circuits to run")

# Execution only
expdata_no_analysis = tomo.run(backend=backend, analysis=False).block_for_results()
print("Run without analysis completed")

# Execution + analysis
expdata_with_analysis = tomo.run(backend=backend, analysis=True).block_for_results()
print("Run with analysis completed")

# Optional: inspect analysis results
for result in expdata_with_analysis.analysis_results():
    print(result)