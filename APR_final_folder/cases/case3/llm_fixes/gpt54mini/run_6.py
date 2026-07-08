preparation_basis=PauliMeasurementBasis()


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)

# Simulator from a fake backend
backend = AerSimulator.from_backend(FakeParis())

# Circuit to characterize
circ = QuantumCircuit(1)
circ.x(0)

# Process tomography: correct basis types
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
    physical_qubits=[0],
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
data = tomo.run(analysis=False, backend=backend).block_for_results()
print("Raw experiment data collected successfully.")

# Run with analysis
data = tomo.run(analysis=True, backend=backend).block_for_results()
print("Analysis complete.")
print(data.analysis_results())