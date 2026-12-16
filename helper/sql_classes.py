from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Member:
	id: int
	name: str 
	main_role: int 
	is_current: bool = False

@dataclass
class Band:
	id: int
	event_id: int 
	band_name: str

@dataclass
class BandMember:
	id: int
	band_id: int 
	member_id: int 
	main_role: int 

@dataclass
class Event:
	id: int
	name: str 
	organisers: str 
	location: str 
	start_time: datetime
	end_time: Optional[datetime] = None
	set_duration_minutes: int = 30
	is_paid: bool = False

@dataclass
class Booking:
	id: int
	name_of_booker: str 
	band_id: Optional[int] = None
	start_time: Optional[datetime] = None
	end_time: Optional[datetime] = None
	is_deleted: bool = False

@dataclass
class Admin:
	id: int
	name: str 
	password: str 

@dataclass
class Role:
	id: int
	name: str 