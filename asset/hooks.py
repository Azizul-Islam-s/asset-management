app_name = "asset"
app_title = "Asset"
app_publisher = "Azizul Islam"
app_description = "This is my custom app for Asset Maintenance"
app_email = "it.azizul@metrokd.com"
app_license = "mit"

# Apps
# ------------------

# @author: Azizul Islam
# Date: 2024-06-10
# app_include_css = ["/assets/asset/css/asset_dashboard.css"]
# app_include_js = ["/assets/asset/js/asset_dashboard.js"]

# # for global load
# app_include_js = [
#     "/assets/asset/js/asset_qr_code_scanner.js"
#     , "/assets/asset/js/asset_repair_problem_description.js"
# ]

# doctype_js = {
#     "Asset Repair": [
#         "public/js/asset_qr_code_scanner.js",
#         "public/js/asset_repair_problem_description.js"
#     ]
# }

# doctype_list_js = {
#     "Asset Repair": "public/js/asset_repair_list_filter_scanner.js"
# }

# doc_events = {
#     "Asset Repair": {
#         "on_update": "asset.custom_server_script.asset_repair_notification_send.send_notifications"
#     }
# }


fixtures = [
    # # Custom Fields
    # {"doctype": "Custom Field"},

    # # Property Setter
    # {"doctype": "Property Setter"},

    # Print Formats
    {
        "doctype": "Print Format",
        "filters": {
            "name": ["in", ["Asset QR Label", "Asset QR Print"]]
        }
    },

    # Reports
    {
        "doctype": "Report",
        "filters": {
            "name": ["in", ["Asset Repair Summary", "Active Downtime", 
            "Machine Breakdown Analysis", "Asset Repair Timings", 
            "Asset Downtime", "Mechanic Analysis", "Machine Analysis", "Mechanic and Electrician Working Information"]]
        }
    },

    # Dashboards
    {
        "doctype": "Dashboard",
        "filters": {
            "name": ["in", ["Asset Dashboard"]]
        }
    },

    # Only Asset Repair related Client Scripts
    {
        "doctype": "Client Script",
        "filters": {
            "dt": "Asset Repair",     # Doctype wise filter
            "enabled": 1              # Only enabled scripts
        }
    },

    # Only Asset Repair related Server Scripts
    {
        "doctype": "Server Script",
        "filters": {
            "reference_doctype": "Asset Repair",  # Doctype linked script
            "disabled": 0                           # Only enabled scripts
        }
    },

    # Dashboard Charts
    # -----------------------
    {
        "doctype": "Dashboard Chart",
        "filters": {
            "name": ["in", [
                "Active Downtime",
                "Machine Breakdown Analysis",
                "Mechanic Analysis",
                "Machine Analysis"
            ]]
        }
    },

    # -----------------------
    # Dashboard Cards
    # -----------------------
    {
        "doctype": "Number Card",
        "filters": {
            "name": ["in", [
                "Total Downtime (Hours)",
                "Machines Under Downtime",
                "Repaired Tickets",
                "Total Mechanic",
                "Online Mechanic",
                "Busy Mechanic",
                "Total Electrician",
                "Online Electrician",
                "Busy Electrician",
                "Average Response Time",
                "Mean Time to Repair",
                "Supervisor Approval Time",
                "Mean Time Between Failure (MTBF)",
                "ZERO BREAKDOWN MACHINE RATE (ZBMR)",
                "Total Breakdown Tickets",
                "Not Started",
                "In Repair",
                "Pending Approval",
                "Repaired"
            ]]
        }
    }

    # # Workspaces
    # {"doctype": "Workspace"}
]



# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "asset",
# 		"logo": "/assets/asset/logo.png",
# 		"title": "Asset",
# 		"route": "/asset",
# 		"has_permission": "asset.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/asset/css/asset.css"
# app_include_js = "/assets/asset/js/asset.js"

# include js, css files in header of web template
# web_include_css = "/assets/asset/css/asset.css"
# web_include_js = "/assets/asset/js/asset.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "asset/public/scss/website"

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
# app_include_icons = "asset/public/icons.svg"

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
# 	"methods": "asset.utils.jinja_methods",
# 	"filters": "asset.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "asset.install.before_install"
# after_install = "asset.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "asset.uninstall.before_uninstall"
# after_uninstall = "asset.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "asset.utils.before_app_install"
# after_app_install = "asset.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "asset.utils.before_app_uninstall"
# after_app_uninstall = "asset.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "asset.notifications.get_notification_config"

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
# 		"asset.tasks.all"
# 	],
# 	"daily": [
# 		"asset.tasks.daily"
# 	],
# 	"hourly": [
# 		"asset.tasks.hourly"
# 	],
# 	"weekly": [
# 		"asset.tasks.weekly"
# 	],
# 	"monthly": [
# 		"asset.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "asset.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "asset.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "asset.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["asset.utils.before_request"]
# after_request = ["asset.utils.after_request"]

# Job Events
# ----------
# before_job = ["asset.utils.before_job"]
# after_job = ["asset.utils.after_job"]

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
# 	"asset.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

