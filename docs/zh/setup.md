# 环境准备

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../setup.md)

**环境准备** · [软件与权重](software.md) · [运行评估](run.md) · [评分方法](grading.md) · [项目结构](architecture.md)

在 Bash 中克隆仓库。已有本地副本时，进入仓库根目录即可跳过这一步。

```bash
git clone https://github.com/lfy-123/ChemScientistBench.git
cd ChemScientistBench
```

## 检查任务包

在 Linux 上安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)，在仓库根目录运行下面的命令。首次运行会按需下载 Python 和依赖。准备直接安装完整环境时可跳过这一步。

```bash
uv run --no-project --python 3.11 --with . --with rdkit bash scripts/run_main40.sh --dry-run
```

应看到 `80 tasks | both` 和 80 条 `status=preflight_ready`，末尾会打印 `eval_report.md` 和 `results.json` 的路径。预检用模拟智能体检查任务能否加载，不调用模型或科学计算软件。只想检查一对任务时，可用 [T03 示例命令](../../tasks/TASK_IDS.md)。

## 准备主机

- 使用 Linux x86-64（参考系统 Ubuntu 22.04）、Bash、Python 3.10+，选择较短且不含空格的路径。动力学环境的精确锁文件要求 CPU 支持 **x86-64-v4**。安装请预留 **120 GB** 可用空间，评估结果另计。编译最多使用 24 核。
- 每个评估任务默认分配 48 个逻辑 CPU 核、200 GiB 内存，不使用 GPU。宿主机需要允许用户、挂载和网络命名空间，支持 [gVisor](https://gvisor.dev/docs/user_guide/install/)。限制这些操作的容器无法运行参考沙箱。
- 安装 [Mamba](https://mamba.readthedocs.io/en/latest/installation/mamba-installation.html) 或 [Conda](https://docs.conda.io/projects/conda/en/stable/user-guide/install/linux.html)（推荐版本分别为 2.1.0、25.7.0），以及 [Node.js **24.14.0** 和 npm](https://nodejs.org/dist/v24.14.0/)。脚本严格检查 Node 版本。
- 安装时需访问 conda-forge、PyPI、npm、GitHub、GitLab、GNU、Ubuntu 软件源、Open MPI、Google Cloud Storage 和 Hugging Face。模型 API 另行配置。

<details>
<summary>Ubuntu 22.04：安装系统依赖</summary>

可请管理员按[系统依赖清单](../../scripts/environment/system-requirements.txt)安装，也可以运行：

```bash
sudo apt-get update
sudo apt-get install -y $(sed '/^# Optional GUI tools/,$d; /^#/d' scripts/environment/system-requirements.txt)
```

以上命令跳过可选的图形界面依赖。Node.js 和 Conda 环境管理器需另装。

</details>

检查主机。在 Ubuntu 上应看到 `x86-64-v4 (supported, searched)`。下面的测试只在独立命名空间内创建临时网络接口，正常时会成功退出且没有输出。

```bash
node --version
npm --version
mamba --version || conda --version
/lib64/ld-linux-x86-64.so.2 --help | grep x86-64-v4
unshare --user --map-root-user --mount --net --fork sh -ec '
  ip link set lo up
  ip link add csb0 type dummy
  ip addr add 192.0.2.1/24 dev csb0
  ip link set csb0 up'
df -h .
```

**完整安装**：先按[软件准备](software.md)选择公开或完整安装。下文用于单独构建、核对或修复三个环境。

## 复现三个环境

从仓库根目录执行以下 Bash 命令。使用 Linux x86-64、Git、Mamba 2.1.0 或 Conda 25.7.0，并确保能访问 conda-forge、PyPI 和 GitHub。动力学环境的精确锁文件包含 x86-64-v4 构建。参考安装需要支持该指令集的主机。原生及图形工具的要求见[系统依赖](../../scripts/environment/system-requirements.txt)。

| `.cache/envs/` 下的环境 | Python | 主要组件 | pip 依赖 |
|---|---:|---|---|
| `general-modern-openmpi5` | 3.11 | 评估框架、MCP、RDKit、量子化学、NumPy 2、OpenMPI 5 | [requirements.txt](../../scripts/environment/general-modern-openmpi5/requirements.txt) |
| `molecular-simulation-openff` | 3.12 | OpenFF、ACPYPE、AmberTools 24.8、OpenMM、GROMACS、PLUMED、MDAnalysis | [requirements.txt](../../scripts/environment/molecular-simulation-openff/requirements.txt) |
| `kinetics-legacy` | 3.11 | MPICH 4、xTB、CREST、CENSO、Pysisyphus、Sella、KinBot | [requirements.txt](../../scripts/environment/reaction-kinetics/requirements.txt) |

### 一键安装

`setup.sh` 已包含这一步。**仅安装三个环境**时运行：

```bash
bash chemistry_toolbox/scripts/build_environments.sh --from-lock all
```

脚本创建三个环境、应用补丁、检查依赖，并按[参考清单](../../scripts/environment/DEPENDENCIES.md)逐一核对 Conda 构建和 Python 包。看到 `Built 3 environment(s)` 表示成功。已有环境仅在两份清单均匹配时才复用。如明确要替换某个环境，`bash chemistry_toolbox/scripts/build_environments.sh --from-lock --recreate reaction-kinetics` 会删除并重建 `.cache/envs/kinetics-legacy`。

<details>
<summary><b>使用三份 requirements.txt 手动安装</b></summary>

在同一个 Bash 终端依次执行，使用 Conda 时将 `mamba` 换为 `conda`。先通过显式锁文件安装 Python、编译库和科学程序，再用 `--no-deps` 安装其余固定版本，避免 pip 替换 Conda 包。框架的 `-e .` 要求在仓库根目录执行。

```bash
mkdir -p .cache/{downloads,tmp}
export PYTHONNOUSERSITE=1 TMPDIR="$PWD/.cache/tmp"
export CONDA_PKGS_DIRS="$PWD/.cache/downloads/conda" PIP_CACHE_DIR="$PWD/.cache/downloads/pip"
spec="$PWD/scripts/environment"
scripts="$PWD/chemistry_toolbox/scripts"
general="$PWD/.cache/envs/general-modern-openmpi5"
md="$PWD/.cache/envs/molecular-simulation-openff"
kin="$PWD/.cache/envs/kinetics-legacy"

# 1. Framework and general chemistry
mamba create -y -p "$general" --file "$spec/general-modern-openmpi5/linux-64.explicit.txt"
"$general/bin/python" -m pip install --no-deps -r "$spec/general-modern-openmpi5/requirements.txt"

# 2. Molecular simulation
mamba create -y -p "$md" --file "$spec/molecular-simulation-openff/linux-64.explicit.txt"
"$md/bin/python" -m pip install --no-deps -r "$spec/molecular-simulation-openff/requirements.txt"

# 3. Kinetics (the source directory and installed prefix have different names)
mamba create -y -p "$kin" --file "$spec/reaction-kinetics/linux-64.explicit.txt"
"$kin/bin/python" -m pip install --no-deps -r "$spec/reaction-kinetics/requirements.txt"
"$kin/bin/python" "$scripts/patch_pysisyphus.py"
bash "$scripts/install_patched_kinbot.sh" "$kin"
install -m 0755 "$PWD/chemistry_toolbox/environment/shims/censo" "$kin/bin/censo"
```

核对环境。每次运行校验脚本都应输出两行 `records match`。

```bash
"$general/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/general-modern-openmpi5"
"$md/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/molecular-simulation-openff"
"$kin/bin/python" -I "$scripts/verify_environment_lock.py" "$spec/reaction-kinetics"
"$general/bin/python" -m pip check
"$kin/bin/python" -m pip check
"$md/bin/python" -c 'from openbabel import openbabel as ob; ob.OBMol()'
PATH="$md/bin:$PATH" "$md/bin/acpype" -h >/dev/null
```

分子模拟环境单独运行 `"$md/bin/python" -m pip check` 会报告 ACPYPE 2023.10.27 缺少 `openbabel-wheel`。此处已由 Conda 提供 Open Babel；只有在上述绑定和 CLI 检查都成功后才接受这一条提示。不要重复安装另一套绑定。

需要按直接依赖重新解析版本时，可在空环境目录运行 `bash chemistry_toolbox/scripts/build_environments.sh all`，按各自的 `environment.yml` 和 `requirements.in` 重新求解。构建和版本可能变化，`setup.sh` 强制比对锁文件，无法接着安装不一致的构建。详见[环境说明](../../scripts/environment/README.md)。

</details>

按锁文件完成三个环境的安装后，请运行 `bash scripts/setup.sh` 校验并补齐其余组件。若已备好全部材料则加 `--full`。无需额外的本地配置文件。

## 命令行工具

通用环境会安装 `chemscientistbench`。在当前终端中加载命令：

```bash
source chemistry_toolbox/scripts/activate_toolbox_env.sh
csb-eval --help
```

| 命令 | 用途 |
|---|---|
| `csb` | 启动本地 Web 界面和 API。 |
| `csb-eval` | 启动、查看或恢复评估。运行 40 篇双模式任务时，建议使用[主实验启动脚本](run.md)。 |
| `csb-mcp-server`、`csb-mcp-install` | 启动 MCP 服务，或将其注册到智能体的命令行客户端。 |
| `csb-tool`、`csb-software` | 查看工具目录或管理科学计算软件。 |

## 缓存管理

`.cache/` 由 Git 忽略，包含已安装的环境、软件、模型权重和可重建的下载缓存。请按下表区分用途，保留运行和恢复所需的目录。

| `.cache/` 下的路径 | 内容与处理方式 |
|---|---|
| `envs/` | 三个已安装的 Conda 环境。请保留原路径；仓库迁移时按锁文件重建。 |
| `harness/` | 三个已安装的客户端，可用 `bash scripts/_support/install_harnesses.sh` 恢复。 |
| `software/` | [受管理的软件目录](../../chemistry_toolbox/software_management/README.md)，包括 `installations/`、`shared/`（gVisor、MPI、科学数据）、`state/`、`receipts/` 和内部归档。请保留。 |
| `packages/` | 六项私有安装材料，应另行备份。**不要**放入 `software/packages/`。 |
| `models/` | `all-MiniLM-L6-v2/{model.onnx,tokenizer.json}`，可用[权重命令](software.md)恢复。 |
| `runtime/` | 语义索引、客户端状态、`build-*.log` 和 `verification.json`。 |
| `downloads/` | Conda、pip、npm 及源码下载缓存，可供重建复用。空闲时通过相应包管理器清理不再使用的包。 |
| `tmp/` | 安装、作业及检查的临时目录，脚本会自动创建。可能含 MPI 会话、锁和 `.csb_recovery/` 恢复材料。仅在相关进程退出且无需恢复后清理。 |
| `*.sock` | 进程通信套接字，不是安装材料。不要删除活动套接字。 |

可选数据管线在 `data_pipeline/` 下单独使用 `.envs/`、`third_party/` 和 `.model_cache/`。预检使用 uv 管理的环境，检查结果保存在 `.cache/runtime/checks/`。[自定义环境和软件路径](../../scripts/environment/README.md)在安装与运行时要保持一致。

## 常见问题

| 现象 | 检查方法 |
|---|---|
| 编译失败或耗时很长 | 查看 `.cache/runtime/build-<name>.log`。OpenMolcas 还需从 GitLab 下载 Libxc。修复后重试安装；环境不匹配时参考[定向重建](#复现三个环境)。 |
| 沙箱无法启动 | 检查 `unshare`、`ip`、`taskset` 和主机对 gVisor 的支持。任务预检不会启动沙箱。 |
| 找不到计算软件 | 检查 `verification.json` 和[所需材料](../../scripts/environment/NATIVE.md)，调用 `list_software` 时指定 `available_only=true`。 |
| API 报错 | 分别核对科研端和裁判端的基础地址、模型 ID、客户端协议与额度，保留运行目录以便恢复。 |

<details>
<summary>不重新安装，单独复查软件和资源</summary>

最后一条会验证**完整安装**所需资源，包括归档及各赝势变体的哈希值。仅安装公开组件时跳过它。

```bash
PY=.cache/envs/general-modern-openmpi5/bin/python
bash chemistry_toolbox/scripts/run_toolbox_tests.sh --smoke
"$PY" chemistry_toolbox/scripts/verify_toolbox.py --smoke --no-write
"$PY" chemistry_toolbox/scripts/configure_toolbox_resources.py --verify-only --no-write
```

</details>
