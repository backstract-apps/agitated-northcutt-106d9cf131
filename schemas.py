from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    created_at: datetime.time
    class Config:
        from_attributes = True


class Users(BaseModel):
    email_id: str
    password: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    email_id: str
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Admins(BaseModel):
    email_id: str
    password: str
    created_at: Optional[datetime.time]=None


class ReadAdmins(BaseModel):
    email_id: str
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    email_id: str
    password: str
    created_at: Optional[datetime.time]=None


class ReadCustomers(BaseModel):
    email_id: str
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email_id: str = Field(..., max_length=255)
    password: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersEmailId(BaseModel):
    email_id: str = Field(..., max_length=255)
    password: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersEmailIdQueryParams(BaseModel):
    """Query parameter validation for get_users_email_id"""
    email_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersEmailIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_email_id"""
    email_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
