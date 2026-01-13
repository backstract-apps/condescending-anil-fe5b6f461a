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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_work_submissions_id(db: Session, id: int):

    query = db.query(models.WorkSubmissions)
    query = query.filter(and_(models.WorkSubmissions.id == id))

    work_submissions_one = query.first()

    work_submissions_one = (
        (
            work_submissions_one.to_dict()
            if hasattr(work_submissions_one, "to_dict")
            else vars(work_submissions_one)
        )
        if work_submissions_one
        else work_submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_submissions_one": work_submissions_one},
    }
    return res


async def post_work_submissions(db: Session, raw_data: schemas.PostWorkSubmissions):
    user_id: int = raw_data.user_id
    cycle_id: int = raw_data.cycle_id
    work_summary: str = raw_data.work_summary
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "cycle_id": cycle_id,
        "work_summary": work_summary,
        "submitted_at_dt": submitted_at_dt,
    }
    new_work_submissions = models.WorkSubmissions(**record_to_be_added)
    db.add(new_work_submissions)
    db.commit()
    # db.refresh(new_work_submissions)
    work_submissions_inserted_record = new_work_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_submissions_inserted_record": work_submissions_inserted_record},
    }
    return res


async def get_reporting_cycles_id(db: Session, id: int):

    query = db.query(models.ReportingCycles)
    query = query.filter(and_(models.ReportingCycles.id == id))

    reporting_cycles_one = query.first()

    reporting_cycles_one = (
        (
            reporting_cycles_one.to_dict()
            if hasattr(reporting_cycles_one, "to_dict")
            else vars(reporting_cycles_one)
        )
        if reporting_cycles_one
        else reporting_cycles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reporting_cycles_one": reporting_cycles_one},
    }
    return res


async def post_reporting_cycles(db: Session, raw_data: schemas.PostReportingCycles):
    cycle_name: str = raw_data.cycle_name
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "cycle_name": cycle_name,
        "due_date_dt": due_date_dt,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_reporting_cycles = models.ReportingCycles(**record_to_be_added)
    db.add(new_reporting_cycles)
    db.commit()
    # db.refresh(new_reporting_cycles)
    reporting_cycles_inserted_record = new_reporting_cycles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reporting_cycles_inserted_record": reporting_cycles_inserted_record},
    }
    return res


async def put_work_submissions_id(db: Session, raw_data: schemas.PutWorkSubmissionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    cycle_id: int = raw_data.cycle_id
    work_summary: str = raw_data.work_summary
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    query = db.query(models.WorkSubmissions)
    query = query.filter(and_(models.WorkSubmissions.id == id))
    work_submissions_edited_record = query.first()

    if work_submissions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "cycle_id": cycle_id,
            "work_summary": work_summary,
            "submitted_at_dt": submitted_at_dt,
        }.items():
            setattr(work_submissions_edited_record, key, value)

        db.commit()

        # db.refresh(work_submissions_edited_record)

        work_submissions_edited_record = (
            work_submissions_edited_record.to_dict()
            if hasattr(work_submissions_edited_record, "to_dict")
            else vars(work_submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_submissions_edited_record": work_submissions_edited_record},
    }
    return res


async def put_reporting_cycles_id(db: Session, raw_data: schemas.PutReportingCyclesId):
    id: int = raw_data.id
    cycle_name: str = raw_data.cycle_name
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ReportingCycles)
    query = query.filter(and_(models.ReportingCycles.id == id))
    reporting_cycles_edited_record = query.first()

    if reporting_cycles_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "cycle_name": cycle_name,
            "due_date_dt": due_date_dt,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(reporting_cycles_edited_record, key, value)

        db.commit()

        # db.refresh(reporting_cycles_edited_record)

        reporting_cycles_edited_record = (
            reporting_cycles_edited_record.to_dict()
            if hasattr(reporting_cycles_edited_record, "to_dict")
            else vars(reporting_cycles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reporting_cycles_edited_record": reporting_cycles_edited_record},
    }
    return res


async def delete_reporting_cycles_id(db: Session, id: int):

    query = db.query(models.ReportingCycles)
    query = query.filter(and_(models.ReportingCycles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reporting_cycles_deleted = record_to_delete.to_dict()
    else:
        reporting_cycles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reporting_cycles_deleted": reporting_cycles_deleted},
    }
    return res


async def get_work_submissions(db: Session):

    query = db.query(models.WorkSubmissions)

    work_submissions_all = query.all()
    work_submissions_all = (
        [new_data.to_dict() for new_data in work_submissions_all]
        if work_submissions_all
        else work_submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_submissions_all": work_submissions_all},
    }
    return res


async def get_reporting_cycles(db: Session):

    query = db.query(models.ReportingCycles)

    reporting_cycles_all = query.all()
    reporting_cycles_all = (
        [new_data.to_dict() for new_data in reporting_cycles_all]
        if reporting_cycles_all
        else reporting_cycles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reporting_cycles_all": reporting_cycles_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    manager_id: int = raw_data.manager_id
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "manager_id": manager_id,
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


async def delete_users_id(db: Session, id: int):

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


async def get_users(db: Session):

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


async def get_users_id(db: Session, id: int):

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    manager_id: int = raw_data.manager_id
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "manager_id": manager_id,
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


async def delete_work_submissions_id(db: Session, id: int):

    query = db.query(models.WorkSubmissions)
    query = query.filter(and_(models.WorkSubmissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        work_submissions_deleted = record_to_delete.to_dict()
    else:
        work_submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_submissions_deleted": work_submissions_deleted},
    }
    return res
