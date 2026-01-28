# -*- coding: utf-8 -*-
# hooks.py for airplane_mode app

app_name = "airplane_mode"
app_title = "Airplane Mode"
app_publisher = "Hussna"
app_description = "Airport Shop Management System"
app_email = "husssna@gmail.com"
app_license = "MIT"

# ------------------
# Scheduled Tasks
# ------------------

scheduler_events = {
    "monthly": [
        "airplane_mode.tasks.send_rent_reminders"
    ]
}

# ------------------
# Document Events
# ------------------

doc_events = {
    # Flight Shop events → update Airport stats
    "Flight Shop": {
        "after_insert": "airplane_mode.airport.update_shop_stats_for_shop",
        "on_update": "airplane_mode.airport.update_shop_stats_for_shop",
        "on_trash": "airplane_mode.airport.update_shop_stats_for_shop",
        "before_insert": "airplane_mode.shop_contract.before_insert_set_default_rent",
        "validate": "airplane_mode.shop_contract.validate_shop_contract"
    },

    # Shop Contract events → default rent & validation
    # "Shop Contract": {
    #     "before_insert": "airplane_mode.flight_shop.shop_contract.before_insert_set_default_rent",
    #     "validate": "airplane_mode.flight_shop.shop_contract.validate_shop_contract"
    # }
}

# ------------------
# Optional Desk Includes
# ------------------

# app_include_js = "/assets/airplane_mode/js/airplane_mode.js"
# app_include_css = "/assets/airplane_mode/css/airplane_mode.css"

# web_include_js = "/assets/airplane_mode/js/airplane_mode.js"
# web_include_css = "/assets/airplane_mode/css/airplane_mode.css"

# ------------------
# Jinja
# ------------------
# jinja = {
#     "methods": "airplane_mode.utils.jinja_methods",
#     "filters": "airplane_mode.utils.jinja_filters"
# }

# ------------------
# Notes
# ------------------
# 1. Scheduler monthly: hantar rent reminders
# 2. Flight Shop doc_events: update total/occupied/available shops in Airports
# 3. Shop Contract doc_events: set default rent from ShopSettings, validate links

