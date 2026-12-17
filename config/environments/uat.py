import os
from config.base import BaseConfig, get_env

class Config(BaseConfig):
    ENV_NAME = "test"

    # ========================================================================================================
    # Application 1: PCS
    # ========================================================================================================
    PCS_APP = {
        "webservice_url": "https://en.wikipedia.org/wiki/Homi_J._Bhabha",

        "users": {
            "default_pcs_user": {
                "Username": get_env("PCS_TEST_DEFAULT_USER"),
                "Password": get_env("PCS_TEST_DEFAULT_PASS"),
            },
            "kalpak_agent": {
                "Username": get_env("PCS_TEST_KALPAK_AGENT_USER", required=False),
                "Password": get_env("PCS_TEST_KALPAK_AGENT_PASS", required=False),
            }
        }
    }

    # ========================================================================================================
    # Application 1: PMIS
    # ========================================================================================================
    PMIS_APP = {
        "webservice_url": "https://en.wikipedia.org/wiki/Homi_J._Bhabhas",

        "users": {
            "default_pmis_user": {
                "Username": get_env("PMIS_TEST_DEFAULT_USER"),
                "Password": get_env("PMIS_TEST_DEFAULT_PASS"),
            },
            "kalpak_admin": {
                "Username": get_env("PMIS_TEST_KALPAK_ADMIN_USER", required=False),
                "Password": get_env("PMIS_TEST_KALPAK_ADMIN_PASS", required=False),
            }
        }
    }

    # ========================================================================================================
    # Application 2: PMIS Data API
    # ========================================================================================================
    PMIS_DATA_API = {
        "api_base_url": os.getenv("PMIS_DATA_API_BASE_URL", "https://en.wikipedia.org/wiki/Homi_J._Bhabha"),
        "endpoints": {
            "login": "/api/accounts/login",
            "get_vessel_visits": "/api/DataApi/Invoicing/PortOfTauranga/GetVesselVisits",
        },
        "credentials": {
            "email": PMIS_APP["users"]["default_pmis_user"]["Username"],
            "password": PMIS_APP["users"]["default_pmis_user"]["Password"],
        },
    }