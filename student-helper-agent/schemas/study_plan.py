from pydantic import BaseModel, Field


class StudyPlan(BaseModel):
    topics: list[str] = Field(
        description="Topics arranged in a sensible learning order."
    )
    hours_per_topic: float = Field(
        gt=0,
        description="Estimated study hours for each topic."
    )
    total_hours: float = Field(
        gt=0,
        description="Total study hours required for all listed topics."
    )
    tip: str = Field(
        description="One practical and motivating study tip."
    )
