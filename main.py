from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from datetime import datetime
import time
from src.database.base import Base
from src.database.sessionmaker import engine
from src.logger.custom_logger import logger
from src.excptions.custom_exceptions import AppHTTPException
from src.routers import userRouters, blogRouters


""""
This is the main application file for the FastAPI project. It sets up the FastAPI application, including middleware, routers, and exception handlers.
The application includes a lifespan event handler for logging startup and shutdown times, as well as middleware for logging requests and handling CORS.
The application also includes exception handlers for custom application exceptions and generic exceptions, providing structured error responses and logging of errors. 
Finally, a health check endpoint is defined to verify that the application is running correctly.
"""

Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):

    """
    Lifespan event handler for the FastAPI application.
    This function is executed during the startup and shutdown phases of the application.
    """
    logger.info("Starting up the application...")
    start_time = time.time()
    yield
    end_time = time.time()
    logger.info(f"Application shutdown completed in {end_time - start_time:.2f} seconds.")


app = FastAPI(
    title="Blog API",
    description="A simple blog API built with FastAPI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(userRouters.router)
app.include_router(blogRouters.router)


@app.middleware("http")
async def log_requests(request, call_next):

    """
    Middleware for logging incoming HTTP requests and their processing time.
    This middleware logs the method and URL of each incoming request, as well as the time taken to process the request. 
    It uses the custom logger defined in the src.logger.custom_logger module to log this information in a structured format.
    """


    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
   
    return response


@app.exception_handler(AppHTTPException)
async def app_http_exception_handler(request: Request, exc: AppHTTPException):

    """
    Exception handler for custom application exceptions (AppHTTPException).
    This handler logs the error details using the custom logger and returns a JSON response with the appropriate status code and error message.
    The AppHTTPException is a custom exception class defined in the src.excptions.custom_exceptions module, which includes a status code and a detail message.
    """
   
    logger.error(f"Error occurred: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):

    """
    Exception handler for generic exceptions.
    This handler logs the unexpected error using the custom logger and returns a JSON response with a 500 status code and a generic error message.
    This handler is a catch-all for any exceptions that are not specifically handled by other exception handlers, 
    providing a fallback mechanism to ensure that the application can gracefully handle unexpected errors and provide useful information for debugging.
    """

    logger.error(f"Unexpected error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected error occurred. Please try again later."}
    )

@app.get("/")
async def health_check():    
    return {
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)