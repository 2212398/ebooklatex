import random
import uuid

from faker import Faker

from app.database import SessionLocal
from app.models import Document, User

def seed_data():
    # 1. Khởi tạo phiên làm việc (Session)
    db = SessionLocal()
    faker = Faker("vi_VN")
    faker.unique.clear()

    try:
        print("Đang tạo dữ liệu...")
        roles = ["Admin", "Editor", "Viewer"]
        statuses = ["Pending", "Processed", "Error"]

        # 2. Tạo 50 người dùng và 2-5 tài liệu cho mỗi người dùng
        for _ in range(50):
            user = User(
                user_id=uuid.uuid4(),
                username_email=faker.unique.email(),
                password_hash="hashed_password_here",
                full_name=faker.name(),
                role=random.choice(roles),
            )
            db.add(user)
            db.flush()  # Đẩy dữ liệu tạm thời để lấy user_id cho bảng sau

            document_count = random.randint(2, 5)
            documents = []
            for _ in range(document_count):
                file_token = uuid.uuid4()
                documents.append(
                    Document(
                        id=uuid.uuid4(),
                        user_id=user.user_id,
                        file_name=f"{faker.word().title()}_{file_token}.pdf",
                        file_path_url=f"/uploads/{file_token}.pdf",
                        status=random.choice(statuses),
                    )
                )

            db.add_all(documents)

        # 3. Xác nhận lưu toàn bộ thay đổi vào Database
        db.commit()
        print("Tạo dữ liệu thành công! Kiểm tra pgAdmin4 để xem kết quả.")

    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")
        db.rollback()  # Hoàn tác nếu có lỗi để tránh rác dữ liệu

    finally:
        db.close()  # Luôn đóng kết nối sau khi xong


if __name__ == "__main__":
    seed_data()