from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DoctorProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    specialty: Optional[str]=None
    hourly_rate: Optional[float]=None
    delay_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadDoctorProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    specialty: Optional[str]=None
    hourly_rate: Optional[float]=None
    delay_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Availabilities(BaseModel):
    doctor_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    is_booked: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadAvailabilities(BaseModel):
    doctor_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    is_booked: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    patient_id: Optional[Union[int, float]]=None
    doctor_id: Optional[Union[int, float]]=None
    availability_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    is_vip: Optional[Union[int, float]]=None


class ReadAppointments(BaseModel):
    patient_id: Optional[Union[int, float]]=None
    doctor_id: Optional[Union[int, float]]=None
    availability_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    is_vip: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    appointment_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    appointment_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPayments(BaseModel):
    appointment_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    patient_id: Optional[Union[int, float]]=None
    doctor_id: Optional[Union[int, float]]=None
    availability_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    is_vip: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Union[int, float] = Field(...)
    patient_id: Optional[Union[int, float]]=None
    doctor_id: Optional[Union[int, float]]=None
    availability_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    is_vip: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostAvailabilities(BaseModel):
    doctor_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    is_booked: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAvailabilitiesId(BaseModel):
    id: Union[int, float] = Field(...)
    doctor_id: Optional[Union[int, float]]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    is_booked: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Union[int, float] = Field(...)
    appointment_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDoctorProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    specialty: Optional[str]=None
    hourly_rate: Optional[Any]=None
    delay_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDoctorProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    specialty: Optional[str]=None
    hourly_rate: Optional[Any]=None
    delay_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAvailabilitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_availabilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDoctorProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_doctor_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAvailabilitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_availabilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDoctorProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_doctor_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
