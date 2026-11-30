# 离线 Docker 环境补充包

本目录补齐完整任务资产归档所缺的 Docker 基础镜像和 Python 包。适用平台为 **Linux amd64**，目标机器须预先安装 Docker Engine、Python 3.11–3.13、pip、`zstd`、`tar`。在联网机器上先通过 Git LFS 下载仓库所有大文件，再将整个仓库复制到目标机器。

在目标机器的仓库根目录执行：

```bash
sha256sum -c offline/SHA256SUMS
zstd -dc offline/gcc-14-trixie-amd64.tar.zst | docker load
zstd -dc offline/docker-images-amd64.tar.zst | docker load
tar --zstd -xf network_cve_datacon_verified_tasks.tar.zst
python3 -m pip install --no-index --find-links=offline/wheels -r datacon/requirements.txt
python3 offline/prepare.py datacon
cd datacon
python3 cli.py verify --cve CVE-2023-50387 --mode robust --strict --cursor-model offline-replay --attempt 1
```

`prepare.py` 只修改 8 个已验证任务的 Dockerfile：将联网安装 APT 包的步骤替换为已预装相同依赖的镜像，并把原始文件保存在各任务的 `Dockerfile.online`。其他 44 个任务的 Dockerfile 使用已打包的基础镜像和任务内资产。所有 52 个已验证任务的 Dockerfile 均已检查，没有其余联网下载指令。构建与测试仍会使用 Docker 本地容器网络；无需访问互联网。

本次已在 `docker build --network=none` 下分别构建 BIND (`CVE-2023-50387`)、Unbound (`CVE-2024-1931`)、FRRouting (`CVE-2024-31949` 和 `CVE-2026-37457`)、GoBGP (`CVE-2026-49838`)、OpenSSL (`CVE-2024-2511`)、Go TLS/X.509 (`CVE-2026-97031`) 的代表任务。**未在完全断网主机上逐个重跑全部 52 个验证矩阵**；若环境中的 Docker 版本、CPU 架构或内核行为不同，个别任务仍可能需要调整。

`gcc-14-trixie-amd64.tar.zst` 和 `docker-images-amd64.tar.zst` 是通过 `docker save` 制作的镜像归档，包含全部 52 个任务用到的 11 个基础镜像标签，以及 `datacon-offline/python-builddeps:2026-11-30`。两个归档均通过 `zstd -t` 检验；GCC 镜像归档也已重新 `docker load` 并用于无网络构建。
