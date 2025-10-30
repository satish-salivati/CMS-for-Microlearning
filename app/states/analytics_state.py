import reflex as rx
from typing import TypedDict, Literal
import math


class DataPoint(TypedDict):
    name: str
    uv: int
    pv: int


class ProgressData(TypedDict):
    name: str
    completed: int


class LearnerProgress(TypedDict):
    learner_name: str
    module: str
    progress: int
    status: Literal["Not Started", "In Progress", "Completed"]
    last_activity: str
    avatar: str


class AnalyticsState(rx.State):
    learner_data: list[DataPoint] = [
        {"name": "Jan", "uv": 4000, "pv": 2400},
        {"name": "Feb", "uv": 3000, "pv": 1398},
        {"name": "Mar", "uv": 2000, "pv": 9800},
        {"name": "Apr", "uv": 2780, "pv": 3908},
        {"name": "May", "uv": 1890, "pv": 4800},
        {"name": "Jun", "uv": 2390, "pv": 3800},
    ]
    module_engagement: list[DataPoint] = [
        {"name": "Sales 101", "uv": 400, "pv": 240},
        {"name": "Onboarding", "uv": 300, "pv": 139},
        {"name": "Cybersecurity", "uv": 200, "pv": 980},
        {"name": "HR Policies", "uv": 278, "pv": 390},
        {"name": "Marketing Basics", "uv": 189, "pv": 480},
        {"name": "Productivity Tools", "uv": 239, "pv": 380},
    ]
    learner_progress: list[ProgressData] = [
        {"name": "Sales 101", "completed": 75},
        {"name": "Onboarding", "completed": 90},
        {"name": "Cybersecurity", "completed": 60},
        {"name": "HR Policies", "completed": 95},
        {"name": "Marketing Basics", "completed": 50},
        {"name": "Productivity Tools", "completed": 80},
    ]
    total_learners: str = "8,412"
    modules_completed: str = "12,890"
    avg_completion_time: str = "24m 30s"
    engagement_rate: str = "91.5%"
    learner_progress_data: list[LearnerProgress] = [
        {
            "learner_name": "John Doe",
            "module": "Onboarding Essentials",
            "progress": 100,
            "status": "Completed",
            "last_activity": "2 days ago",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=John",
        },
        {
            "learner_name": "Jane Smith",
            "module": "Advanced Sales Techniques",
            "progress": 75,
            "status": "In Progress",
            "last_activity": "3 hours ago",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Jane",
        },
        {
            "learner_name": "Sam Wilson",
            "module": "Cybersecurity Basics",
            "progress": 20,
            "status": "In Progress",
            "last_activity": "1 day ago",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Sam",
        },
        {
            "learner_name": "Lisa Ray",
            "module": "Onboarding Essentials",
            "progress": 10,
            "status": "Not Started",
            "last_activity": "5 days ago",
            "avatar": "https://api.dicebear.com/9.x/notionists/svg?seed=Lisa",
        },
    ]
    date_range: str = "last_30_days"
    selected_module: str = "all"
    current_page: int = 1
    items_per_page: int = 5

    @rx.event
    def export_data(self, data_type: str):
        print(f"Exporting {data_type} data...")

    @rx.event
    def set_date_range(self, new_range: str):
        self.date_range = new_range
        self.current_page = 1

    @rx.event
    def set_selected_module(self, module_name: str):
        self.selected_module = module_name
        self.current_page = 1

    @rx.var
    def filtered_progress_data(self) -> list[LearnerProgress]:
        data = self.learner_progress_data
        if self.selected_module != "all":
            data = [d for d in data if d["module"] == self.selected_module]
        return data

    @rx.var
    def paginated_progress_data(self) -> list[LearnerProgress]:
        start_index = (self.current_page - 1) * self.items_per_page
        end_index = start_index + self.items_per_page
        return self.filtered_progress_data[start_index:end_index]

    @rx.var
    def total_pages(self) -> int:
        return math.ceil(len(self.filtered_progress_data) / self.items_per_page)

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1

    @rx.event
    def previous_page(self):
        if self.current_page > 1:
            self.current_page -= 1