import reflex as rx
from typing import TypedDict


class NavItem(TypedDict):
    name: str
    icon: str
    page: str


class State(rx.State):
    sidebar_collapsed: bool = False
    current_page: str = "Dashboard"
    nav_items: list[NavItem] = [
        {"name": "Dashboard", "icon": "layout-dashboard", "page": "Dashboard"},
        {"name": "Modules", "icon": "package", "page": "Content Library"},
        {"name": "Content Library", "icon": "folder-kanban", "page": "Content Library"},
        {"name": "Analytics", "icon": "bar-chart-3", "page": "Analytics"},
        {"name": "Publish", "icon": "send", "page": "Publish"},
    ]
    settings_nav_item: NavItem = {
        "name": "Settings",
        "icon": "settings",
        "page": "Settings",
    }

    @rx.event
    def on_load(self):
        path = self.router.page.path
        if path == "/create-module":
            self.current_page = "Create Module"
        else:
            page = path.strip("/").capitalize() or "Dashboard"
            if page == "Modules":
                page = "Content Library"
            if page in [item["page"] for item in self.nav_items] + [
                self.settings_nav_item["page"]
            ]:
                self.current_page = page

    @rx.event
    def toggle_sidebar(self):
        self.sidebar_collapsed = not self.sidebar_collapsed

    @rx.event
    def set_current_page(self, page_name: str):
        if page_name == "Modules":
            self.current_page = "Content Library"
        else:
            self.current_page = page_name