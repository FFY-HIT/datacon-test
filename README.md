# 网络协议 CVE 复现任务

本仓库收录约 100 个 DNS、BGP、TLS、DNSSEC 等网络协议相关 CVE 的候选清单，以及使用 [FFY-HIT/datacon](https://github.com/FFY-HIT/datacon) 完成的复现结果。当前有 **52 个任务通过严格验证**。其余候选仍应按 `network_protocol_repro_status.csv` 的状态判断，不能视为已复现。

## 文件

- `network_protocol_cves_100.csv`：候选 CVE 清单。
- `network_protocol_repro_status.csv`：逐项复现状态和证据路径。
- `network_cve_task_sources_preview.zip`：小型预览包，缺少大文件，不能独立运行。
- `BUNDLE_README.md`、`BUNDLE_MANIFEST.json`：完整任务归档的使用说明与文件清单。
- `network_cve_datacon_verified_tasks.tar.zst`：52 个已验证任务的完整**任务资产**归档（约 1.5 GB，通过 Git LFS 存储）。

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

Docker Engine 需要自行安装。归档包含任务源码、补丁、预置资产、复现结果和证据，但**没有包含全部 Docker 基础镜像及系统软件包仓库**。部分任务在首次构建时需要联网；因此此归档目前尚不能保证在完全断网的主机上重建全部 52 个 Docker 环境。详见 `BUNDLE_README.md`。

## 结果解读

`network_protocol_repro_status.csv` 为状态的准确信息来源。严格验证通过表示对应任务在本次环境中成功运行，不等于所有候选 CVE 均获得复现。`CVE-2023-50868` 的 KeyTrap 向量归属有误，已在状态表中标记，请勿把该项当成独立、正确归属的复现证据。
