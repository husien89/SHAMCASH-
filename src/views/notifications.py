import flet as ft
from theme import BG, TEXT


def build_notifications(transactions, open_transaction, go_home):
    items = [
        ft.Container(
            padding=15,
            border=ft.border.only(bottom=ft.BorderSide(1, "#3A4057")),
            content=ft.Column([
                ft.Text("تحويل جديد", weight=ft.FontWeight.BOLD),
                ft.Text(f"تم تحويل مبلغ بنجاح · {t.get('subtitle', '')}", size=12),
            ]),
            on_click=lambda e, t=t: open_transaction(t),
        )
        for t in transactions[:5]
    ]
    return ft.Container(
        expand=True,
