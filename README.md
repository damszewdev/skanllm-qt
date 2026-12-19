# skanLLM Qt frontend

PySide6 desktop frontend for skanLLM. The OCR engines, pipeline, AI editing,
export and CLI live in the separate minimal backend repository
[`damszewdev/skanllm`](https://github.com/damszewdev/skanllm); this repository
only adds the Qt window, the `skanllm-qt` command, the desktop entry and the
AppImage packaging.

The program menu display name stays **skanLLM**.

## Install from source

```bash
git clone https://github.com/damszewdev/skanllm.git
git clone https://github.com/damszewdev/skanllm-qt.git
cd skanllm-qt
python3 -m venv .venv
.venv/bin/pip install -e '../skanllm[pdf]'
.venv/bin/pip install -e .
.venv/bin/skanllm-qt
```

Instead of the sibling checkout you can install the backend from git:

```bash
pip install "skanllm[pdf] @ git+https://github.com/damszewdev/skanllm.git"
```

The AppImage bundles both packages: inside it `skanllm-qt` opens the Qt UI,
`skanllm` opens the Qt UI when called without arguments and runs the backend
CLI with arguments, and the main AppImage binary behaves the same way. This
keeps launchers such as AppImage Manager, which invoke the AppImage through a
`skanllm` symlink, opening the window instead of the CLI usage error.

## Tests

```bash
QT_QPA_PLATFORM=offscreen .venv/bin/python -m unittest discover -s tests -q
```

The tests import `skanllm_core` from the installed backend package. Layout and
UX guards live in `tests/test_ui_layout.py`, `tests/test_ux.py` and
[`docs/UX.md`](docs/UX.md).

## AppImage

The signed x86_64 AppImage is built in an Arch Linux container with
`quick-sharun`. It needs the backend source either as a sibling checkout
(`../skanllm` or `../skanLLM`) or through `SKANLLM_BACKEND`:

```bash
sh scripts/build_appimage.sh
# or directly in an Arch container:
SKANLLM_BACKEND=/path/to/skanllm sh scripts/build_appimage_in_container.sh
```

Output: `dist/skanllm-<version>-x86_64.AppImage`. GitHub Actions workflow
[`.github/workflows/appimage.yml`](.github/workflows/appimage.yml) builds the
AppImage on pushes/PRs, checks out the backend from `damszewdev/skanllm`, runs
Qt and backend tests, signs with `APPIMAGE_GPG_PRIVATE_KEY` when that secret is
configured in this repository, and publishes a GitHub release for `v*` tags.
The public signing key is [`packaging/appimage-signing-key.asc`](packaging/appimage-signing-key.asc).

Other frontend: [`damszewdev/skanLLM-nsh`](https://github.com/damszewdev/skanLLM-nsh).

## Licence

MIT — see [`LICENSE`](LICENSE).
