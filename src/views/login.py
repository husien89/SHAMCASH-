import flet as ft

from theme import BLUE, CARD, LINE, MUTED, SURFACE, TEXT, WHITE


def build_login(on_login):
    username = ft.TextField(
        label="اسم المستخدم",
        value="admin",
        filled=True,
        fill_color=SURFACE,
        color=TEXT,
        label_style=ft.TextStyle(color=MUTED, size=16),
        border={
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(border_radius=14, side=ft.BorderSide(color=LINE, width=1)),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(border_radius=14, side=ft.BorderSide(color=BLUE, width=2)),
        },
        text_align=ft.TextAlign.RIGHT,
        width=360,
        text_size=16,
    )
    password = ft.TextField(
        label="كلمة المرور",
        value="",
        password=True,
        can_reveal_password=True,
        filled=True,
        fill_color=SURFACE,
        color=TEXT,
        label_style=ft.TextStyle(color=MUTED, size=16),
        border={
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(border_radius=14, side=ft.BorderSide(color=LINE, width=1)),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(border_radius=14, side=ft.BorderSide(color=BLUE, width=2)),
        },
        text_align=ft.TextAlign.RIGHT,
        width=360,
        text_size=16,
    )
    message = ft.Text("", size=13, color="#E97982", text_align=ft.TextAlign.CENTER)

    async def submit():
        success = await on_login(username.value or "", password.value or "")
        if not success:
            message.value = "بيانات الدخول غير صحيحة. جرّب admin / admin123"
            message.update()

    password.on_submit = submit

    async def demo_biometric():
        password.value = "admin123"
        password.update()
        await submit()

    return ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=40, vertical=40),
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=24,
                    controls=[
                        ft.Icon(ft.Icons.LOCK, color=BLUE, size=96),
                        ft.Text("تسجيل الدخول", size=28, weight=ft.FontWeight.BOLD, color=TEXT),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=10,
                            controls=[
                                ft.Image(src="icon.svg", width=56, height=56, fit=ft.BoxFit.CONTAIN),
                                ft.Text("ShamCash", size=26, weight=ft.FontWeight.BOLD, color=TEXT),
                            ],
                        ),
                        ft.Container(
                            width=420,
                            padding=ft.Padding.all(28),
                            border_radius=24,
                            border=ft.Border.all(1, LINE),
                            bgcolor=CARD,
                            content=ft.Column(
                                spacing=18,
                                controls=[
                                    username,
                                    password,
                                    message,
                                    ft.ElevatedButton("دخول", bgcolor=BLUE, color=WHITE, on_click=submit, width=260, height=50, text_style=ft.TextStyle(size=16)),
                                    ft.TextButton("دخول بالبصمة (عرض فقط)", icon=ft.Icons.FINGERPRINT, on_click=demo_biometric, style=ft.ButtonStyle(color=TEXT, text_style=ft.TextStyle(size=14))),
                                    ft.Text("حساب العرض: admin  ·  كلمة المرور: admin123", size=12, color=MUTED, text_align=ft.TextAlign.CENTER),
                                ],
                            ),
                        ),
                        ft.Text("نسخة واجهة تجريبية — لا تستخدم بيانات حساب حقيقية", size=12, color=MUTED, text_align=ft.TextAlign.CENTER),
                    ],
                ),
            ),
        ],
  )
