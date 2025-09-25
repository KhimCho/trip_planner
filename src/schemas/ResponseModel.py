from typing import Optional

from pydantic import BaseModel, Field


class ServiceModel(BaseModel):
    def __init__(
        self,
        origin: str,
        destination: str,
        start_date: str,
        end_date: str,
        budget: Optional[float] = None,
        interests: Optional[str] = None,
        message: Optional[str] = None,
    ):
        self.origin = origin
        self.destination = destination
        self.start_date = start_date
        self.end_date = end_date
        self.budget = budget
        self.interests = interests
        self.message = message

    origin: str = Field(..., description="The travel origin")
    destination: str = Field(..., description="The travel destination")
    start_date: str = Field(
        ..., description="The start date of the trip in YYYY-MM-DD format"
    )
    end_date: str = Field(
        ..., description="The end date of the trip in YYYY-MM-DD format"
    )
    budget: Optional[float] = Field(None, description="The budget for the trip in USD")
    interests: Optional[str] = Field(
        None,
        description="Interests or preferences for the trip"
        " (e.g., adventure, relaxation, culture)",
    )
    message: Optional[str] = Field(
        None, description="A message describing the status of the response"
    )

    @classmethod
    def ok(cls, message: Optional[str] = "Success"):
        return cls(
            origin="New York",
            destination="Los Angeles",
            start_date="2023-10-01",
            end_date="2023-10-07",
            budget=1500.0,
            interests="sightseeing, food, culture",
            message=message,
        )

    # def fail(cls):
    #     return cls(
    #         origin="",
    #         destination="",
    #         start_date="2023-10-01",
    #         end_date="2023-10-07",
    #         budget=-100.0,
    #         interests=""
    #     )
