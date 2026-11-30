# Datacon verified CVE task bundle

This archive contains 52 independently verified task directories, the datacon CLI/framework, each task's bundled assets, result JSON and raw evidence. Extract with:

    tar --zstd -xf network_cve_datacon_verified_tasks.tar.zst

Run a task on a Docker-capable machine from the extracted `datacon` directory, for example:

    python cli.py verify --cve CVE-2023-50387 --mode robust --strict --cursor-model local-review --attempt 1

The Python dependency is in `requirements.txt`. Task directories include README and recipe.json. The included CSV distinguishes verified tasks from unverified candidates and misattributed vectors. The factory's `rebuild_ok` flag is not an independent second source build.

**Air-gapped runtime limitation:** this archive includes each task's source archives, patches and prebuilt task assets, but does not include Docker Engine, all Docker base image layers, or OS package repository contents. Some Dockerfiles use `apt-get` or image pulls. Therefore a completely disconnected host cannot rebuild every image from this archive alone. Do not describe this archive as fully air-gapped runnable.

When using this archive with the `FFY-HIT/datacon-test` repository, see `offline/README.md` for Docker image archives, a Python wheelhouse, and a script that replaces the eight APT steps. The supplement is required for offline builds.
