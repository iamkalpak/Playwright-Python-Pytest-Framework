import os
from config.base import BaseConfig, get_env

class Config(BaseConfig):
    """Public open-source practice apps used by test/test_000_Framework_Demo.

    Run with:  pytest test/test_000_Framework_Demo --env=test
    Credentials are read from .env.test (template: .env.example).
    """
    ENV_NAME = "test"

    # ========================================================================================================
    # Application 1: Restful-Booker Platform (B&B site) - UI
    #   Agent : guest on the public front page (no login)
    #   Admin : B&B owner in the admin portal
    # ========================================================================================================
    BNB_APP = {
        "webservice_url": "https://automationintesting.online",
        "admin_url": "https://automationintesting.online/admin",

        "users": {
            "default_bnb_admin": {
                "Username": get_env("DEMO_BNB_ADMIN_USER"),
                "Password": get_env("DEMO_BNB_ADMIN_PASS"),
            },
        }
    }

    # ========================================================================================================
    # Application 2: Restful-Booker API - REST (POST / GET / PUT / DELETE with token auth)
    # ========================================================================================================
    BOOKER_API = {
        "api_base_url": os.getenv("DEMO_BOOKER_API_BASE_URL", "https://restful-booker.herokuapp.com"),
        "endpoints": {
            "auth": "/auth",
            "booking": "/booking",
        },
        "credentials": {
            "username": get_env("DEMO_BOOKER_API_USER"),
            "password": get_env("DEMO_BOOKER_API_PASS"),
        },
    }
