import reflex as rx
from typing import TypedDict, Literal, Any


class Step(TypedDict):
    title: str
    icon: str


class ContentChunk(TypedDict):
    id: int
    title: str
    content: str


class InteractiveElement(TypedDict):
    id: int
    type: Literal["quiz", "flashcard"]
    title: str


class MultimediaItem(TypedDict):
    id: int
    type: Literal["video", "image", "audio"]
    url: str


class ModuleCreationState(rx.State):
    current_step: int = 1
    steps: list[Step] = [
        {"title": "Upload", "icon": "upload-cloud"},
        {"title": "Configure", "icon": "settings-2"},
        {"title": "Customize", "icon": "edit"},
        {"title": "Preview", "icon": "eye"},
        {"title": "Publish", "icon": "send"},
    ]
    uploaded_files: list[str] = []
    upload_progress: int = 0
    is_uploading: bool = False
    module_title: str = ""
    module_description: str = ""
    estimated_time: str = ""
    difficulty: Literal["beginner", "intermediate", "advanced"] = "beginner"
    current_tag: str = ""
    module_tags: list[str] = []
    new_chunk_title: str = ""
    content_chunks: list[ContentChunk] = []
    editing_chunk_id: int | None = None
    preview_device: Literal["mobile", "tablet", "desktop"] = "desktop"
    theme_primary_color: str = "#0d9488"
    theme_font: str = "Lora"
    logo_url: str = ""
    new_interactive_type: Literal["quiz", "flashcard"] = "quiz"
    new_interactive_title: str = ""
    interactive_elements: list[InteractiveElement] = []
    multimedia_type: Literal["video", "image", "audio"] = "video"
    multimedia_url: str = ""
    multimedia_items: list[MultimediaItem] = []
    module_status: Literal["draft", "review", "approved", "published"] = "draft"
    share_link: str = ""
    embed_code: str = ""

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        self.is_uploading = True
        for i, file in enumerate(files):
            upload_data = await file.read()
            upload_dir = rx.get_upload_dir()
            file_path = upload_dir / file.name
            with file_path.open("wb") as f:
                f.write(upload_data)
            self.uploaded_files.append(file.name)
            self.upload_progress = int((i + 1) / len(files) * 100)
            yield
        self.is_uploading = False

    @rx.event
    def add_tag(self):
        if self.current_tag and self.current_tag not in self.module_tags:
            self.module_tags.append(self.current_tag)
            self.current_tag = ""

    @rx.event
    def remove_tag(self, tag: str):
        self.module_tags.remove(tag)

    @rx.event
    def add_chunk(self):
        if self.new_chunk_title:
            new_id = len(self.content_chunks) + 1
            self.content_chunks.append(
                {
                    "id": new_id,
                    "title": self.new_chunk_title,
                    "content": "Start writing your content here.",
                }
            )
            self.new_chunk_title = ""

    @rx.event
    def edit_chunk(self, chunk_id: int):
        self.editing_chunk_id = chunk_id

    @rx.event
    def add_interactive_element(self):
        if self.new_interactive_title:
            new_id = len(self.interactive_elements) + 1
            self.interactive_elements.append(
                {
                    "id": new_id,
                    "type": self.new_interactive_type,
                    "title": self.new_interactive_title,
                }
            )
            self.new_interactive_title = ""

    @rx.event
    def add_multimedia(self):
        if self.multimedia_url:
            new_id = len(self.multimedia_items) + 1
            self.multimedia_items.append(
                {"id": new_id, "type": self.multimedia_type, "url": self.multimedia_url}
            )
            self.multimedia_url = ""

    @rx.event
    def generate_share_link(self):
        self.share_link = (
            f"https://yourapp.com/modules/{self.module_title.lower().replace(' ', '-')}"
        )
        self.embed_code = (
            f'<iframe src="{self.share_link}" width="100%" height="600px"></iframe>'
        )

    @rx.event
    def next_step(self):
        if self.current_step < len(self.steps):
            self.current_step += 1

    @rx.event
    def previous_step(self):
        if self.current_step > 1:
            self.current_step -= 1

    @rx.var
    def can_go_next(self) -> bool:
        return self.current_step < len(self.steps)

    @rx.var
    def can_go_previous(self) -> bool:
        return self.current_step > 1

    @rx.var
    def has_files_uploaded(self) -> bool:
        return len(self.uploaded_files) > 0