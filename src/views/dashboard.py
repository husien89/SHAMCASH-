import flet as ft
from theme import BG, BLUE, GREEN, RED, CARD, TEXT, MUTED
from components.transaction import build_transaction_card


def build_dashboard(balance, transactions, on_send, on_receive, on_activity, on_services, on_account, on_notifications, open_transaction):
    usd_mode = ft.Ref[ft.Switch]()
    display_balance = ft.Ref[ft.Text]()

    def toggle_currency(e):
        if usd_mode.current.value:
            display_balance.current.value = f"USD {balance / 15.00:.2f}"
        else:
            display_balance.current.value = f"{balance:,.0f} ل.س"
        e.page.update()

    recent = transactions[:3] if transactions else []

    return ft.Container(
        expand=True,
        bgcolor=BG,
        padding=20,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("ShamCash", size=24, weight=ft.FontWeight.BOLD, color=TEXT),
                        ft.IconButton(ft.Icons.NOTIFICATIONS, icon_color=TEXT, on_click=on_notifications),
                    ],
                ),
                ft.Container(
                    bgcolor=CARD,
                    padding=25,
                    border_radius=20,
                    gradient=ft.LinearGradient(colors=["#293147", "#1E2538"]),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text("إجمالي الرصيد", size=16, color=MUTED),
                                    ft.Switch("دولار", value=False, on_change=toggle_currency, ref=usd_mode),
                                ],
                            ),
                            ft.Text(f"{balance:,.0f} ل.س", size=36, weight=ft.FontWeight.BOLD, color=TEXT, ref=display_balance),
                            ft.Text("تحويل توضيحي 1 USD = 15.00 ل.س · ليس سعراً حقيقياً", size=11, color=MUTED),
                            ft.Row(
                                spacing=15,
                                controls=[
                                    ft.OutlinedButton("إرسال", on_click=on_send, icon=ft.Icons.ARROW_UPWARD, color=RED, expand=True),
                                    ft.ElevatedButton("استلام", on_click=on_receive, icon=ft.Icons.ARROW_DOWNWARD, bgcolor=GREEN, color=ft.colors.WHITE, expand=True),
                                ],
                            ),
                        ],
                    ),
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("آخر التحويلات", size=18, weight=ft.FontWeight.BOLD, color=TEXT),
                        ft.TextButton("عرض الكل", on_click=on_activity),
                    ],
                ),
                ft.Column(
                    spacing=10,
                    controls=[build_transaction_card(t, open_transaction) for t in recent] if recent else [
                        ft.Text("لا توجد معاملات حتى الآن", color=MUTED, text_align=ft.TextAlign.CENTER)
                    ]
                ),
            ],
        ),
    )
