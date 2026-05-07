from sqlalchemy import func

from app.database import SessionLocal
from app.models import Document, FormulaEntry, User


def fetch_users_with_document_counts(session):
    return (
        session.query(
            User.user_id,
            User.username_email,
            User.full_name,
            func.count(Document.id).label("document_count"),
        )
        .outerjoin(Document, User.user_id == Document.user_id)
        .group_by(User.user_id, User.username_email, User.full_name)
        .order_by(User.username_email)
        .all()
    )


def search_formulas_by_keyword(session, keyword: str):
    if not keyword:
        return []

    pattern = f"%{keyword}%"
    return (
        session.query(FormulaEntry)
        .filter(FormulaEntry.latex_content.ilike(pattern))
        .order_by(FormulaEntry.created_at.desc())
        .all()
    )


def main() -> None:
    session = SessionLocal()
    try:
        rows = fetch_users_with_document_counts(session)
        if not rows:
            print("No users found.")
            return

        print("User document counts:")
        for user_id, username_email, full_name, document_count in rows:
            display_name = full_name or "(no full name)"
            print(f"- {username_email} | {display_name} | {document_count}")

        keyword = "sqrt"
        matched_formulas = search_formulas_by_keyword(session, keyword)
        print(f"\nFormulas containing '{keyword}':")
        if not matched_formulas:
            print("- (none)")
        else:
            for formula in matched_formulas:
                print(f"- {formula.id} | {formula.latex_content}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
