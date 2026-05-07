import json
import uuid

from app.database import SessionLocal
from app.models import Document, FormulaEntry, User


def ensure_document(db):
    document = db.query(Document).order_by(Document.upload_date.desc()).first()
    if document:
        return document

    user = User(
        user_id=uuid.uuid4(),
        username_email=f"seed_user_{uuid.uuid4()}@example.com",
        password_hash="hashed_password_here",
        full_name="Seed User",
        role="Editor",
    )
    db.add(user)
    db.flush()

    document = Document(
        id=uuid.uuid4(),
        user_id=user.user_id,
        file_name="seed_document.pdf",
        file_path_url="/uploads/seed_document.pdf",
        status="Processed",
    )
    db.add(document)
    db.flush()
    return document


def seed_from_json(file_path="data.json"):
    db = SessionLocal()
    try:
        with open(file_path, "r", encoding="utf-8") as handle:
            items = json.load(handle)

        if not isinstance(items, list):
            raise ValueError("JSON must be a list of formula items.")

        document = ensure_document(db)
        entries = []
        for index, item in enumerate(items, start=1):
            latex_content = item.get("latex_content")
            if not latex_content:
                continue

            order_index = item.get("order_index", index)
            entries.append(
                FormulaEntry(
                    id=uuid.uuid4(),
                    document_id=document.id,
                    latex_content=latex_content,
                    order_index=order_index,
                )
            )

        if not entries:
            print("No valid formulas found in JSON.")
            return

        db.add_all(entries)
        db.commit()
        print(f"Inserted {len(entries)} formulas into document {document.id}.")
    except Exception as exc:
        db.rollback()
        print(f"Seed failed: {exc}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_from_json()
