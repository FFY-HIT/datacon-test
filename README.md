# 网络协议 CVE 复现任务

本仓库收录约 100 个 DNS、BGP、TLS、DNSSEC 等网络协议相关 CVE 的候选清单，以及使用 [FFY-HIT/datacon](https://github.com/FFY-HIT/datacon) 完成的复现结果。当前有 **52 个任务通过严格验证**。其余候选仍应按 `network_protocol_repro_status.csv` 的状态判断，不能视为已复现。

## 文件

- `network_protocol_cves_100.csv`：候选 CVE 清单。
- `network_protocol_repro_status.csv`：逐项复现状态和证据路径。
- `network_cve_task_sources_preview.zip`：小型预览包，缺少大文件，不能独立运行。
- `BUNDLE_README.md`、`BUNDLE_MANIFEST.json`：完整任务归档的使用说明与文件清单。
- `network_cve_datacon_verified_tasks.tar.zst`：52 个已验证任务的完整**任务资产**归档（约 1.5 GB，通过 Git LFS 存储）。
- `offline/`：Docker 基础镜像、Python 离线安装包、准备脚本和校验值（镜像归档也通过 Git LFS 存储）。
- `additional_cves/CVE-2023-31418/`：原 100 条清单之外的 Elasticsearch HTTP OOM Docker 对照复现、证据与计时。
- `additional_cves/`：另行指定的五项 CVE 的 Docker 对照、结果范围和[分阶段计时](additional_cves/README.md)。

## 使用完整任务资产包

安装 Git LFS 并克隆本仓库后，校验：

```bash
git lfs install
git clone https://github.com/FFY-HIT/datacon-test.git
cd datacon-test
sha256sum network_cve_datacon_verified_tasks.tar.zst
# c940423bcf3764128f4ac2fb5a6d14616f2206ba2dd31a05c4f7c6334a4b97a9
tar --zstd -xf network_cve_datacon_verified_tasks.tar.zst
cd datacon
python -m pip install -r requirements.txt
python cli.py verify --cve CVE-2023-50387 --mode robust --strict --cursor-model local-review --attempt 1
```

若要在断网机器上构建，请先在联网机器上完成 Git LFS 下载，再将整个仓库复制过去，按 [离线运行说明](offline/README.md) 加载镜像并执行 `offline/prepare.py`。Docker Engine 需要预先安装。仅下载任务资产归档本身仍不足以离线构建；归档内的 `BUNDLE_README.md` 说明的是单独归档的限制。离线补充包已对六类产品各选一个代表任务做无网络构建测试，尚未在完全断网主机上逐个重跑全部 52 个验证矩阵。

## 结果解读

`network_protocol_repro_status.csv` 为状态的准确信息来源。严格验证通过表示对应任务在本次环境中成功运行，不等于所有候选 CVE 均获得复现。`CVE-2023-50868` 的 KeyTrap 向量归属有误，已在状态表中标记，请勿把该项当成独立、正确归属的复现证据。
