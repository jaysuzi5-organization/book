from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.orm import Session
from framework.db import get_db
from models.book import Book, BookCreate
from datetime import datetime, UTC

router = APIRouter()

def serialize_sqlalchemy_obj(obj):
    """
    Convert a SQLAlchemy ORM model instance into a dictionary.

    Args:
        obj: SQLAlchemy model instance.

    Returns:
        dict: Dictionary containing all column names and their values.
    """
    return {column.name: getattr(obj, column.name) for column in obj.__table__.columns}


@router.get("/api/v1/book")
def list_book(
    page: int = Query(1, ge=1, description="Page number to retrieve"),
    limit: int = Query(10, ge=1, le=100, description="Number of records per page"),
    db: Session = Depends(get_db)
):
    """
    Retrieve a paginated list of Book records.

    Args:
        page (int): Page number starting from 1.
        limit (int): Maximum number of records to return per page.
        db (Session): SQLAlchemy database session.

    Returns:
        list[dict]: A list of serialized Book records.
    """
    try:
        offset = (page - 1) * limit
        book_records = db.query(Book).offset(offset).limit(limit).all()
        return [serialize_sqlalchemy_obj(item) for item in book_records]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/api/v1/book")
def create_record(
    book_data: BookCreate = Body(..., description="Data for the new record"),
    db: Session = Depends(get_db)
):
    """
    Create a new Book record.

    Args:
        book_data (BookCreate): Data model for the record to create.
        db (Session): SQLAlchemy database session.

    Returns:
        dict: The newly created Book record.
    """
    try:
        data = book_data.model_dump(exclude_unset=True)
        new_record = Book(**data)
        new_record.create_date = datetime.now(UTC)
        new_record.update_date = datetime.now(UTC)

        db.add(new_record)
        db.commit()
        db.refresh(new_record)
        return serialize_sqlalchemy_obj(new_record)
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/api/v1/book/{id}")
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    """
    Retrieve a single Book record by ID.

    Args:
        id (int): The ID of the record.
        db (Session): SQLAlchemy database session.

    Returns:
        dict: The matching Book record.

    Raises:
        HTTPException: If the record is not found.
    """
    try:
        record = db.query(Book).filter(Book.id == id).first()
        if not record:
            raise HTTPException(status_code=404, detail=f"Book with id {id} not found")
        return serialize_sqlalchemy_obj(record)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.put("/api/v1/book/{id}")
def update_book_full(
    id: int,
    book_data: BookCreate = Body(..., description="Updated data for the record"),
    db: Session = Depends(get_db)
):
    """
    Fully update an existing Book record (all fields required).

    Args:
        id (int): The ID of the record to update.
        book_data (BookCreate): Updated record data (all fields).
        db (Session): SQLAlchemy database session.

    Returns:
        dict: The updated Book record.

    Raises:
        HTTPException: If the record is not found.
    """
    try:
        record = db.query(Book).filter(Book.id == id).first()
        if not record:
            raise HTTPException(status_code=404, detail=f"Book with id {id} not found")

        data = book_data.model_dump(exclude_unset=False)
        for key, value in data.items():
            setattr(record, key, value)

        record.update_date = datetime.now(UTC)
        db.commit()
        db.refresh(record)
        return serialize_sqlalchemy_obj(record)
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.patch("/api/v1/book/{id}")
def update_book_partial(
    id: int,
    book_data: BookCreate = Body(..., description="Partial updated data for the record"),
    db: Session = Depends(get_db)
):
    """
    Partially update an existing Book record (only provided fields are updated).

    Args:
        id (int): The ID of the record to update.
        Book_data (BookCreate): Partial updated data.
        db (Session): SQLAlchemy database session.

    Returns:
        dict: The updated Book record.

    Raises:
        HTTPException: If the record is not found.
    """
    try:
        record = db.query(Book).filter(Book.id == id).first()
        if not record:
            raise HTTPException(status_code=404, detail=f"Book with id {id} not found")

        data = book_data.model_dump(exclude_unset=True)
        for key, value in data.items():
            setattr(record, key, value)

        record.update_date = datetime.now(UTC)
        db.commit()
        db.refresh(record)
        return serialize_sqlalchemy_obj(record)
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.delete("/api/v1/book/{id}")
def delete_book(id: int, db: Session = Depends(get_db)):
    """
    Delete a Book record by ID.

    Args:
        id (int): The ID of the record to delete.
        db (Session): SQLAlchemy database session.

    Returns:
        dict: Confirmation message.

    Raises:
        HTTPException: If the record is not found.
    """
    try:
        record = db.query(Book).filter(Book.id == id).first()
        if not record:
            raise HTTPException(status_code=404, detail=f"Book with id {id} not found")

        db.delete(record)
        db.commit()
        return {"detail": f"Book with id {id} deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
