from frappe.www.login import get_context as get_frappe_login_context

no_cache = True


def get_context(context):
	# Reaproveita o contexto do login do Frappe: redirect-to validado, provedores de Social Login Key já
	# configurados (provider_logins) e disable_signup. Só o HTML desta página é próprio.
	get_frappe_login_context(context)
	context.full_width = True
	return context
