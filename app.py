from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from modules.auth_routes import router as auth_router
from modules.booking_routes import router as booking_router


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="TravelEase",
    description="Travel Booking Management System",
    version="1.0.0"
)


# ==========================================
# STATIC FILES
# ==========================================

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


# ==========================================
# AUTHENTICATION AND BOOKING ROUTERS
# ==========================================

app.include_router(auth_router)
app.include_router(booking_router)


# ==========================================
# HOME PAGE
# ==========================================

@app.get("/")
async def home():
    return FileResponse(TEMPLATES_DIR / "index.html")


# ==========================================
# DESTINATIONS PAGE
# ==========================================

@app.get("/destinations")
async def destinations():
    return FileResponse(TEMPLATES_DIR / "destinations.html")


# ==========================================
# OOTY
# ==========================================

@app.get("/ooty")
async def ooty():
    return FileResponse(TEMPLATES_DIR / "ooty.html")


# ==========================================
# SWITZERLAND
# ==========================================

@app.get("/switzerland")
async def switzerland():
    return FileResponse(TEMPLATES_DIR / "switzerland.html")


# ==========================================
# DUBAI
# ==========================================

@app.get("/dubai")
async def dubai():
    return FileResponse(TEMPLATES_DIR / "dubai.html")


# ==========================================
# THAILAND
# ==========================================

@app.get("/thailand")
async def thailand():
    return FileResponse(TEMPLATES_DIR / "thailand.html")


# ==========================================
# BALI
# ==========================================

@app.get("/bali")
async def bali():
    return FileResponse(TEMPLATES_DIR / "bali.html")


# ==========================================
# JAPAN
# ==========================================

@app.get("/japan")
async def japan():
    return FileResponse(TEMPLATES_DIR / "japan.html")


# ==========================================
# MALDIVES
# ==========================================

@app.get("/maldives")
async def maldives():
    return FileResponse(TEMPLATES_DIR / "maldives.html")


# ==========================================
# SINGAPORE
# ==========================================

@app.get("/singapore")
async def singapore():
    return FileResponse(TEMPLATES_DIR / "singapore.html")


# ==========================================
# ABU DHABI
# ==========================================

@app.get("/abu_dhabi")
async def abu_dhabi():
    return FileResponse(TEMPLATES_DIR / "abu_dhabi.html")


# ==========================================
# ITALY
# ==========================================

@app.get("/italy")
async def italy():
    return FileResponse(TEMPLATES_DIR / "italy.html")


# ==========================================
# FRANCE
# ==========================================

@app.get("/france")
async def france():
    return FileResponse(TEMPLATES_DIR / "france.html")


# ==========================================
# AUSTRALIA
# ==========================================

@app.get("/australia")
async def australia():
    return FileResponse(TEMPLATES_DIR / "australia.html")


# ==========================================
# NEW YORK
# ==========================================

@app.get("/newyork")
async def newyork():
    return FileResponse(TEMPLATES_DIR / "newyork.html")


# ==========================================
# PACKAGES PAGE
# ==========================================

@app.get("/packages")
async def packages():
    return FileResponse(TEMPLATES_DIR / "packages.html")


# ==========================================
# HOTELS PAGE
# ==========================================

@app.get("/hotels")
async def hotels():
    return FileResponse(TEMPLATES_DIR / "hotels.html")


# ==========================================
# CONTACT PAGE
# ==========================================

@app.get("/contact")
async def contact():
    return FileResponse(TEMPLATES_DIR / "contact.html")


# ==========================================
# REGISTER PAGE
# ==========================================

@app.get("/register")
async def register():
    return FileResponse(TEMPLATES_DIR / "register.html")


# ==========================================
# LOGIN PAGE
# ==========================================

@app.get("/login")
async def login():
    return FileResponse(TEMPLATES_DIR / "login.html")


# ==========================================
# DASHBOARD PAGE
# ==========================================

@app.get("/dashboard")
async def dashboard():
    return FileResponse(TEMPLATES_DIR / "dashboard.html")


# ==========================================
# MY BOOKINGS PAGE
# ==========================================

@app.get("/my-bookings")
async def my_bookings():
    return FileResponse(TEMPLATES_DIR / "my_bookings.html")


# ==========================================
# API HEALTH CHECK
# ==========================================

@app.get("/api/health")
async def health_check():
    return {
        "status": "success",
        "message": "TravelEase API is running!"
    }


# ==========================================
# API HOME
# ==========================================

@app.get("/api")
async def api_home():
    return {
        "message": "Welcome to TravelEase API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


# ==========================================
# AVAILABLE PAGES API
# ==========================================

@app.get("/api/pages")
async def available_pages():
    return {
        "pages": [
            "/",
            "/destinations",
            "/ooty",
            "/switzerland",
            "/dubai",
            "/thailand",
            "/bali",
            "/japan",
            "/maldives",
            "/singapore",
            "/abu_dhabi",
            "/italy",
            "/france",
            "/australia",
            "/newyork",
            "/packages",
            "/hotels",
            "/contact",
            "/register",
            "/login",
            "/dashboard",
            "/my-bookings"
        ]
    }