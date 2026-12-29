# shellcheck shell=bash disable=SC2034
# What is specific to bhcl_theme in the CI. Read by ci/ci.sh; do not run it directly.
APP="bhcl_theme"
FRAPPE_REF="version-15"

server_site() {
	step "Install the app"
	bench --site "$SITE" install-app bhcl_theme
	step "Build the assets"
	bench build
	bench --site "$SITE" set-config allow_tests true
}
