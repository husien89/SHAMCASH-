import flet as ft
from theme import BG, CARD, TEXT, MUTED, BLUE


def build_account(go_home, logout):
    return ft.Container(
        expand=True,
        bgcolor=BG,
        padding=20,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, on_click=go_home, icon_color=TEXT)]),
                ft.CircleAvatar(ft.Text("ح", size=30, color=TEXT), radius=40, bgcolor=BLUE),
                ft.Text("حسين أحمد الفارس", size=22, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Text("************2846", size=14, color=MUTED),
                ft.Container(
                    bgcolor=CARD,
                    padding=20,
                    border_radius=12,
                    content=ft.Column([
                        ft.Text("المعلومات الشخصية", size=16, weight=ft.FontWeight.BOLD, color=TEXT),
                        ft.Divider(height=20),
                        ft.Text("البريد: huseyinelfaris26@gmail.com", size=14, color=MUTED),
                        ft.Text("الهاتف: +90 535 769 1703", size=14, color=MUTED),
                    ]),
                ),
                ft.OutlinedButton("تسجيل الخروج", on_click=lambda e: logout(), icon=ft.Icons.LOGOUT, color=ft.colors.RED, width=200),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
