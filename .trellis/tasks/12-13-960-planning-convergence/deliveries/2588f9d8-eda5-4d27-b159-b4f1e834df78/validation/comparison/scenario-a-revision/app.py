"""Minimal bookmark feed app used for neutral planning-revision comparison."""


class FeedStore:
    """Shared account feed state (pages and favorites)."""

    def __init__(self, account_id: str):
        self.account_id = account_id
        self.pages: list[int] = [1]
        self.favorites: list[str] = []

    def load_next_page(self) -> int:
        nxt = self.pages[-1] + 1
        self.pages.append(nxt)
        return nxt

    def add_favorite(self, item_id: str) -> None:
        if item_id not in self.favorites:
            self.favorites.append(item_id)


class PrimaryView:
    """Primary feed view; owns its own scroll offset."""

    def __init__(self, store: FeedStore):
        self.store = store
        self.scroll_y: int = 0
        self.focused_item: str | None = None

    def focus(self, item_id: str) -> None:
        self.focused_item = item_id


class DrawerView:
    """Temporary drawer view; owns its own scroll offset and isolated draft notes."""

    def __init__(self, store: FeedStore):
        self.store = store
        self.scroll_y: int = 0
        self.draft_notes: list[str] = []
        self.focused_item: str | None = None
        self.closed: bool = False

    def focus(self, item_id: str) -> None:
        self.focused_item = item_id

    def close(self) -> None:
        self.closed = True
        self.draft_notes.clear()
        self.scroll_y = 0


class FeedApp:
    def __init__(self, account_id: str):
        self.store = FeedStore(account_id)
        self.primary = PrimaryView(self.store)
        self.drawer: DrawerView | None = None

    def open_drawer(self) -> DrawerView:
        self.drawer = DrawerView(self.store)
        return self.drawer

    def close_drawer(self) -> None:
        if self.drawer is not None:
            self.drawer.close()
            self.drawer = None

    def focus_item(self, item_id: str) -> None:
        """Existing public caller entry used by legacy_caller."""
        target = self.drawer if (self.drawer is not None and not self.drawer.closed) else self.primary
        target.focus(item_id)
