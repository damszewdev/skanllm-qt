import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class QtPackagingTests(unittest.TestCase):
    def test_qt_frontend_is_a_separate_package(self):
        manifest = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        project = manifest["project"]
        self.assertEqual(project["name"], "skanllm-qt")
        self.assertEqual(project["scripts"]["skanllm-qt"], "skanllm_qt.qt:main")
        self.assertTrue(any(item.startswith("skanllm") for item in project["dependencies"]))
        self.assertTrue(any(item.startswith("PySide6") for item in project["dependencies"]))
        self.assertTrue((ROOT / "src/skanllm_qt/qt.py").is_file())

    def test_desktop_entry_keeps_display_name(self):
        desktop = (ROOT / "desktop/skanllm.desktop").read_text(encoding="utf-8")
        self.assertIn("Name=skanLLM", desktop)
        self.assertIn("Exec=skanllm-qt", desktop)

    def test_appimage_launchers_dispatch_cli_with_arguments(self):
        script = (ROOT / "scripts/package_appimage.sh").read_text(encoding="utf-8")
        self.assertIn("for name in skanllm skanllm-qt skanllm-appimage; do", script)
        marker = script.index('cat > "/usr/bin/$name" <<\'EOF\'')
        block = script[marker : marker + 300]
        self.assertIn('[ "$#" -eq 0 ]', block)
        self.assertIn("exec python3 -m skanllm_qt", block)
        self.assertIn("exec python3 -m skanllm_cli", block)

    def test_appimage_build_uses_separate_backend_repo(self):
        script = (ROOT / "scripts/build_appimage_in_container.sh").read_text(encoding="utf-8")
        self.assertIn("SKANLLM_BACKEND", script)
        self.assertTrue((ROOT / "packaging/Containerfile").is_file())
        self.assertTrue((ROOT / "packaging/appimage-signing-key.asc").is_file())


if __name__ == "__main__":
    unittest.main()
