app_name = "vspl"
app_title = "Velocis Test HRMS"
app_publisher = "Sourav Sinha"
app_description = "test hrms"
app_email = "sourav.sinha@velocis.co.in"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "vspl",
# 		"logo": "/assets/vspl/logo.png",
# 		"title": "Velocis Test HRMS",
# 		"route": "/vspl",
# 		"has_permission": "vspl.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

app_include_files = [
    "vspl/overrides.py"
]

app_include_css = "/assets/vspl/css/desk_theme-2.css"
web_include_css = "/assets/vspl/css/login_page9.css"

# override_js = {
#     "/frappe/public/js/frappe/views/workspace/workspace.js": "/vspl/public/js/workspace_custom.js",
# }

desk_include_js = [
    "/assets/vspl/js/desk/custom.js"
]

# app_include_css = "/assets/vspl/css/custom.css"
# app_include_js = "/assets/vspl/js/login_branding.js"


# include js, css files in header of desk.html
# app_include_css = "/assets/vspl/css/vspl.css"
# app_include_js = "/assets/vspl/js/custom.js"

# include js, css files in header of web template
# web_include_css = "/assets/vspl/css/vspl.css"
# web_include_js = "/assets/vspl/js/vspl.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "vspl/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "vspl/public/icons.svg"
#app_include_icons = "vspl/public/images/dummy_logo_vel.png"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "vspl.utils.jinja_methods",
# 	"filters": "vspl.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "vspl.install.before_install"
# after_install = "vspl.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "vspl.uninstall.before_uninstall"
# after_uninstall = "vspl.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "vspl.utils.before_app_install"
# after_app_install = "vspl.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "vspl.utils.before_app_uninstall"
# after_app_uninstall = "vspl.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "vspl.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"vspl.tasks.all"
# 	],
# 	"daily": [
# 		"vspl.tasks.daily"
# 	],
# 	"hourly": [
# 		"vspl.tasks.hourly"
# 	],
# 	"weekly": [
# 		"vspl.tasks.weekly"
# 	],
# 	"monthly": [
# 		"vspl.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "vspl.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "vspl.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "vspl.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["vspl.utils.before_request"]
# after_request = ["vspl.utils.after_request"]

# Job Events
# ----------
# before_job = ["vspl.utils.before_job"]
# after_job = ["vspl.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"vspl.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

