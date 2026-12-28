# 软件与权重

[ChemScientistBench](../../README_zh.md) · [全部指南](README.md) · [English](../software.md)

[环境准备](setup.md) · **软件与权重** · [运行评估](run.md) · [评分与复算](grading.md) · [项目结构](architecture.md)

## 选择安装范围

**仅公开组件**：无需密钥和私有材料。首次安装时保持 `.cache/packages/` 为空；如果已放入材料，脚本也会安装这些材料。

```bash
bash scripts/setup.sh
```

**完整软件清单**：先获取 ORCA 6.1.1、Gaussian 16 C.01、VASP 6.3.2 及赝势、Multiwfn 2026.7.15 Linux noGUI ZIP。按[获取渠道、编译方法和复制命令](../../scripts/environment/NATIVE.md#full-setup-prepare-six-inputs)准备以下六项材料，仅保存在本机：

```text
.cache/packages/
├── orca/
├── orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.run
├── gaussian/install/g16/
├── vasp/
├── potpaw54.zip
└── Multiwfn_2026.7.15_bin_Linux_noGUI.zip
```

ORCA 需同时保留整个安装目录和原始安装包。Gaussian 需包含 `g16` 和 `formchk`，VASP 需包含 `bin/{vasp_std,vasp_ncl}` 和 `testsuite/POTCARS/POTCAR.Si`。脚本不会代为接受许可或获取受限文件。

```bash
bash scripts/setup.sh --full
```

可以直接执行 `--full`，也可以先安装公开组件再补充材料。通过校验的环境会复用。[安装脚本](../../scripts/setup.sh)依次创建三个锁定环境、安装 gVisor 和三个智能体客户端、构建化学软件、下载 MiniLM 并生成检索索引，最后验证安装。详见[组件来源](#组件来源)和[手动复现](setup.md#复现三个环境)。

## 验证安装

```bash
bash scripts/run_main40.sh --dry-run
```

**安装检查和任务预检都要看**：

| 检查 | 预期结果 |
|---|---|
| `scripts/setup.sh` | 输出 `Setup passed`，验证两种 MCP 工具发现模式和 7 项示例计算。明细在 `.cache/runtime/verification.json`。 |
| 仅公开组件 | 查看本机可用后端。若未提供 Gaussian、Multiwfn、ORCA 或 VASP，依赖相应软件的操作将不可用。 |
| `--full` | **48/48** 个后端、**8/8** 项注册资源通过检查。 |
| 任务预检 | **80** 条就绪记录，不调用科研模型和裁判。 |

自动评分还要求 [Linux Landlock](../../evaluation/scoring/sandbox.py)。用独立的 Python 进程检查，预期输出 `Landlock OK`。系统调用被禁用时请更换兼容主机，或用 `--no-score` 只开展科研。

```bash
.cache/envs/general-modern-openmpi5/bin/python -c \
  'from evaluation.scoring.sandbox import restrict; restrict([], []); print("Landlock OK")'
```

安装检查没有覆盖所有科学方法。比较实验时请记录实际可用的软件，工具出现在目录中不代表相应后端已经安装。

## 组件来源

| 组件 | 获取方式 | 用途 |
|---|---|---|
| [公开软件与科学数据](../../scripts/environment/NATIVE.md#automatic-components) | `setup.sh` 构建或安装 AutoMeKin、BAGEL、Critic2、OpenMolcas、Open MPI 4.1.8、打过补丁的 KinBot 和 PyFrag。GPAW 数据及 NWChem 基组随环境安装。 | 本机计算与数据 |
| [人工准备的材料](../../scripts/environment/NATIVE.md#full-setup-prepare-six-inputs) | 获取授权副本，放在 `.cache/packages/`，使用 `--full` 安装。 | ORCA、Gaussian、VASP 及赝势、Multiwfn |
| [MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) | [脚本](../../chemistry_toolbox/scripts/cache_minilm_model.py)下载 AVX2 量化 ONNX 权重和分词器，校验 SHA-256，然后为 Action 与软件手册建立索引。 | CPU 语义检索 |
| OpenFF NAGL | `openff-nagl-models` 2025.9.0 随[分子模拟环境](../../scripts/environment/molecular-simulation-openff/linux-64.explicit.txt)安装。 | 分配分子部分电荷 |
| 科研与裁判模型 | 填写模型 ID、API 地址和凭据。安装器不下载大语言模型权重。 | 推理与评分 |
| MinerU | 仅在构建任务时通过[数据管线安装](../../data_pipeline/README_zh.md)下载解析权重。 | 可选的文档解析 |

**工具数量的区别。** 53 个家族包含原生软件和分析工具，48 个后端探测项与 [8 项注册资源](../../chemistry_toolbox/config/toolbox_resources.json)是另外两种统计口径。仓库不包含 CSD 数据库；需要时提供有权使用的本地 CIF。PubChem 需要联网，沙箱不提供通用网页搜索。

装好通用环境后，若只需恢复 MiniLM 和重建索引：

```bash
.cache/envs/general-modern-openmpi5/bin/python chemistry_toolbox/scripts/cache_minilm_model.py
```

## 智能体客户端

前两个客户端使用 [npm 锁文件](../../scripts/environment/harnesses/)安装，Antigravity 使用 SHA-256 校验下载包。仓库不分发客户端二进制文件。裁判使用 Codex CLI 0.165.0。`--effort` 控制 Codex、Claude Code 和 Antigravity。

| `RCB_AGENT` | 客户端 | 版本 | 科研端协议 |
|---|---|---|---|
| `codex` | Codex CLI | 0.165.0 | Responses API |
| `claude` | Claude Code | 2.1.312 | Anthropic Messages |
| `antigravity` | Antigravity CLI (`agy`) | 1.5.0 | Gemini 兼容接口 |

论文中的所有 Gemini 模型均使用 Antigravity CLI 1.5.0（`RCB_AGENT=antigravity`）运行。

请填写服务基础地址，末尾不要加 `/messages` 或 `:generateContent` 等具体操作。启动器保留 Codex 的基础路径，对 Claude Code 和 Antigravity 则自动去掉末尾的 `/v1`。

<details>
<summary>单独安装或检查客户端</summary>

```bash
bash scripts/_support/install_harnesses.sh
.cache/harness/codex-0.165.0/node_modules/.bin/codex --version
.cache/harness/claude-2.1.312/node_modules/.bin/claude --version
.cache/harness/antigravity-1.5.0/bin/agy --version
```

</details>
