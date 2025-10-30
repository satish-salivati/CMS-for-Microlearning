import reflex as rx
from typing import TypedDict


class Member(TypedDict):
    name: str
    email: str
    role: str
    avatar: str


class SettingsState(rx.State):
    full_name: str = "Admin User"
    email: str = "admin@example.com"
    active_tab: str = "profile"
    email_notifications: bool = True
    push_notifications: bool = False
    brand_color: str = "#0d9488"
    brand_logo: str = ""
    team_members: list[Member] = [
        {
            "name": "Alice Johnson",
            "email": "alice@example.com",
            "role": "Admin",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Alice",
        },
        {
            "name": "Bob Williams",
            "email": "bob@example.com",
            "role": "Editor",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Bob",
        },
        {
            "name": "Charlie Brown",
            "email": "charlie@example.com",
            "role": "Viewer",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Charlie",
        },
    ]
    new_member_email: str = ""
    new_member_role: str = "Viewer"

    @rx.event
    def set_active_tab(self, tab: str):
        self.active_tab = tab

    @rx.event
    def save_settings(self):
        print("Settings saved!")
        return rx.toast.success("Settings saved successfully!")

    @rx.event
    def add_team_member(self):
        if self.new_member_email:
            self.team_members.append(
                {
                    "name": self.new_member_email.split("@")[0].capitalize(),
                    "email": self.new_member_email,
                    "role": self.new_member_role,
                    "avatar": f"https://api.dicebear.com/9.x/notionists/svg?seed={self.new_member_email}",
                }
            )
            self.new_member_email = ""
            return rx.toast.info("Team member added!")

    @rx.event
    def remove_team_member(self, member_email: str):
        self.team_members = [m for m in self.team_members if m["email"] != member_email]
        return rx.toast.error("Team member removed.")

    @rx.event
    async def handle_logo_upload(self, files: list[rx.UploadFile]):
        file = files[0]
        upload_data = await file.read()
        outfile = rx.get_upload_dir() / file.filename
        with outfile.open("wb") as f:
            f.write(upload_data)
        self.brand_logo = file.filename
        return rx.toast.success("Logo uploaded!")