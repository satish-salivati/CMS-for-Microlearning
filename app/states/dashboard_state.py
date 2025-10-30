import reflex as rx
from typing import TypedDict, Literal


class StatCard(TypedDict):
    name: str
    value: str
    icon: str
    change: str
    change_type: str


class RecentModule(TypedDict):
    id: int
    title: str
    status: Literal["published", "draft", "archived"]
    author: str
    last_updated: str
    author_avatar: str


class Activity(TypedDict):
    id: int
    user: str
    user_avatar: str
    action: str
    target: str
    timestamp: str


class ChartData(TypedDict):
    name: str
    value: int


class DashboardState(rx.State):
    stats: list[StatCard] = [
        {
            "name": "Total Modules",
            "value": "1,250",
            "icon": "package",
            "change": "+12.5%",
            "change_type": "increase",
        },
        {
            "name": "Active Learners",
            "value": "8,320",
            "icon": "users",
            "change": "+5.2%",
            "change_type": "increase",
        },
        {
            "name": "Completion Rate",
            "value": "88.2%",
            "icon": "check-circle-2",
            "change": "-1.8%",
            "change_type": "decrease",
        },
        {
            "name": "Engagement Score",
            "value": "92.7",
            "icon": "activity",
            "change": "+3.1%",
            "change_type": "increase",
        },
    ]
    recent_modules: list[RecentModule] = [
        {
            "id": 1,
            "title": "Onboarding Essentials",
            "status": "published",
            "author": "Alice Johnson",
            "last_updated": "2 days ago",
            "author_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Alice",
        },
        {
            "id": 2,
            "title": "Advanced Sales Techniques",
            "status": "draft",
            "author": "Bob Williams",
            "last_updated": "5 hours ago",
            "author_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Bob",
        },
        {
            "id": 3,
            "title": "Cybersecurity Basics",
            "status": "published",
            "author": "Charlie Brown",
            "last_updated": "1 week ago",
            "author_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Charlie",
        },
        {
            "id": 4,
            "title": "Project Management 101",
            "status": "archived",
            "author": "Diana Miller",
            "last_updated": "1 month ago",
            "author_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Diana",
        },
    ]
    activities: list[Activity] = [
        {
            "id": 1,
            "user": "Alice Johnson",
            "user_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Alice",
            "action": "published",
            "target": "Onboarding Essentials",
            "timestamp": "2 days ago",
        },
        {
            "id": 2,
            "user": "Admin",
            "user_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=admin@example.com",
            "action": "uploaded",
            "target": "Company Policies Q3.pdf",
            "timestamp": "3 days ago",
        },
        {
            "id": 3,
            "user": "Bob Williams",
            "user_avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Bob",
            "action": "created",
            "target": "Advanced Sales Techniques",
            "timestamp": "4 days ago",
        },
    ]
    completion_chart_data: list[ChartData] = [
        {"name": "Jan", "value": 75},
        {"name": "Feb", "value": 80},
        {"name": "Mar", "value": 82},
        {"name": "Apr", "value": 88},
        {"name": "May", "value": 90},
        {"name": "Jun", "value": 92},
    ]
    engagement_chart_data: list[ChartData] = [
        {"name": "Jan", "value": 80},
        {"name": "Feb", "value": 85},
        {"name": "Mar", "value": 83},
        {"name": "Apr", "value": 89},
        {"name": "May", "value": 91},
        {"name": "Jun", "value": 94},
    ]
    module_filter: str = "all"

    @rx.event
    def set_module_filter(self, filter_value: str):
        self.module_filter = filter_value

    @rx.var
    def filtered_modules(self) -> list[RecentModule]:
        if self.module_filter == "all":
            return self.recent_modules
        return [m for m in self.recent_modules if m["status"] == self.module_filter]