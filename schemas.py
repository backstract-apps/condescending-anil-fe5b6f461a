from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    manager_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    manager_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReportingCycles(BaseModel):
    cycle_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    due_date_dt: Optional[Any]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadReportingCycles(BaseModel):
    cycle_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    due_date_dt: Optional[Any]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WorkSubmissions(BaseModel):
    user_id: Optional[int]=None
    cycle_id: Optional[int]=None
    work_summary: Optional[str]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[Any]=None


class ReadWorkSubmissions(BaseModel):
    user_id: Optional[int]=None
    cycle_id: Optional[int]=None
    work_summary: Optional[str]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostWorkSubmissions(BaseModel):
    user_id: Optional[int]=None
    cycle_id: Optional[int]=None
    work_summary: Optional[str]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReportingCycles(BaseModel):
    cycle_name: Optional[str]=None
    start_date_dt: Optional[str]=None
    due_date_dt: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWorkSubmissionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    cycle_id: Optional[int]=None
    work_summary: Optional[str]=None
    status: Optional[str]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportingCyclesId(BaseModel):
    id: int = Field(...)
    cycle_name: Optional[str]=None
    start_date_dt: Optional[str]=None
    due_date_dt: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    manager_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    manager_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWorkSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_work_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReportingCyclesIdQueryParams(BaseModel):
    """Query parameter validation for get_reporting_cycles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReportingCyclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_reporting_cycles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_work_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
