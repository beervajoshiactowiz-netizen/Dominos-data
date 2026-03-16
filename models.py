from pydantic import BaseModel, HttpUrl,field_validator
from typing import Optional
import re

class Outlet(BaseModel):
    OutletName: str
    area:str
    address:   str
    city: Optional[str]=None
    DeliveryTime:str
    Cost:str
    Status:str
    goodFor:str
    phone: str
    timing:  str
    pincode: Optional[int]=None
    StoreUrl :str
    menuUrl:   str



    @field_validator("pincode", mode="before")
    @classmethod
    def pincode_int(cls, v):
        if not v:
            return None

        return int(v)



    @field_validator("menuUrl","StoreUrl")
    @classmethod
    def url_check(cls, v):
        if v.startswith("http"):
            return v
        else:
            print("Invalid Url")