from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_clients_client_id(db: Session, client_id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def put_clients_client_id(db: Session, raw_data: schemas.PutClientsClientId):
    client_id: int = raw_data.client_id
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "name": name,
            "client_id": client_id,
            "contact_details": contact_details,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def post_providers(db: Session, raw_data: schemas.PostProviders):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    record_to_be_added = {"name": name, "contact_info": contact_info}
    new_providers = models.Providers(**record_to_be_added)
    db.add(new_providers)
    db.commit()
    db.refresh(new_providers)
    providers_inserted_record = new_providers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_inserted_record": providers_inserted_record},
    }
    return res


async def put_providers_provider_id(
    db: Session, raw_data: schemas.PutProvidersProviderId
):
    provider_id: int = raw_data.provider_id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.provider_id == provider_id))
    providers_edited_record = query.first()

    if providers_edited_record:
        for key, value in {
            "name": name,
            "provider_id": provider_id,
            "contact_info": contact_info,
        }.items():
            setattr(providers_edited_record, key, value)

        db.commit()
        db.refresh(providers_edited_record)

        providers_edited_record = (
            providers_edited_record.to_dict()
            if hasattr(providers_edited_record, "to_dict")
            else vars(providers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_edited_record": providers_edited_record},
    }
    return res


async def delete_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.provider_id == provider_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        providers_deleted = record_to_delete.to_dict()
    else:
        providers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_deleted": providers_deleted},
    }
    return res


async def get_providers(db: Session):

    query = db.query(models.Providers)

    providers_all = query.all()
    providers_all = (
        [new_data.to_dict() for new_data in providers_all]
        if providers_all
        else providers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_all": providers_all},
    }
    return res


async def post_services(db: Session, raw_data: schemas.PostServices):
    name: str = raw_data.name
    duration: int = raw_data.duration

    record_to_be_added = {"name": name, "duration": duration}
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_inserted_record": services_inserted_record},
    }
    return res


async def get_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.provider_id == provider_id))

    providers_one = query.first()

    providers_one = (
        (
            providers_one.to_dict()
            if hasattr(providers_one, "to_dict")
            else vars(providers_one)
        )
        if providers_one
        else providers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_one": providers_one},
    }
    return res


async def get_appointments(db: Session):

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


async def delete_clients_client_id(db: Session, client_id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def get_provider_schedules(db: Session):

    query = db.query(models.ProviderSchedules)

    provider_schedules_all = query.all()
    provider_schedules_all = (
        [new_data.to_dict() for new_data in provider_schedules_all]
        if provider_schedules_all
        else provider_schedules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"provider_schedules_all": provider_schedules_all},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def put_services_service_id(db: Session, raw_data: schemas.PutServicesServiceId):
    service_id: int = raw_data.service_id
    name: str = raw_data.name
    duration: int = raw_data.duration

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "name": name,
            "duration": duration,
            "service_id": service_id,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()
        db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_edited_record": services_edited_record},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    date_time: str = raw_data.date_time
    status: str = raw_data.status
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id

    record_to_be_added = {
        "status": status,
        "client_id": client_id,
        "date_time": date_time,
        "service_id": service_id,
        "provider_id": provider_id,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    record_to_be_added = {"name": name, "contact_details": contact_details}
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def get_services(db: Session):

    query = db.query(models.Services)

    services_all = query.all()
    services_all = (
        [new_data.to_dict() for new_data in services_all]
        if services_all
        else services_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_all": services_all},
    }
    return res


async def post_provider_schedules(db: Session, raw_data: schemas.PostProviderSchedules):
    provider_id: int = raw_data.provider_id
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time

    record_to_be_added = {
        "end_time": end_time,
        "start_time": start_time,
        "provider_id": provider_id,
    }
    new_provider_schedules = models.ProviderSchedules(**record_to_be_added)
    db.add(new_provider_schedules)
    db.commit()
    db.refresh(new_provider_schedules)
    provider_schedules_inserted_record = new_provider_schedules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "provider_schedules_inserted_record": provider_schedules_inserted_record
        },
    }
    return res


async def get_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    services_one = query.first()

    services_one = (
        (
            services_one.to_dict()
            if hasattr(services_one, "to_dict")
            else vars(services_one)
        )
        if services_one
        else services_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_one": services_one},
    }
    return res


async def delete_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_deleted": services_deleted},
    }
    return res


async def delete_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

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


async def get_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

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


async def put_appointments_appointment_id(
    db: Session, raw_data: schemas.PutAppointmentsAppointmentId
):
    appointment_id: int = raw_data.appointment_id
    date_time: str = raw_data.date_time
    status: str = raw_data.status
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "status": status,
            "client_id": client_id,
            "date_time": date_time,
            "service_id": service_id,
            "provider_id": provider_id,
            "appointment_id": appointment_id,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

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


async def delete_provider_schedules_schedule_id(db: Session, schedule_id: int):

    query = db.query(models.ProviderSchedules)
    query = query.filter(and_(models.ProviderSchedules.schedule_id == schedule_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        provider_schedules_deleted = record_to_delete.to_dict()
    else:
        provider_schedules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"provider_schedules_deleted": provider_schedules_deleted},
    }
    return res


async def get_provider_schedules_schedule_id(db: Session, schedule_id: int):

    query = db.query(models.ProviderSchedules)
    query = query.filter(and_(models.ProviderSchedules.schedule_id == schedule_id))

    provider_schedules_one = query.first()

    provider_schedules_one = (
        (
            provider_schedules_one.to_dict()
            if hasattr(provider_schedules_one, "to_dict")
            else vars(provider_schedules_one)
        )
        if provider_schedules_one
        else provider_schedules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"provider_schedules_one": provider_schedules_one},
    }
    return res


async def put_provider_schedules_schedule_id(
    db: Session, raw_data: schemas.PutProviderSchedulesScheduleId
):
    schedule_id: int = raw_data.schedule_id
    provider_id: int = raw_data.provider_id
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time

    query = db.query(models.ProviderSchedules)
    query = query.filter(and_(models.ProviderSchedules.schedule_id == schedule_id))
    provider_schedules_edited_record = query.first()

    if provider_schedules_edited_record:
        for key, value in {
            "end_time": end_time,
            "start_time": start_time,
            "provider_id": provider_id,
            "schedule_id": schedule_id,
        }.items():
            setattr(provider_schedules_edited_record, key, value)

        db.commit()
        db.refresh(provider_schedules_edited_record)

        provider_schedules_edited_record = (
            provider_schedules_edited_record.to_dict()
            if hasattr(provider_schedules_edited_record, "to_dict")
            else vars(provider_schedules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"provider_schedules_edited_record": provider_schedules_edited_record},
    }
    return res
