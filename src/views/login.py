import flet as ft
from theme import BG, BLUE, CARD, TEXT, MUTED


def build_login(validate_login):
    username_field = ft.TextField(
        label="اسم المستخدم",
        value="admin",
        bgcolor=CARD,
        color=TEXT,
        border_radius=10,
        text_align=ft.TextAlign.RIGHT,
    )
    password_field = ft.TextField(
        label="كلمة المرور",
        password=True,
        can_reveal_password=True,
        value="admin123",
        bgcolor=CARD,
        color=TEXT,
        border_radius=10,
        text_align=ft.TextAlign.RIGHT,
    )
    error_text = ft.Text("", color="#FF6B6B", size=13, text_align=ft.TextAlign.CENTER)

    async def handle_login(e):
        if await validate_login(username_field.value, password_field.value):
            pass
        else:
            error_text.value = "اسم المستخدم أو كلمة المرور غير صحيحة"
            e.page.update()

    return ft.Container(
        expand=True,
        bgcolor=BG,
        padding=40,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=30,
            controls=[
                ft.Icon(ft.Icons.LOCK_PERSON, size=60, color=BLUE),
                ft.Text("تسجيل الدخول", size=28, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Container(width=320, content=username_field),
                ft.Container(width=320, content=password_field),
                error_text,
                ft.ElevatedButton(
                    "الدخول",
                    on_click=handle_login,
                    bgcolor=BLUE,
                    color=ft.colors.WHITE,
                    width=200,
                    height=45,
                ),
                ft.Text("نسخة تجريبية — لا تستخدم بيانات حساب حقيقية", size=12, color=MUTED),
            ],
        ),
    )
