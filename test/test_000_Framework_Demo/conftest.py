# """
# Fixtures for the framework demo against public open-source apps.

# The demo runs against config/environments/test.py, so run it with `--env=test`
# (the default; credentials in .env.test). URLs and logins come from the root
# `settings` fixture, the same way the PCS/PMIS tests get theirs.
# """
# from pathlib import Path

# import pytest

# from pages.demo_bnb_admin_page import DemoBnbAdminPage
# from pages.demo_bnb_home_page import DemoBnbHomePage

# DEMO_ENV = "test"
# DEMO_DIR = Path(__file__).parent


# def pytest_collection_modifyitems(config, items):
#     """Skip (not fail) the demo under other environments, e.g. `--env=uat`.

#     Done at collection time, before any fixture runs: the session-scoped `settings`
#     fixture would otherwise load that environment's config and stop on its missing
#     PCS/PMIS credentials before a skip inside a test fixture could happen.
#     """
#     env_name = config.getoption("--env").lower().strip()
#     if env_name == DEMO_ENV:
#         return
#     skip = pytest.mark.skip(reason=f"Framework demo runs only with --env={DEMO_ENV} (current: --env={env_name})")
#     for item in items:
#         if DEMO_DIR in item.path.parents:
#             item.add_marker(skip)


# @pytest.fixture
# def demo_agent(bot, settings):
#     """Window 1: guest / "agent" on the public B&B front page (no login needed)."""
#     page = bot.get_actor("demo_agent")
#     DemoBnbHomePage(page, bot).open(settings.BNB_APP["webservice_url"])
#     return page


# @pytest.fixture
# def demo_admin_login_page(bot, settings):
#     """Window 2, not yet logged in: the admin login screen."""
#     page = bot.get_actor("demo_admin")
#     DemoBnbAdminPage(page, bot).open_login(settings.BNB_APP["admin_url"])
#     return page


# @pytest.fixture
# def demo_admin(bot, settings, demo_admin_login_page):
#     """Window 2, logged in as the B&B admin."""
#     creds = settings.BNB_APP["users"]["default_bnb_admin"]
#     admin = DemoBnbAdminPage(demo_admin_login_page, bot)
#     admin.login(creds["Username"], creds["Password"])
#     if not admin.is_logged_in():
#         bot.test_fail("Demo admin login failed - check DEMO_BNB_ADMIN_USER / DEMO_BNB_ADMIN_PASS in .env.test")
#     return demo_admin_login_page
