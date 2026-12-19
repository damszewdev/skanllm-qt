# skanLLM — frontend Qt

Desktopowy interfejs PySide6 dla skanLLM. Silniki OCR, pipeline, redakcja AI,
eksport i CLI mieszkają w osobnym, minimalnym repozytorium backendu
[`damszewdev/skanllm`](https://github.com/damszewdev/skanllm); to repozytorium
dodaje tylko okno Qt, polecenie `skanllm-qt`, wpis w menu i pakowanie AppImage.

Nazwa w menu programów to nadal **skanLLM**.

## Instalacja ze źródeł

```bash
git clone https://github.com/damszewdev/skanllm.git
git clone https://github.com/damszewdev/skanllm-qt.git
cd skanllm-qt
python3 -m venv .venv
.venv/bin/pip install -e '../skanllm[pdf]'
.venv/bin/pip install -e .
.venv/bin/skanllm-qt
```

Zamiast sąsiedniego katalogu można zainstalować backend z gita:

```bash
pip install "skanllm[pdf] @ git+https://github.com/damszewdev/skanllm.git"
```

AppImage zawiera oba pakiety: `skanllm-qt` otwiera UI Qt, `skanllm` to CLI
backendu, a główny plik AppImage bez argumentów otwiera UI, a z argumentami
uruchamia CLI.

## Testy

```bash
QT_QPA_PLATFORM=offscreen .venv/bin/python -m unittest discover -s tests -q
```

Testy importują `skanllm_core` z zainstalowanego backendu. Strażniki układu i
UX są w `tests/test_ui_layout.py`, `tests/test_ux.py` oraz
[`docs/UX.md`](docs/UX.md).

## AppImage

Podpisany AppImage x86_64 buduje się w kontenerze Arch Linux z `quick-sharun`.
Potrzebuje źródeł backendu jako sąsiedniego katalogu (`../skanllm` lub
`../skanLLM`) albo ścieżki w `SKANLLM_BACKEND`:

```bash
sh scripts/build_appimage.sh
# albo bezpośrednio w kontenerze Arch:
SKANLLM_BACKEND=/sciezka/do/skanllm sh scripts/build_appimage_in_container.sh
```

Wynik: `dist/skanllm-<wersja>-x86_64.AppImage`. Tagi wydań `v*` i workflow
wydania GitHub mieszkają w repozytorium backendu; workflow pobiera to
repozytorium i buduje AppImage przez `scripts/build_appimage_in_container.sh`.
Klucz publiczny do weryfikacji podpisu to
[`packaging/appimage-signing-key.asc`](packaging/appimage-signing-key.asc).

Drugi frontend: [`damszewdev/skanllm-nativeshell`](https://github.com/damszewdev/skanllm-nativeshell).

## Licencja

MIT — zobacz [`LICENSE`](LICENSE).
