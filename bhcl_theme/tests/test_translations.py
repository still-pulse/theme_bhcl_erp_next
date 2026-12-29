import csv

import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.translate import get_all_translations


def read_rows(language):
	path = frappe.get_app_path("bhcl_theme", "translations", f"{language}.csv")
	with open(path, encoding="utf-8", newline="") as file:
		return list(csv.reader(file))


class TestTranslations(FrappeTestCase):
	def test_pt_fallback_is_a_copy_of_pt_br(self):
		self.assertEqual(read_rows("pt"), read_rows("pt-BR"))

	def test_site_serves_the_translations_of_the_app(self):
		served = get_all_translations("pt-BR")
		wrong = {
			source: served.get(source.strip())
			for source, translated in read_rows("pt-BR")
			if served.get(source.strip()) != translated.strip()
		}
		self.assertEqual(wrong, {})
