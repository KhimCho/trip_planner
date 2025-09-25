from fastapi import APIRouter

from utils.crews import CustomTripCrew

router = APIRouter(prefix="/planning", tags=["Trip Planning"])



@router.get("/plan")
def get_trip_plan(
    origin: str = "New York",
    destination: str = "Los Angeles",
    interests: str = "sightseeing, food, culture",
    days: int = 3
):
    run = CustomTripCrew(
        origin=origin,
        destination=destination,
        interests=interests,
        trip_range=f"next {days} days",
    )
    return run.run()
    # Alternatively, if you want to return a sample response:
    # return {
    #     "destination": destination,
    #     "days": days,
    #     "plan": f"Sample trip plan for {destination} in {days} days"
    # }