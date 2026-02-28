from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_payments(request: Request, db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_availabilities_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Availabilities)
    query = query.filter(and_(models.Availabilities.id == id))

    availabilities_one = query.first()

    availabilities_one = (
        (
            availabilities_one.to_dict()
            if hasattr(availabilities_one, "to_dict")
            else vars(availabilities_one)
        )
        if availabilities_one
        else availabilities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availabilities_one": availabilities_one},
    }
    return res


async def get_doctor_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DoctorProfiles)
    query = query.filter(and_(models.DoctorProfiles.id == id))

    doctor_profiles_one = query.first()

    doctor_profiles_one = (
        (
            doctor_profiles_one.to_dict()
            if hasattr(doctor_profiles_one, "to_dict")
            else vars(doctor_profiles_one)
        )
        if doctor_profiles_one
        else doctor_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_one": doctor_profiles_one},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    appointment_id: Union[int, float] = raw_data.appointment_id
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "created_at_dt": created_at_dt,
        "appointment_id": appointment_id,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    # db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def delete_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_appointments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def post_appointments(
    request: Request,
    db: Session,
    raw_data: schemas.PostAppointments,
):
    patient_id: Union[int, float] = raw_data.patient_id
    doctor_id: Union[int, float] = raw_data.doctor_id
    availability_id: Union[int, float] = raw_data.availability_id
    status: str = raw_data.status
    is_vip: Union[int, float] = raw_data.is_vip

    record_to_be_added = {
        "is_vip": is_vip,
        "status": status,
        "doctor_id": doctor_id,
        "patient_id": patient_id,
        "availability_id": availability_id,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    # db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def put_appointments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAppointmentsId,
):
    id: Union[int, float] = raw_data.id
    patient_id: Union[int, float] = raw_data.patient_id
    doctor_id: Union[int, float] = raw_data.doctor_id
    availability_id: Union[int, float] = raw_data.availability_id
    status: str = raw_data.status
    is_vip: Union[int, float] = raw_data.is_vip

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "is_vip": is_vip,
            "status": status,
            "doctor_id": doctor_id,
            "patient_id": patient_id,
            "availability_id": availability_id,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()

        # db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def delete_appointments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def get_availabilities(request: Request, db: Session):

    query = db.query(models.Availabilities)

    availabilities_all = query.all()
    availabilities_all = (
        [new_data.to_dict() for new_data in availabilities_all]
        if availabilities_all
        else availabilities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availabilities_all": availabilities_all},
    }
    return res


async def post_availabilities(
    request: Request,
    db: Session,
    raw_data: schemas.PostAvailabilities,
):
    doctor_id: Union[int, float] = raw_data.doctor_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    is_booked: Union[int, float] = raw_data.is_booked
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "doctor_id": doctor_id,
        "is_booked": is_booked,
        "end_time_dt": end_time_dt,
        "created_at_dt": created_at_dt,
        "start_time_dt": start_time_dt,
    }
    new_availabilities = models.Availabilities(**record_to_be_added)
    db.add(new_availabilities)
    db.commit()
    # db.refresh(new_availabilities)
    availabilities_inserted_record = new_availabilities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availabilities_inserted_record": availabilities_inserted_record},
    }
    return res


async def put_availabilities_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAvailabilitiesId,
):
    id: Union[int, float] = raw_data.id
    doctor_id: Union[int, float] = raw_data.doctor_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    is_booked: Union[int, float] = raw_data.is_booked
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Availabilities)
    query = query.filter(and_(models.Availabilities.id == id))
    availabilities_edited_record = query.first()

    if availabilities_edited_record:
        for key, value in {
            "id": id,
            "doctor_id": doctor_id,
            "is_booked": is_booked,
            "end_time_dt": end_time_dt,
            "created_at_dt": created_at_dt,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(availabilities_edited_record, key, value)

        db.commit()

        # db.refresh(availabilities_edited_record)

        availabilities_edited_record = (
            availabilities_edited_record.to_dict()
            if hasattr(availabilities_edited_record, "to_dict")
            else vars(availabilities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availabilities_edited_record": availabilities_edited_record},
    }
    return res


async def delete_availabilities_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.Availabilities)
    query = query.filter(and_(models.Availabilities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        availabilities_deleted = record_to_delete.to_dict()
    else:
        availabilities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availabilities_deleted": availabilities_deleted},
    }
    return res


async def get_appointments(request: Request, db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: Union[int, float] = raw_data.id
    appointment_id: Union[int, float] = raw_data.appointment_id
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "created_at_dt": created_at_dt,
            "appointment_id": appointment_id,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        # db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def get_doctor_profiles(request: Request, db: Session):

    query = db.query(models.DoctorProfiles)

    doctor_profiles_all = query.all()
    doctor_profiles_all = (
        [new_data.to_dict() for new_data in doctor_profiles_all]
        if doctor_profiles_all
        else doctor_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_all": doctor_profiles_all},
    }
    return res


async def post_doctor_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostDoctorProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    specialty: str = raw_data.specialty
    hourly_rate: float = raw_data.hourly_rate
    delay_minutes: Union[int, float] = raw_data.delay_minutes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "specialty": specialty,
        "hourly_rate": hourly_rate,
        "created_at_dt": created_at_dt,
        "delay_minutes": delay_minutes,
    }
    new_doctor_profiles = models.DoctorProfiles(**record_to_be_added)
    db.add(new_doctor_profiles)
    db.commit()
    # db.refresh(new_doctor_profiles)
    doctor_profiles_inserted_record = new_doctor_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_inserted_record": doctor_profiles_inserted_record},
    }
    return res


async def put_doctor_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDoctorProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    specialty: str = raw_data.specialty
    hourly_rate: float = raw_data.hourly_rate
    delay_minutes: Union[int, float] = raw_data.delay_minutes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DoctorProfiles)
    query = query.filter(and_(models.DoctorProfiles.id == id))
    doctor_profiles_edited_record = query.first()

    if doctor_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "specialty": specialty,
            "hourly_rate": hourly_rate,
            "created_at_dt": created_at_dt,
            "delay_minutes": delay_minutes,
        }.items():
            setattr(doctor_profiles_edited_record, key, value)

        db.commit()

        # db.refresh(doctor_profiles_edited_record)

        doctor_profiles_edited_record = (
            doctor_profiles_edited_record.to_dict()
            if hasattr(doctor_profiles_edited_record, "to_dict")
            else vars(doctor_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_edited_record": doctor_profiles_edited_record},
    }
    return res


async def delete_doctor_profiles_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.DoctorProfiles)
    query = query.filter(and_(models.DoctorProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        doctor_profiles_deleted = record_to_delete.to_dict()
    else:
        doctor_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_deleted": doctor_profiles_deleted},
    }
    return res


async def get_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res
