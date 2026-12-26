import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "check_site.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


class CheckSiteTest(unittest.TestCase):
    def run_check(self, name: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(FIXTURES / name)],
            capture_output=True,
            text=True,
        )

    def copy_fixture(self, name: str) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        destination = Path(temp.name) / name
        shutil.copytree(FIXTURES / name, destination)
        return destination

    def run_check_dir(self, root: Path) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(root)],
            capture_output=True,
            text=True,
        )

    def test_good_tree_passes(self):
        result = self.run_check("good")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.strip(), "")

    def test_ignores_non_public_directories(self):
        result = self.run_check("ignored-dirs")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_internal_link_missing_file(self):
        result = self.run_check("broken-internal")
        self.assertEqual(result.returncode, 1)
        self.assertIn("LINK-INTERNAL", result.stdout)

    def test_empty_href(self):
        result = self.run_check("broken-empty")
        self.assertEqual(result.returncode, 1)
        self.assertIn("LINK-EMPTY", result.stdout)

    def test_page_without_og_image(self):
        result = self.run_check("broken-head")
        self.assertEqual(result.returncode, 1)
        self.assertIn("HEAD-REQUIRED", result.stdout)

    def test_hreflang_not_reciprocal(self):
        result = self.run_check("broken-hreflang")
        self.assertEqual(result.returncode, 1)
        self.assertIn("HREFLANG", result.stdout)

    def test_twins_link_different_hosts(self):
        result = self.run_check("broken-parity")
        self.assertEqual(result.returncode, 1)
        self.assertIn("PARITY", result.stdout)

    def test_french_only_page_needs_no_english_twin(self):
        result = self.run_check("french-only")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.strip(), "")

    def test_english_page_without_french_twin(self):
        result = self.run_check("broken-orphan-en")
        self.assertEqual(result.returncode, 1)
        self.assertIn("HREFLANG", result.stdout)

    def test_hreflang_pointing_at_itself(self):
        result = self.run_check("broken-hreflang-self")
        self.assertEqual(result.returncode, 1)
        self.assertIn("HREFLANG", result.stdout)

    def test_stylesheet_link_missing_file(self):
        result = self.run_check("broken-link-href")
        self.assertEqual(result.returncode, 1)
        self.assertIn("LINK-INTERNAL", result.stdout)

    def test_french_typography_in_meta_description(self):
        result = self.run_check("broken-typo-attr")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FR-TYPO", result.stdout)

    def test_page_missing_from_sitemap(self):
        result = self.run_check("broken-sitemap")
        self.assertEqual(result.returncode, 1)
        self.assertIn("SITEMAP", result.stdout)

    def test_straight_apostrophe_in_french(self):
        result = self.run_check("broken-typo")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FR-TYPO", result.stdout)

    def test_blank_target_without_noopener(self):
        result = self.run_check("broken-rel")
        self.assertEqual(result.returncode, 1)
        self.assertIn("EXTERNAL-REL", result.stdout)

    def test_blank_target_without_window_cue(self):
        result = self.run_check("broken-cue")
        self.assertEqual(result.returncode, 1)
        self.assertIn("EXTERNAL-CUE", result.stdout)

    def test_internal_destination_missing_from_twin(self):
        result = self.run_check("broken-internal-parity")
        self.assertEqual(result.returncode, 1)
        self.assertIn("PARITY", result.stdout)

    def test_shared_chrome_matches_between_pages(self):
        result = self.run_check("chrome")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.strip(), "")

    def test_header_drift_between_pages(self):
        result = self.run_check("broken-chrome")
        self.assertEqual(result.returncode, 1)
        self.assertIn("CHROME", result.stdout)

    def test_french_only_link_on_english_page_needs_lang_and_cue(self):
        result = self.run_check("broken-lang-cue")
        self.assertEqual(result.returncode, 1)
        self.assertIn("LANG-CUE", result.stdout)

    def test_image_without_dimensions_or_alt(self):
        root = self.copy_fixture("good")
        page = root / "index.html"
        page.write_text(
            page.read_text().replace(
                '<img src="/assets/og.png" alt="" width="1" height="1">',
                '<img src="/assets/og.png">',
            )
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("IMG-ATTRS", result.stdout)

    def test_external_asset_host(self):
        root = self.copy_fixture("good")
        page = root / "index.html"
        page.write_text(
            page.read_text().replace(
                'src="/assets/og.png"', 'src="https://cdn.example.test/og.png"'
            )
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("EXTERNAL-ASSET", result.stdout)

    def test_external_asset_in_stylesheet(self):
        root = self.copy_fixture("good")
        assets = root / "assets"
        assets.mkdir(exist_ok=True)
        (assets / "site.css").write_text(
            'body { background: url("https://cdn.example.test/plate.webp"); }'
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("EXTERNAL-ASSET", result.stdout)

    def test_skip_link_missing_on_page_with_main(self):
        root = self.copy_fixture("chrome")
        page = root / "index.html"
        page.write_text(
            page.read_text().replace(
                '<a class="skip-link" href="#main">Aller au contenu</a>\n', ""
            )
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("SKIP-LINK", result.stdout)

    def test_skip_link_target_missing(self):
        root = self.copy_fixture("chrome")
        page = root / "index.html"
        page.write_text(page.read_text().replace('href="#main"', 'href="#absent"'))
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("SKIP-LINK", result.stdout)

    def test_motion_outside_reduced_motion_guard(self):
        root = self.copy_fixture("good")
        assets = root / "assets"
        assets.mkdir(exist_ok=True)
        (assets / "site.css").write_text(
            "html { scroll-behavior: smooth; }\n.hero { animation: rise 0.4s both; }\n"
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("MOTION", result.stdout)

    def test_motion_inside_reduced_motion_guard_passes(self):
        root = self.copy_fixture("good")
        assets = root / "assets"
        assets.mkdir(exist_ok=True)
        (assets / "site.css").write_text(
            "@media (prefers-reduced-motion: no-preference) {\n"
            "  html { scroll-behavior: smooth; }\n"
            "  .hero { animation: rise 0.4s both; }\n"
            "}\n"
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_minecraft_stamp_mismatch(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        stamps = {"": "26 décembre 2026", "premiers-pas/": "26 décembre 2026", "guide/": "17 décembre 2026"}
        urls = []
        for slug, stamp in stamps.items():
            path = root / "minecraft" / slug / "index.html"
            path.parent.mkdir(parents=True)
            url = f"https://example.test/minecraft/{slug}"
            urls.append(url)
            path.write_text(
                '<!doctype html>\n<html lang="fr"><head><meta charset="utf-8">'
                "<title>Test</title>"
                '<meta name="description" content="Page de test.">'
                f'<link rel="canonical" href="{url}">'
                '<meta property="og:title" content="Test">'
                '<meta property="og:description" content="Page de test.">'
                '<meta property="og:image" content="https://example.test/assets/og.png">'
                f'<meta property="og:url" content="{url}">'
                "</head><body><h1>Test</h1>"
                f'<p class="stamp">Mis à jour le {stamp}</p></body></html>\n'
            )
        (root / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{url}</loc></url>\n" for url in urls)
            + "</urlset>\n"
        )
        result = self.run_check_dir(root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("MINECRAFT-STAMP", result.stdout)


if __name__ == "__main__":
    unittest.main()
