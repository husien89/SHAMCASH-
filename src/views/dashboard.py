import flet as ft

class DashboardView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        
        def logout_click(e):
            page.session.clear()
            page.go("/")
        
        self.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("لوحة التحكم", size=24, weight=ft.FontWeight.BOLD),
                    ft.IconButton(ft.icons.LOGOUT, on_click=logout_click, tooltip="تسجيل الخروج")
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Text("🎉 مرحباً بك!", size=20),
                ft.Card(
                    content=ft.Container(
                        ft.Column([
                            ft.Text("الرصيد الكلي", size=16),
                            ft.Text("0.00 $", size=30, weight=ft.FontWeight.BOLD, color=ft.colors.GREEN_600)
                        ]), padding=20
                    ), elevation=5
                ),
                ft.ElevatedButton("تسجيل الخروج", on_click=logout_click)
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=20
        )
        self.padding = 20
