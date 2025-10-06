from fastapi import FastAPI, Request
from services import weather_service, maps_service, budget_service, events_service

app = FastAPI()

@app.post("/weather")
async def weather_endpoint(request: Request):
    body = await request.json()
    return weather_service.get_weather(body.get("location"), body.get("date"))

@app.post("/maps")
async def maps_endpoint(request: Request):
    body = await request.json()
    return maps_service.get_route(body.get("origin"), body.get("destination"))

@app.post("/budget")
async def budget_endpoint(request: Request):
    body = await request.json()
    return budget_service.estimate_budget(body.get("route"))

@app.post("/events")
async def events_endpoint(request: Request):
    body = await request.json()
    return events_service.get_events(body.get("location"), body.get("date_range"))

@app.get("/")
async def func(request:Request):
    print(dict(request.headers))
    print(request.method)
    print(request.url)
    print(request.client)
    return {"message":"mumma  cutu hu mai"}

