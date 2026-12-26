#!/usr/bin/env bash
# Called in a temporary directory after the locked compiler environment exists.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
downloads="$root/.cache/downloads"
kin="$RESEARCHCHEMBENCH_ENV_ROOT/kinetics-legacy"
general="$RESEARCHCHEMBENCH_ENV_ROOT/general-modern-openmpi5"
export CC="$kin/bin/x86_64-conda-linux-gnu-gcc" FC="$kin/bin/x86_64-conda-linux-gnu-gfortran" CXX="$kin/bin/x86_64-conda-linux-gnu-g++"
export PATH="$kin/bin:$PATH"
jobs=$(nproc)
if ((jobs > 24)); then jobs=24; fi
out="$PWD/bundle"
fetch() {
  local file="$downloads/$1"
  mkdir -p "$(dirname "$file")"
  if [[ ! -f "$file" ]]; then
    curl -fsSL --retry 3 "$3" -o "$file.part"
    echo "$2  $file.part" | sha256sum -c -
    mv "$file.part" "$file"
  else
    echo "$2  $file" | sha256sum -c -
  fi
}
case "$1" in
  bagel)
    mkdir -p "$out/runtime"
    while read -r hash url; do
      file="bagel/${url##*/}"
      fetch "$file" "$hash" "$url"
      dpkg-deb -x "$downloads/$file" "$out/runtime"
    done < "$root/scripts/environment/bagel-linux-64.txt"
    # Drop distro service/config links outside the portable runtime.
    find "$out/runtime" -type l -lname '/*' -delete
    ln -s libpsm_infinipath.so.1.16 "$out/runtime/usr/lib/libpsm1/libpsm_infinipath.so.1"
    install -Dm755 "$root/scripts/_support/bagel.py" "$out/bin/BAGEL"
    ln -s BAGEL "$out/bin/bagel-mpirun"
    ;;
  automekin)
    fetch automekin.tar.gz 3312c82e5e678789857544b218984b25d25a0a51c7372bbaaf7d40a1e3eebcab https://codeload.github.com/emartineznunez/AutoMeKin/tar.gz/6c15f6fb043d07ea30c1c2d312a740286656a257
    fetch parallel.tar.bz2 d7bbd95b7631980b172be04cbd2138d5f7d8c063d6da5ad8f9f70dfd88c8309d https://ftp.gnu.org/gnu/parallel/parallel-20240822.tar.bz2
    fetch sqlite3.deb 36acb5bab68fef79648ba9ef3d90e97238bca23ae772cf444b144aaadc5638b8 https://archive.ubuntu.com/ubuntu/pool/main/s/sqlite3/sqlite3_3.37.2-2_amd64.deb
    mkdir -p source "$out/bin"
    tar xzf "$downloads/automekin.tar.gz" -C source --strip-components=1
    tar xjf "$downloads/parallel.tar.bz2" -C "$out/bin" --strip-components=2 parallel-20240822/src/parallel
    dpkg-deb -x "$downloads/sqlite3.deb" sql
    cp sql/usr/bin/sqlite3 "$kin/bin/bc" "$out/bin/"
    ln -s "$FC" gfortran
    export PATH="$PWD:$out/bin:$general/bin:$PATH" FC=gfortran F77=gfortran
    cd source
    autoreconf -i
    ./configure --prefix="$out"
    make  # Fortran module dependencies require a serial build.
    make install
    ;;
  critic2|openmolcas)
    mkdir source
    if [[ $1 == critic2 ]]; then
      fetch critic2.tar.gz 4b267b4fbcb52e60162eac36c90d4cdee4842b63ac102440821a98f8a64e6d4a https://codeload.github.com/aoterodelaroza/critic2/tar.gz/43ca79442d1deda6b86b0dbfbc4ee026321f772b
      args=(-DUSE_EXTERNAL_LAPACK=OFF -DUSE_LIBCINT=OFF -DUSE_LIBXC=OFF -DUSE_NLOPT=OFF -DUSE_READLINE=OFF -DUSE_TBLITE=OFF)
    else
      fetch openmolcas.tar.gz c5de2b83fdbd4bbfd8619b8e9ff61d0b7b3e5af8450450512bf75a4babcd46dc https://codeload.github.com/Molcas/OpenMolcas/tar.gz/4abfbe4647f11adf036347ac0d63a8f5bdb6ed05
      fetch lapack.tar.gz 891de5561b366e6ec1f5bc0cfa429c2d0e18b0f29ca40e590d8317b7ca29a071 https://codeload.github.com/Reference-LAPACK/lapack/tar.gz/04b044e020a3560ccfa9988c8a80a1fb7083fc2e
      # A release tarball has no Git hooks to install.
      args=(-DGIT=OFF -DOPENMP=ON -DHDF5=OFF -DLibxc_EXTRA_CMakeArgs=-DCMAKE_POLICY_VERSION_MINIMUM=3.5)
    fi
    tar xzf "$downloads/$1.tar.gz" -C source --strip-components=1
    if [[ $1 == openmolcas ]]; then
      tar xzf "$downloads/lapack.tar.gz" -C source/External/lapack --strip-components=1
    fi
    cmake -S source -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$2" "${args[@]}"
    cmake --build build -j"$jobs"
    DESTDIR="$PWD/dist" cmake --install build
    mv "dist$2" "$out"
    ;;
  openmpi_runtime)
    fetch openmpi-4.1.8.tar.bz2 466f68e3132a1dc02710cc2011fafced8336d98359fa2dae4dddcfd5719f12a9 https://download.open-mpi.org/release/open-mpi/v4.1/openmpi-4.1.8.tar.bz2
    tar xjf "$downloads/openmpi-4.1.8.tar.bz2" --strip-components=1
    ./configure --prefix="$2" --enable-mpi-fortran=usempi --disable-oshmem
    make -j"$jobs"
    make install -j"$jobs" DESTDIR="$PWD/dist"
    mv "dist$2" "$out"
    ;;
  *) exit 2 ;;
esac
