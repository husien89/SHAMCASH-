import flet as ft
from views import LoginView, DashboardView

def main(page: ft.Page):
    page.title = "ShamCash"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 400
    page.window_height = 800
    
    def route_change(e):
        page.views.clear()
        if page.route == "/":
            page.views.append(ft.View("/", [LoginView(page)]))
        elif page.route == "/dashboard":
            page.views.append(ft.View("/dashboard", [DashboardView(page)]))
        page.update()
    
    page.on_route_change = route_change
    page.go("/")

if __name__ == "__main__":
    ft.app(target=main)
