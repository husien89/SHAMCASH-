import flet as ft

def main(page: ft.Page):
    page.title = "ShamCash"
    page.window_width = 400
    page.window_height = 800
    
    username = ft.TextField(label="اسم المستخدم", width=300)
    password = ft.TextField(label="كلمة المرور", password=True, can_reveal_password=True, width=300)
    status_text = ft.Text()
    
    def login_click(e):
        if username.value == "admin" and password.value == "123456":
            page.clean()
            page.add(
                ft.Column([
                    ft.Text("✅ أهلاً بك في ShamCash!", size=24),
                    ft.Text("الرصيد: 0.00 $", size=20, color=ft.colors.GREEN_600),
                    ft.ElevatedButton("تسجيل الخروج", on_click=lambda e: main(page))
                ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=30)
            )
        else:
            status_text.value = "❌ خطأ في اسم المستخدم أو كلمة المرور"
            page.update()
    
    page.add(
        ft.Column([
            ft.Text("💵 ShamCash", size=35, weight=ft.FontWeight.BOLD),
            username,
            password,
            ft.ElevatedButton("دخول", on_click=login_click, width=300, bgcolor=ft.colors.BLUE_600, color=ft.colors.WHITE),
            status_text
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=20)
    )

if __name__ == "__main__":
    ft.app(target=main)
