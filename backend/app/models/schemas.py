from pydantic import BaseModel
from typing import List

class ModuleMeta(BaseModel):
    slug: str
    title: str
    order: int
    filename: str

class ModuleDetail(BaseModel):
    meta: ModuleMeta
    content: str

