"""Regression checks for DANTE's user-facing product identity.

These checks intentionally do not reject legacy package/class identifiers:
those require a separately validated migration plan.
"""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]


class DanteIdentityTest(unittest.TestCase):
    def test_gradle_root_project_is_dante(self):
        settings = (ROOT / "settings.gradle.kts").read_text(encoding="utf-8")
        self.assertRegex(settings, r'rootProject\.name\s*=\s*"DANTE"')

    def test_android_app_label_is_dante(self):
        strings = ET.parse(ROOT / "app/src/main/res/values/strings.xml").getroot()
        app_name = strings.find("./string[@name='app_name']")
        self.assertIsNotNone(app_name)
        self.assertEqual(app_name.text, "DANTE")

    def test_android_launcher_and_themes_use_dante_artwork(self):
        manifest = (ROOT / "app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
        self.assertIn("@style/Theme.DANTE", manifest)
        self.assertNotIn("@style/Theme.Mika", manifest)

        launcher = (ROOT / "app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml").read_text(encoding="utf-8")
        self.assertIn("@drawable/dante_launcher_art", launcher)
        self.assertNotIn("@drawable/mika_launcher_art", launcher)

        artwork = ROOT / "app/src/main/res/drawable/dante_launcher_art.xml"
        self.assertTrue(artwork.is_file(), "DANTE launcher artwork must exist")
        self.assertIn("#1BC6E8", artwork.read_text(encoding="utf-8"))

        for theme_path in (
            ROOT / "app/src/main/res/values/themes.xml",
            ROOT / "app/src/main/res/values-night/themes.xml",
        ):
            theme = theme_path.read_text(encoding="utf-8")
            self.assertIn('name="Theme.DANTE"', theme)
            self.assertIn("@color/dante_bg", theme)
            self.assertNotIn("Theme.Mika", theme)

    def test_spanish_product_strings_do_not_expose_mika(self):
        path = ROOT / "app/src/main/res/values-es/strings.xml"
        content = path.read_text(encoding="utf-8")
        self.assertNotRegex(content, re.compile(r"\bMika\b", re.IGNORECASE))

    def test_default_product_strings_do_not_expose_mika(self):
        path = ROOT / "app/src/main/res/values/strings.xml"
        content = path.read_text(encoding="utf-8")
        self.assertNotRegex(content, re.compile(r"\bMika\b", re.IGNORECASE))

    def test_development_variants_use_dante_brand(self):
        gradle = (ROOT / "app/build.gradle.kts").read_text(encoding="utf-8")
        self.assertIn('resValue("string", "app_name", "DANTE Dev")', gradle)
        self.assertIn('resValue("string", "app_name", "DANTE Logs")', gradle)

    def test_default_assistant_identity_is_dante(self):
        prompt = (ROOT / "core/src/main/kotlin/com/wangzan101/mika/core/prompt/PersonaPrompt.kt").read_text(encoding="utf-8")
        self.assertIn('const val DEFAULT_NICKNAME = "DANTE"', prompt)
        renamed = (ROOT / "core/src/main/resources/prompts/persona/renamed.md").read_text(encoding="utf-8")
        self.assertIn("DANTE is the name of the app", renamed)

    def test_persona_labels_are_localized_to_dante(self):
        resource_root = ROOT / "app/src/main/res"
        persona_files = list(resource_root.glob("values*/strings_persona.xml"))
        self.assertTrue(persona_files, "persona translations must exist")
        for path in persona_files:
            self.assertNotRegex(path.read_text(encoding="utf-8"), re.compile(r"(?im)^You are Mika\b|Mika is the name of the app", re.IGNORECASE), str(path))

    def test_settings_labels_are_localized_to_dante(self):
        resource_root = ROOT / "app/src/main/res"
        settings_files = list(resource_root.glob("values*/strings_settings.xml"))
        self.assertTrue(settings_files, "settings translations must exist")
        for path in settings_files:
            self.assertNotRegex(path.read_text(encoding="utf-8"), re.compile(r"\bMika\b", re.IGNORECASE), str(path))

    def test_primary_ui_resources_do_not_expose_inherited_brand(self):
        resource_root = ROOT / "app/src/main/res"
        locales = [path for path in resource_root.glob("values*") if path.is_dir()]
        self.assertTrue(locales, "localized Android resource directories must exist")
        for locale_dir in locales:
            files = list(locale_dir.glob("strings*.xml"))
            for path in files:
                # Resource keys may retain historical identifiers (for example
                # phone_setup_mika_working); only rendered values are user-facing.
                root = ET.parse(path).getroot()
                for item in root.findall("string"):
                    value = item.text or ""
                    # Apache-2.0 attribution of the upstream project is a legal notice, not branding.
                    if item.attrib.get("name") == "about_author":
                        self.assertTrue(value.startswith("DANTE"), f"{path}: attribution must lead with DANTE")
                        self.assertIn("Apache-2.0", value)
                        continue
                    self.assertNotRegex(value, re.compile(r"\bMika\b", re.IGNORECASE), f"{path}:{item.attrib.get('name')}")
                    self.assertNotRegex(value, re.compile(r"github\.com/wangzan101/(?:mika|DANTE)", re.IGNORECASE), f"{path}:{item.attrib.get('name')}")

    def test_hark_execution_discipline_is_present(self):
        prompt = (ROOT / "core/src/main/resources/prompts/capabilities/general.md").read_text(encoding="utf-8")
        self.assertIn("HARK PRO — complex task discipline", prompt)
        self.assertIn("Verify results against the original acceptance criteria", prompt)
        self.assertIn("Never claim Hermes, Codex, Termux", prompt)
        self.assertIn("Do not present partial work as complete", prompt)

    def test_prompt_surface_snapshots_use_dante_identity(self):
        root = ROOT / "core/src/test/resources/prompt-surface"
        # tools.txt is a generated inventory of internal tool contracts and
        # legacy package/command identifiers, not assistant-facing prompt copy.
        snapshots = [p for p in root.rglob("*.txt") if p.name != "tools.txt"]
        self.assertTrue(snapshots, "prompt surface snapshots must exist")
        for path in snapshots:
            snapshot = path.read_text(encoding="utf-8")
            # Strip stable inherited API identifiers, not natural-language brand mentions.
            snapshot = re.sub(r"\bmika_[a-z0-9_]+\b", "", snapshot, flags=re.IGNORECASE)
            snapshot = re.sub(r"\bmika\.(?:snapshot|read|queryAll|query|text|tap|type|scroll|navigate|wait|log)\b", "", snapshot, flags=re.IGNORECASE)
            snapshot = re.sub(r"/opt/mika/skills|\bMIKA_DISPLAY_ID\b|\bmika:[^\s]+", "", snapshot, flags=re.IGNORECASE)
            # The web capability deliberately exposes the inherited \`mika\`
            # JavaScript bridge to preserve existing browser-script contracts.
            # It is an API identifier, not the assistant's displayed identity.
            # The lowercase `mika` token is an inherited browser bridge API;
            # preserve case-sensitive detection of the branded name `Mika`.
            snapshot = re.sub(r"\bmika\b", "browser_api", snapshot)
            self.assertNotRegex(snapshot, re.compile(r"\bMika\b"))

    def test_runtime_principles_and_miniapp_guidance_use_dante(self):
        principles = (ROOT / "core/src/main/resources/prompts/system/principles.md").read_text(encoding="utf-8")
        miniapps = (ROOT / "core/src/main/resources/prompts/capabilities/miniapp.md").read_text(encoding="utf-8")
        web = (ROOT / "core/src/main/resources/prompts/capabilities/web.md").read_text(encoding="utf-8")
        self.assertIn("DANTE uses that block", principles)
        self.assertNotRegex(principles, re.compile(r"\bMika\b", re.IGNORECASE))
        self.assertIn("small tools DANTE built", miniapps)
        self.assertNotRegex(miniapps, re.compile(r"\bMika\b", re.IGNORECASE))
        self.assertIn("DANTE's browser", web)
        # Lowercase `mika` is the inherited browser bridge API; only the branded name is forbidden here.
        self.assertNotRegex(web, re.compile(r"\bMika\b"))

    def test_shared_download_directory_uses_dante(self):
        exporter = (ROOT / "app/src/main/java/com/wangzan101/mika/media/ShareFileExporter.kt").read_text(encoding="utf-8")
        self.assertIn('const val DIRECTORY = "Download/DANTE/share"', exporter)
        self.assertNotIn("Download/Mika/share", exporter)

    def test_readme_is_honest_about_inherited_code(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertTrue(readme.startswith("# DANTE"))
        self.assertIn("base técnica Android preexistente", readme)
        self.assertIn("No es una versión terminada", readme)


    def test_active_mcp_guidance_uses_dante_documentation(self):
        guide = ROOT / "docs/DANTE_MCP_SETUP.md"
        self.assertTrue(guide.is_file(), "DANTE MCP setup guide must exist")
        for locale in ("values", "values-es", "values-zh"):
            content = (ROOT / "app/src/main/res" / locale / "strings_mcp.xml").read_text(encoding="utf-8")
            self.assertIn("dante1k/dante-assistant-android-clean/blob/public-clean/docs/DANTE_MCP_SETUP.md", content)
            self.assertNotIn("wangzan101/DANTE", content)
            self.assertNotIn("wangzan101/Mika", content)

    def test_share_examples_link_to_the_current_repository(self):
        for locale in ("values", "values-es"):
            content = (ROOT / "app/src/main/res" / locale / "strings_chat.xml").read_text(encoding="utf-8")
            self.assertIn("https://github.com/dante1k/dante-assistant-android-clean", content)
            self.assertNotIn("github.com/wangzan101/mika", content)
            self.assertNotIn("github.com/wangzan101/DANTE", content)


if __name__ == "__main__":
    unittest.main()


class DanteDistributionTest(unittest.TestCase):
    def test_about_screen_does_not_show_upstream_author_contacts(self):
        about = (ROOT / "app/src/main/java/com/wangzan101/mika/about/ui/AboutScreen.kt").read_text(encoding="utf-8")
        self.assertNotIn("MikaLinks.X", about)
        self.assertNotIn("AboutCopy.GROUP, first", about)
        self.assertIn("R.drawable.dante_launcher_art", about)

    def test_updates_and_voice_packs_use_separate_release_roots(self):
        links = (ROOT / "app/src/main/java/com/wangzan101/mika/about/MikaLinks.kt").read_text(encoding="utf-8")
        self.assertIn('REPO = "https://github.com/dante1k/dante-assistant-android-clean"', links)
        self.assertIn("VOICE_MODELS_RELEASES", links)
        urls = (ROOT / "app/src/main/java/com/wangzan101/mika/download/DownloadUrls.kt").read_text(encoding="utf-8")
        self.assertIn("packRelease", urls)

    def test_release_workflow_never_publishes_stable_directly(self):
        wf = (ROOT / ".github/workflows/dante-release.yml").read_text(encoding="utf-8")
        self.assertIn("--draft", wf)
        self.assertIn("--prerelease", wf)
        self.assertIn("verify --print-certs", wf)

