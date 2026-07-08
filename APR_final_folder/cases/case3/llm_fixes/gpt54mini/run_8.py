preparation_basis=PauliMeasurementBasis()


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)

# Simulator based on the fake backend
backend = AerSimulator.from_backend(FakeParis())

# Simple 1-qubit X gate process
circ = QuantumCircuit(1)
circ.x(0)

# Proper tomography configuration:
# - preparation_basis must be a preparation basis
# - measurement_basis must be a measurement basis
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
    physical_qubits=[0],
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
expdata_no_analysis = tomo.run(analysis=False, backend=backend).block_for_results()

# Run with analysis
expdata = tomo.run(analysis=True, backend=backend).block_for_results()

# Optional: inspect analysis results
print(expdata.analysis_results())