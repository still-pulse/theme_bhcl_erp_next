import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.utils import set_request
from frappe.website.serve import get_response_content

from bhcl_theme.www.login import get_context


class TestLoginPage(FrappeTestCase):
	def setUp(self):
		self.original_request = getattr(frappe.local, "request", None)
		frappe.local.flags.redirect_location = None

	def tearDown(self):
		frappe.set_user("Administrator")
		frappe.local.request = self.original_request
		frappe.local.flags.redirect_location = None

	def redirect_of(self, path, user_type="System User"):
		"""Open the page as a logged-in user and return where it sends them."""
		frappe.set_user("Administrator")
		frappe.session.data.user_type = user_type
		set_request(path=path)
		with self.assertRaises(frappe.Redirect):
			get_context(frappe._dict())
		return frappe.local.flags.redirect_location

	def test_guest_sees_the_custom_page(self):
		frappe.set_user("Guest")
		set_request(path="/login")
		html = get_response_content("login")
		self.assertIn("Acesse o Next BHCL", html)
		self.assertIn('href="/entrar"', html)

	def test_guest_context_has_no_header(self):
		frappe.set_user("Guest")
		set_request(path="/login")
		context = get_context(frappe._dict())
		self.assertTrue(context.no_header)
		self.assertTrue(context.full_width)

	def test_logged_in_user_follows_redirect_to(self):
		self.assertEqual(self.redirect_of("/login?redirect-to=/app/item"), "/app/item")

	def test_logged_in_system_user_goes_to_the_desk(self):
		self.assertTrue(self.redirect_of("/login").startswith("/app"))

	def test_logged_in_website_user_is_not_left_on_the_page(self):
		location = self.redirect_of("/login", user_type="Website User")
		self.assertTrue(location)
		self.assertNotEqual(location, "login")

	def test_redirect_to_login_does_not_loop(self):
		set_request(path="/login?redirect-to=login")
		context = get_context(frappe._dict())
		self.assertTrue(context.no_header)
		self.assertIsNone(frappe.local.flags.redirect_location)
