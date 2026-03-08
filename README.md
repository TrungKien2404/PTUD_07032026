1. Thông tin sinh viên

Họ và tên: Nguyễn Văn A

MSSV: 20xxxxxx

Lớp: xxx

Môn học: Phát triển Ứng dụng

2. Tech Stack

Project sử dụng các công nghệ sau:

Backend: FastAPI

Frontend: React JS

Database: SQLite

3. Tools sử dụng

Các công cụ hỗ trợ trong quá trình phát triển:

Lovable

Angrivity

Cursor

Windsurf

Git & GitHub

4. Cấu trúc project
project/
│
├── backend/
│   ├── main.py
│   ├── database.db
│   └── models.py
│
├── frontend/
│   ├── src/
│   └── package.json
│
├── data/
│   └── seed_data.py
│
└── README.md
5. Data

Thư mục data/ chứa file dùng để sinh dữ liệu mẫu cho database SQLite.

Ví dụ:

data/
 └── seed_data.py

File này dùng để tạo dữ liệu test cho hệ thống.

6. Log quá trình thực hiện
Version 1

Tạo backend bằng FastAPI

Kết nối SQLite

Tạo API CRUD cơ bản

Version 2

Tạo frontend bằng React

Gọi API từ FastAPI

Hiển thị dữ liệu lên giao diện

7. Cách chạy project
Backend
pip install fastapi uvicorn
uvicorn main:app --reload

Mở trình duyệt:

http://127.0.0.1:8000
Frontend
npm install
npm start
8. Github commit history

Project có ít nhất 2 commit tương ứng với:

Version 1: Backend

Version 2: Frontend