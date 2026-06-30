from typing import List, Optional
from pydantic import BaseModel, Field


class Link(BaseModel):
    type: str
    url: str


class Skill(BaseModel):
    name: str
    confidence: Optional[float] = None
    sources: List[str] = []


class Experience(BaseModel):
    company: str
    title: str
    start: Optional[str] = None
    end: Optional[str] = None
    summary: Optional[str] = None


class Education(BaseModel):
    institution: str
    degree: Optional[str] = None
    field: Optional[str] = None
    end_year: Optional[int] = None


class Provenance(BaseModel):
    field: str
    source: str
    method: str


class Candidate(BaseModel):
    candidate_id: Optional[str] = None

    full_name: Optional[str] = None

    emails: List[str] = Field(default_factory=list)

    phones: List[str] = Field(default_factory=list)

    location: Optional[str] = None

    links: List[Link] = Field(default_factory=list)

    headline: Optional[str] = None

    years_experience: Optional[float] = None

    skills: List[Skill] = Field(default_factory=list)

    experience: List[Experience] = Field(default_factory=list)

    education: List[Education] = Field(default_factory=list)

    provenance: List[Provenance] = Field(default_factory=list)

    overall_confidence: Optional[float] = None