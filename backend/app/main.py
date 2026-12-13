from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from .models import Subscriber
from .schemas import SubscriberCreate, SubscriberRead, SubscriberUpdate

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ISP Manager API",
    description="Starter API for managing subscribers of small Internet Service Providers.",
    version="0.1.0",
)

@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "service": "isp-manager-api", "version": "0.1.0"}

@app.post("/api/v1/subscribers", response_model=SubscriberRead, status_code=status.HTTP_201_CREATED, tags=["subscribers"])
def create_subscriber(payload: SubscriberCreate, db: Session = Depends(get_db)):
    subscriber = Subscriber(**payload.model_dump())
    db.add(subscriber)
    db.commit()
    db.refresh(subscriber)
    return subscriber

@app.get("/api/v1/subscribers", response_model=list[SubscriberRead], tags=["subscribers"])
def list_subscribers(
    active_only: bool = True,
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    stmt = select(Subscriber)
    if active_only:
        stmt = stmt.where(Subscriber.is_active.is_(True))
    stmt = stmt.order_by(Subscriber.id).offset(offset).limit(limit)
    return list(db.scalars(stmt).all())

@app.get("/api/v1/subscribers/{subscriber_id}", response_model=SubscriberRead, tags=["subscribers"])
def get_subscriber(subscriber_id: int, db: Session = Depends(get_db)):
    subscriber = db.get(Subscriber, subscriber_id)
    if subscriber is None:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    return subscriber

@app.patch("/api/v1/subscribers/{subscriber_id}", response_model=SubscriberRead, tags=["subscribers"])
def update_subscriber(subscriber_id: int, payload: SubscriberUpdate, db: Session = Depends(get_db)):
    subscriber = db.get(Subscriber, subscriber_id)
    if subscriber is None:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(subscriber, key, value)
    db.commit()
    db.refresh(subscriber)
    return subscriber

@app.delete("/api/v1/subscribers/{subscriber_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["subscribers"])
def deactivate_subscriber(subscriber_id: int, db: Session = Depends(get_db)):
    subscriber = db.get(Subscriber, subscriber_id)
    if subscriber is None:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    subscriber.is_active = False
    db.commit()
    return None
