from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.product_item_router import router as product_router
from app.api.user_router import router as user_router

# Create FastAPI application
app = FastAPI(
    title="Product Item API",
    description="A REST API for managing product items with vendor authentication and user management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(product_router)
app.include_router(user_router)


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Product Item API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
