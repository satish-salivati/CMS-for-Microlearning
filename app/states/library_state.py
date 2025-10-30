import reflex as rx
from typing import TypedDict, Literal


class Module(TypedDict):
    id: int
    title: str
    description: str
    status: Literal["published", "draft", "archived"]
    author: str
    last_updated: str
    thumbnail_url: str
    tags: list[str]
    completion_rate: int


class LibraryState(rx.State):
    modules: list[Module] = [
        {
            "id": 1,
            "title": "Onboarding Essentials",
            "description": "A comprehensive guide for new hires.",
            "status": "published",
            "author": "Alice Johnson",
            "last_updated": "2 days ago",
            "thumbnail_url": "/placeholder.svg",
            "tags": ["onboarding", "hr"],
            "completion_rate": 85,
        },
        {
            "id": 2,
            "title": "Advanced Sales Techniques",
            "description": "Master the art of closing deals.",
            "status": "draft",
            "author": "Bob Williams",
            "last_updated": "5 hours ago",
            "thumbnail_url": "/placeholder.svg",
            "tags": ["sales", "advanced"],
            "completion_rate": 0,
        },
        {
            "id": 3,
            "title": "Cybersecurity Basics",
            "description": "Protecting yourself and the company from digital threats.",
            "status": "published",
            "author": "Charlie Brown",
            "last_updated": "1 week ago",
            "thumbnail_url": "/placeholder.svg",
            "tags": ["security", "it"],
            "completion_rate": 92,
        },
        {
            "id": 4,
            "title": "Project Management 101",
            "description": "The fundamentals of successful project management.",
            "status": "archived",
            "author": "Diana Miller",
            "last_updated": "1 month ago",
            "thumbnail_url": "/placeholder.svg",
            "tags": ["project management", "basics"],
            "completion_rate": 100,
        },
        {
            "id": 5,
            "title": "Customer Service Excellence",
            "description": "Strategies for providing top-tier customer support.",
            "status": "published",
            "author": "Eva Green",
            "last_updated": "3 days ago",
            "thumbnail_url": "/placeholder.svg",
            "tags": ["support", "customer experience"],
            "completion_rate": 78,
        },
    ]
    search_query: str = ""
    active_filter: str = "all"

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def set_active_filter(self, filter_name: str):
        self.active_filter = filter_name

    @rx.var
    def filtered_modules(self) -> list[Module]:
        modules = self.modules
        if self.active_filter != "all":
            modules = [m for m in modules if m["status"] == self.active_filter]
        if self.search_query:
            query = self.search_query.lower()
            modules = [
                m
                for m in modules
                if query in m["title"].lower()
                or query in m["description"].lower()
                or any((query in tag.lower() for tag in m["tags"]))
            ]
        return modules