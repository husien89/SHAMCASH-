import logging

import flet as ft

from storage import load_wallet, save_wallet
from theme import BG, BLUE, CARD, MUTED, TEXT, WHITE
from views.account import build_account
from views.activity import build_activity
from views.dashboard import build_dashboard
from views.login import build_login
from views.notifications import build_notifications
from views.receive import build_receive
from views.receipt import build_receipt
from views.send import build_send
from views.services import build_services


LOG_LEVEL = logging.INFO
logging.basicConfig(format="%(levelname)s %(name)s: %(message)s")
logging.getLogger("app").setLevel(LOG_LEVEL)
log = logging.getLogger("app.main")


async def main(page: ft.Page):
    page.title = "ShamCash"
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
    page.dark_theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
    page.theme_mode = ft.The
