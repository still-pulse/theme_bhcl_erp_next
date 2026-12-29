app_name = "bhcl_theme"
app_title = "BHCL Theme"
app_publisher = "Gregory Cardoso"
app_description = "Tema visual do Desk (CSS, login customizado, traducoes pt-BR) do Next BHCL"
app_email = "gregorycardosogravinez@gmail.com"
app_license = "mit"

required_apps = ["frappe/frappe@version-15"]

app_include_css = [
	"/assets/bhcl_theme/css/desk_theme.css?v=20261109a",
	"/assets/bhcl_theme/css/desk_controls.css?v=20261109a",
	"/assets/bhcl_theme/css/desk_liquid_glass.css?v=20261109a",
	"/assets/bhcl_theme/css/ind_tiles.css?v=20261109a",
]
app_include_js = "/assets/bhcl_theme/js/desk_theme.js?v=20261109a"
