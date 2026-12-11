import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULTS_WITHOUT_OPENCLASH = (
    "access-localization,services,observability,memory-boost,connectivity,usb-network"
)


class V2ProfileTests(unittest.TestCase):
    def assemble_and_validate(self, *selection: str) -> set[str]:
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config"
            for script, extra in (
                ("assemble_config", ("--output", str(config))),
                (
                    "check_package_plan",
                    ("--config", str(config), "--config-phase", "assembled",
                     "--output", str(Path(directory) / "report.md")),
                ),
            ):
                result = subprocess.run(
                    [sys.executable, f"scripts/{script}.py", *extra, *selection],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            return set(config.read_text(encoding="utf-8").splitlines())

    def test_default_keeps_single_proxy_and_nss(self) -> None:
        config = self.assemble_and_validate()
        for marker in (
            "CONFIG_PACKAGE_luci-app-openclash=y",
            "# CONFIG_LUCI_APP_OPENCLASH_INCLUDE_CORE is not set",
            "CONFIG_ATH11K_NSS_SUPPORT=y",
            "CONFIG_NSS_FIRMWARE_VERSION_11_4=y",
            "CONFIG_TARGET_qualcommax_ipq60xx_DEVICE_jdcloud_re-cs-02=y",
        ):
            self.assertIn(marker, config)
        for package in (
            "luci-app-passwall", "luci-i18n-passwall-zh-cn", "docker",
            "luci-i18n-dockerman-zh-cn", "samba4-server", "luci-i18n-samba4-zh-cn",
            "luci-app-diskman", "luci-i18n-diskman-zh-cn",
        ):
            self.assertNotIn(f"CONFIG_PACKAGE_{package}=y", config)

    def test_opt_in_restores_storage_and_docker(self) -> None:
        config = self.assemble_and_validate("--optional-profiles", "storage-nas,docker")
        for package in ("docker", "luci-i18n-dockerman-zh-cn", "samba4-server",
                        "luci-i18n-samba4-zh-cn", "luci-app-diskman", "luci-i18n-diskman-zh-cn"):
            self.assertIn(f"CONFIG_PACKAGE_{package}=y", config)

    def test_passwall_can_replace_openclash(self) -> None:
        config = self.assemble_and_validate(
            "--replace-default-optional-profiles", "--optional-profiles",
            f"{DEFAULTS_WITHOUT_OPENCLASH},passwall",
        )
        self.assertIn("CONFIG_PACKAGE_luci-app-passwall=y", config)
        self.assertIn("CONFIG_PACKAGE_luci-i18n-passwall-zh-cn=y", config)
        self.assertNotIn("CONFIG_PACKAGE_luci-app-openclash=y", config)


if __name__ == "__main__":
    unittest.main()
