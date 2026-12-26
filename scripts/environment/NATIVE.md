# Native software and scientific data

[Installation](../../README.md#installation) · [Environment locks](README.md) · [Resource registry](../../chemistry_toolbox/config/toolbox_resources.json)

Run commands at the checkout root. **Do not copy an old software cache.** The
setup script builds the public components and installs only the operator inputs
listed below. It does not accept a vendor licence, register an account, compile
proprietary source, or fetch pseudopotentials on your behalf.

## Full setup: prepare six inputs

Use a private directory on a machine covered by your licences:

```bash
umask 077
mkdir -p .cache/packages
chmod 700 .cache .cache/packages
```

| Input | Obtain and prepare |
|---|---|
| ORCA 6.1.1 | Register with [FACCTs](https://www.faccts.de/docs/orca/6.1/manual/contents/quickstartguide/installation.html). Select Linux x86-64, **shared OpenMPI 4.1.8 AVX2**. Keep the original `.run`. Run the vendor installer yourself, review its terms and select a private destination. Copy its **whole installed tree**, including all modules and licences, to `orca/`. The `orca` executable must be directly inside it. |
| Gaussian 16 C.01 | Ask your [Gaussian](https://gaussian.com/) licence administrator for the Linux installation. Complete the vendor setup on the target architecture. Copy the full `g16` directory under `gaussian/install/`, retaining executable bits and access restrictions. This must contain both `g16` and `formchk`. |
| VASP 6.3.2 and potentials | Obtain the licensed [VASP distribution](https://www.vasp.at/wiki/index.php/Installing_VASP.6.X.X) and data from your institution. Build for the target host using a compatible `makefile.include`; keep the resulting binaries and the original testsuite Si POTCAR. Supply the reference `potpaw54.zip` separately. The registry checks archive and individual variant digests, so renaming an arbitrary VASP potentials release will not work. |
| Multiwfn | Obtain the **2026.7.15 Linux noGUI ZIP** from the [author's site](http://sobereva.com/multiwfn/) or your authorised archive. Keep the ZIP intact. A rolling update with the same name but different bytes fails the pinned checksum. |

**Building VASP from source?** Complete the public setup first. The repository
includes a [CPU makefile template](../../chemistry_toolbox/config/vasp_makefile.include.gcc_openmpi)
for 6.3.2. The general prefix supplies MPI and the numerical libraries; the
kinetics prefix supplies the compiler. In an isolated shell, point to a fresh,
authorised source tree and follow the vendor's build and test instructions:

```bash
(
  export VASP_ENV="$PWD/.cache/envs/general-modern-openmpi5"
  export PATH="$VASP_ENV/bin:$PWD/.cache/envs/kinetics-legacy/bin:$PATH"
  export OMPI_FC=x86_64-conda-linux-gnu-gfortran
  vasp_dir=/path/to/private/vasp.6.3.2
  cp -n chemistry_toolbox/config/vasp_makefile.include.gcc_openmpi "$vasp_dir/makefile.include"
  make -C "$vasp_dir" DEPS=1 -j4 std ncl
)
```

The template is a starting point for a site build, not a precompiled VASP
distribution. Adjust it for your cluster and check the resulting programs before
staging. To diagnose missing runtime libraries, run
`LD_LIBRARY_PATH="$PWD/.cache/envs/general-modern-openmpi5/lib" ldd .cache/packages/vasp/bin/vasp_std`.
Do not use the separate ORCA MPI runtime for VASP.

Example using already installed, authorised copies. Replace the three paths
and the archive directory with yours. Run these commands once in an empty
staging directory; use real files, not links into another project.

```bash
packages="$PWD/.cache/packages"
archives=/path/to/authorized/downloads
orca_dir=/path/to/installed/orca
g16_dir=/path/to/installed/g16
vasp_dir=/path/to/built/vasp.6.3.2
mkdir -p "$packages"/{orca,gaussian/install/g16,vasp/bin,vasp/testsuite/POTCARS}
cp -a "$orca_dir/." "$packages/orca/"
cp -a "$g16_dir/." "$packages/gaussian/install/g16/"
cp -a "$vasp_dir/bin/"{vasp_std,vasp_ncl} "$packages/vasp/bin/"
cp "$vasp_dir/testsuite/POTCARS/POTCAR.Si" "$packages/vasp/testsuite/POTCARS/"
cp "$archives"/{orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.run,potpaw54.zip,Multiwfn_2026.7.15_bin_Linux_noGUI.zip} "$packages/"
bash scripts/setup.sh --full
```

Expected layout (only key files shown):

```text
.cache/packages/
├── orca/                         orca, modules, licences, ...
├── orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.run
├── gaussian/install/g16/         g16, formchk, basis, ...
├── vasp/
│   ├── bin/                      vasp_std, vasp_ncl
│   └── testsuite/POTCARS/POTCAR.Si
├── potpaw54.zip
└── Multiwfn_2026.7.15_bin_Linux_noGUI.zip
```

Keep these inputs private. The installer copies them; it does not modify the source
directories. Do not put secrets or unrelated documents in an installation tree.
A prepared tree may contain relative links inside the tree. External and absolute
symlinks are rejected. **Do not commit or distribute** `.cache/` or private job files.

## Automatic components

| Component | Source and installation |
|---|---|
| AutoMeKin | [Upstream](https://github.com/emartineznunez/AutoMeKin) commit `6c15f6f`; serial Fortran build with MOPAC, GNU Parallel, SQLite CLI and bc. |
| BAGEL | [Ubuntu Jammy packages](bagel-linux-64.txt), including 1.2.2, MPICH/Hydra and basis data. Extracted locally, without system package installation. |
| Critic2 | [Upstream](https://github.com/aoterodelaroza/critic2) commit `43ca794`; bundled linear algebra, without optional Libcint, Libxc, NLopt, Readline or tblite. |
| OpenMolcas | [v25.10](https://github.com/Molcas/OpenMolcas/tree/v25.10), internal LAPACK `04b044e` and Libxc 7.0.0, OpenMP on, MPI and HDF5 off. Includes basis data; HDF5-only features are outside this build. |
| Open MPI | [4.1.8](https://www.open-mpi.org/software/ompi/v4.1/) with Fortran bindings for ORCA. Kept separate from Conda OpenMPI 5 and MPICH. The installer verifies the source archive, records the local `mpirun` digest (binaries embed the prefix), and checks version, `mpif.h` and `use mpi`. A prebuilt reference bundle uses the registry's original binary hash. |
| KinBot and PyFrag | Pinned [KinBot](https://github.com/zadorlab/KinBot) and [PyFrag](https://github.com/TheoChem-VU/PyFrag) source revisions and the [local patches](../../chemistry_toolbox/patches/). PyFrag's ORCA driver still needs ORCA. |
| CENSO, GPAW and NWChem | Installed by the locks. Setup configures CENSO when ORCA and its MPI are present, links GPAW setups from `gpaw_data`, and uses NWChem's packaged basis library. |

The [build script](../_support/build_public.sh) pins source archives and hashes.
Logs go to `.cache/runtime/build-*.log`. The [installer](../_support/install_native.py)
checks entrypoints before publishing a prepared tree. The [manifest](../../chemistry_toolbox/software_management/manifests/catalog.yaml)
also describes site-prepared alternatives; the installer's explicit list defines
which components this release uses. Build directories are disposable.

The eight registered resources are the ORCA executable, its MPI runtime,
five VASP potential collections (735 variants) and the Si test potential. These are separate
from the 53 software families and 48 backend probes. No CSD database is bundled:
supply authorised local CIFs when applicable. PubChem calls require connectivity.
The only retrieval weights downloaded by setup are MiniLM.

Do not import legacy build trees, verification outputs, document caches, ML
potentials or prior run state. The repository provides its own manuals and creates
new indexes. Configuration strings beginning with `.envs/` or `.software_cache/`
are logical aliases resolved to the current cache, not directories to recreate.
