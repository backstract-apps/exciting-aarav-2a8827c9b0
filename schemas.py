from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Providers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadProviders(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration: Optional[int]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration: Optional[int]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    date_time: Optional[Any]=None
    status: Optional[str]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None


class ReadAppointments(BaseModel):
    date_time: Optional[Any]=None
    status: Optional[str]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    class Config:
        from_attributes = True


class ProviderSchedules(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None


class ReadProviderSchedules(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PutClientsClientId(BaseModel):
    client_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviders(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutProvidersProviderId(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration: Optional[int]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    name: Optional[str]=None
    duration: Optional[int]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    date_time: Optional[str]=None
    status: Optional[str]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviderSchedules(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    date_time: Optional[str]=None
    status: Optional[str]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutProviderSchedulesScheduleId(BaseModel):
    schedule_id: Optional[int]=None
    provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True

