import json
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException

# Файл с данными лежит рядом с main.py (замените на своё имя файла)
DATA_FILE = next(Path(__file__).parent.glob("*.json"))

app = FastAPI(title="АвтоМаркет API")


def load_cars() -> list:
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


@app.get("/")
def root():
    return {"message": "Сервер работает"}


@app.get("/cars")
def get_cars():
    return load_cars()


# Маршрут /cars/search должен быть объявлен ДО /cars/{car_id},
# иначе слово "search" будет принято за id.
@app.get("/cars/search")
def search_cars(
    brand: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    is_new: Optional[bool] = None,
):
    cars = load_cars()
    if brand is not None:
        cars = [c for c in cars if c["brand"].lower() == brand.lower()]
    if min_price is not None:
        cars = [c for c in cars if c["price"] >= min_price]
    if max_price is not None:
        cars = [c for c in cars if c["price"] <= max_price]
    if is_new is not None:
        cars = [c for c in cars if c["isNew"] == is_new]
    return cars


@app.get("/cars/{car_id}")
def get_car(car_id: int):
    for car in load_cars():
        if car["id"] == car_id:
            return car
    raise HTTPException(status_code=404, detail="Автомобиль не найден")
