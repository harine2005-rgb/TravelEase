from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from datetime import date

from modules.booking import (
    create_booking,
    get_user_bookings,
    cancel_booking
)

from modules.auth_dependency import get_current_user


router = APIRouter(
    prefix="/api/bookings",
    tags=["Bookings"]
)


class BookingRequest(BaseModel):

    destination: str = Field(min_length=2, max_length=100)

    checkin: date

    checkout: date

    guests: int = Field(ge=1, le=20)


# ==========================================
# CREATE BOOKING
# ==========================================

@router.post("/")
async def book_trip(
    request: BookingRequest,
    current_user: dict = Depends(get_current_user)
):

    result = create_booking(
        int(current_user["sub"]),
        request.destination,
        request.checkin.isoformat(),
        request.checkout.isoformat(),
        request.guests
    )

    if result["status"] == "error":

        raise HTTPException(
            status_code=400,
            detail=result["message"]
        )

    return result


# ==========================================
# VIEW USER BOOKINGS
# ==========================================

@router.get("/")
async def view_bookings(
    current_user: dict = Depends(get_current_user)
):

    bookings = get_user_bookings(
        int(current_user["sub"])
    )

    return {
        "status": "success",
        "total_bookings": len(bookings),
        "bookings": bookings
    }


# ==========================================
# CANCEL BOOKING
# ==========================================

@router.delete("/{booking_id}")
async def cancel_user_booking(
    booking_id: int,
    current_user: dict = Depends(get_current_user)
):

    result = cancel_booking(
        booking_id,
        int(current_user["sub"])
    )

    if result["status"] == "error":

        raise HTTPException(
            status_code=400,
            detail=result["message"]
        )

    return result