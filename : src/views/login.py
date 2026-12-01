import flet as ft

class LoginView(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.username = ft.TextField(label="اسم المستخدم", width=300)
        self.password = ft.TextField(label="كلمة المرور", password=True, can_reveal_password=True, width=300)
        
        def login_click(e):
            if self.username.value == "admin" and self.password.value == "123456":
                page.session.set("user", True)
                page.go("/dashboard")
            else:
                page.show_snack_bar(ft.SnackBar(ft.Text("خطأ في اسم المستخدم أو كلمة المرور!")))
        
        self.content = ft.Column(
            controls=[
                ft.Text("💵 ShamCash", size=30, weight=ft.FontWeight.BOLD),
                ft.Text("تسجيل الدخول", size=20),
                self.username,
                self.password,
                ft.ElevatedButton("دخول", on_click=login_click, width=300)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
        self.padding = 20
