# ChemScientistBench environment dependencies

The release uses three physical Conda environments. The summaries below highlight
the main dependencies. The exact package inventories used by the
reference build are stored in the `linux-64.explicit.txt` and
`linux-64.pip-freeze.txt` files in each environment directory.

`general-modern-openmpi5` is also the framework and MCP server environment.

## `general-modern-openmpi5`

- Python 3.11, OpenMPI 5, NumPy 2
- Chemistry: ASE, RDKit, Open Babel, Packmol, GPAW, NWChem, Psi4, PySCF, tblite
- Analysis: cclib, GoodVibes, TheoDORE, geomeTRIC, MDTraj, pymatgen, spglib
- Services and framework: PubChemPy, Pydantic, PyYAML, python-dotenv, MCP/FastMCP, Uvicorn, HTTPX, Flask
- Retrieval and model support: ONNX Runtime, tokenizers, Hugging Face Hub

Specifications and inventories:

- [`environment.yml`](general-modern-openmpi5/environment.yml)
- [`requirements.txt`](general-modern-openmpi5/requirements.txt)
- [`linux-64.explicit.txt`](general-modern-openmpi5/linux-64.explicit.txt)
- [`linux-64.pip-freeze.txt`](general-modern-openmpi5/linux-64.pip-freeze.txt)
- [`requirements.in`](general-modern-openmpi5/requirements.in)

## `molecular-simulation-openff`

- Python 3.12, NumPy 1.26
- OpenFF Toolkit/Interchange/NAGL, AmberTools 24.8, ACPYPE
- Open Babel, RDKit, OpenMM, PDBFixer, ParmEd
- GROMACS, PLUMED, MDTraj, MDAnalysis
- Pydantic, PyYAML, python-dotenv

Specifications and inventories:

- [`environment.yml`](molecular-simulation-openff/environment.yml)
- [`requirements.txt`](molecular-simulation-openff/requirements.txt)
- [`linux-64.explicit.txt`](molecular-simulation-openff/linux-64.explicit.txt)
- [`linux-64.pip-freeze.txt`](molecular-simulation-openff/linux-64.pip-freeze.txt)
- [`requirements.in`](molecular-simulation-openff/requirements.in)

## `kinetics-legacy`

This prefix is named `reaction-kinetics` in the source specification and is
installed as `kinetics-legacy` so the runtime name remains stable.

- Python 3.11, MPICH 4, NumPy 1.26
- xTB 6.7.1, CREST, ASE, Open Babel, RDKit, Cantera
- Pysisyphus, Sella, PySCF, CENSO, KinBot and their numerical dependencies
- HDF5, FFTW, BLAS/LAPACK, JAX/JAXLIB, h5py and cclib

Specifications and inventories:

- [`environment.yml`](reaction-kinetics/environment.yml)
- [`requirements.txt`](reaction-kinetics/requirements.txt)
- [`linux-64.explicit.txt`](reaction-kinetics/linux-64.explicit.txt)
- [`linux-64.pip-freeze.txt`](reaction-kinetics/linux-64.pip-freeze.txt)
- [`requirements.in`](reaction-kinetics/requirements.in)

## Exact reference inventories

The three explicit Conda locks, three pip-freeze inventories, and three pinned
`requirements.txt` files are the complete reference dependency lists for Linux x86-64. `lock-manifest.json` stores their
SHA-256 hashes and line counts. A fresh replay should use the exact lock command
in the project README, then run the verification commands shown there.
