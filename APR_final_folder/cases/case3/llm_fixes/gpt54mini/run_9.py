from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)

# Build simulator from a fake backend
backend = AerSimulator.from_backend(FakeParis())

# Circuit to characterize
circ = QuantumCircuit(1)
circ.x(0)

# Process tomography experiment
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
    physical_qubits=[0],
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
data_no_analysis = tomo.run(analysis=False, backend=backend).block_for_results()

# Run with analysis
data_with_analysis = tomo.run(analysis=True, backend=backend).block_for_results()

print("Analysis completed successfully.")
print(data_with_analysis.analysis_results())


from qiskit_experiments.library.tomography.basis.pauli_basis import Pauli6PreparationBasis


physical_qubits=[0]


measurement_qubits=[0],
preparation_qubits=[0],


measurement_basis=PauliMeasurementBasis()
preparation_basis=PauliPreparationBasis()