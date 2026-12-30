import csv
import os

import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.translate import get_all_translations


def read_rows(language):
	# get_app_path scrubs its parts, which would turn "pt-BR.csv" into "pt_br.csv"
	path = os.path.join(frappe.get_app_path("bhcl_theme"), "translations", f"{language}.csv")
	with open(path, encoding="utf-8", newline="") as file:
		return list(csv.reader(file))


class TestTranslations(FrappeTestCase):
	def test_pt_fallback_is_a_copy_of_pt_br(self):
		self.assertEqual(read_rows("pt"), read_rows("pt-BR"))

	def test_site_serves_the_translations_of_the_app(self):
		served = get_all_translations("pt-BR")
		# Frappe keeps a trailing space that is part of the source string, and strips it otherwise
		wrong = {}
		for source, translated in read_rows("pt-BR"):
			found = served.get(source, served.get(source.strip()))
			if found != translated.strip():
				wrong[source] = found
		self.assertEqual(wrong, {})
