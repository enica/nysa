from typing import Optional

from pydantic import BaseModel


class DestinySearch(BaseModel):
    current: Optional[int] = 1
    size: Optional[int] = 10
    keyword: Optional[str] = None
    sort_field: Optional[str] = None
    name: Optional[str] = None
    year: Optional[int] = None
    month: Optional[int] = None
    day: Optional[int] = None
    gender: Optional[str] = None
    lunar: Optional[str] = None


class DestinyCreate(BaseModel):
    name: str
    year: int
    month: int
    day: int
    hour: int
    isLeapMonth: int = 0
    bornTimeGround: Optional[str] = None
    gender: str
    lunar: str
    solar_year: Optional[int] = None
    solar_month: Optional[int] = None
    solar_day: Optional[int] = None


class DestinyUpdate(BaseModel):
    name: Optional[str] = None
    year: Optional[int] = None
    month: Optional[int] = None
    day: Optional[int] = None
    hour: Optional[int] = None
    isLeapMonth: Optional[int] = None
    bornTimeGround: Optional[str] = None
    gender: Optional[str] = None
    lunar: Optional[str] = None
    solar_year: Optional[int] = None
    solar_month: Optional[int] = None
    solar_day: Optional[int] = None
