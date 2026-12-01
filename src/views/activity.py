import flet as ft
from theme import BG, TEXT
from components.transaction import build_transaction_card


def build_activity(transactions, open_transaction, go_home):
    return ft.Container(
        expand=True,
        bgcolor=BG,
        padding=20,
        content=ft.Column(
            spacing=15,
            controls=[
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=go_home, icon_color=TEXT),
                    ft.Text("سجل التحويلات", size=20, weight=ft.FontWeight.BOLD, color=TEXT),
                ]),
                ft.Column(
                    spacing=10,
                    controls=[build_transaction_card(t, open_transaction) for t in transactions] if transactions else [
                        ft.Text("لا توجد معاملات", text_align=ft.TextAlign.CENTER)
                    ]
                ),
            ],
        ),
    )
