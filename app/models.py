from dataclasses import dataclass, field
# καθαρα domain αντικειμενα, χωρις εξαρτηση απο βαση η http
@dataclass
class User:
    email: str
    password_hash: str
    id: int | None = None
@dataclass
class Item:
    name: str
    done: bool = False
    id: int | None = None
@dataclass
class Todo:
    title: str
    created_by: int
    id: int | None = None
    items: list[Item] = field(default_factory=list)
