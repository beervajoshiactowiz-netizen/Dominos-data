from parser import parser
from models import Outlet
from db_config import create_table,insert_into_db
from pydantic import ValidationError
from lxml import html
import time
file=r"C:\Users\beerva.joshi\Downloads\Domino's Pizza Restaurants in Mumbai _ Nearby Pizza Shops in Mumbai – Domino’s India.html"
table_name="Outlets"
def load(file):
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
        return content

def main():
    create_table(table_name)
    raw=load(file)
    result=parser(raw)
    validated=[]
    for outlet in result:
        try:
            validated.append(Outlet(**outlet))
        except ValidationError as e:
            print("Validation Error: ",e)
    if validated:
        insert_into_db(table_name,validated)

if __name__=="__main__":
    st=time.time()
    main()
    et=time.time()
    print(et-st)