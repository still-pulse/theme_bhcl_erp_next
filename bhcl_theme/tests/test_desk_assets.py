import os
from urllib.parse import urlsplit

import frappe
from frappe.tests.utils import FrappeTestCase

PREFIX = "/assets/bhcl_theme/"


class TestDeskAssets(FrappeTestCase):
	def test_every_included_asset_exists(self):
		# a missing or mistyped path does not fail the install: the Desk just loses the theme
		includes = [
			url
			for hook in ("app_include_css", "app_include_js")
			for url in frappe.get_hooks(hook, app_name="bhcl_theme")
		]
		self.assertTrue(includes)
		for url in includes:
			with self.subTest(url=url):
				path = urlsplit(url).path
				self.assertTrue(path.startswith(PREFIX))
				self.assertTrue(
					os.path.isfile(frappe.get_app_path("bhcl_theme", "public", path.removeprefix(PREFIX)))
				)
