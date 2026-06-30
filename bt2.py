from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Le Van C",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Nguyen Van D",
        "category": "network",
        "year": 2019,
        "is_available": True
    }
]

# API 1: Lấy danh sách sách còn có thể mượn
# Bước 1: Client gửi yêu cầu GET /books/available
@app.get("/books/available")
def get_available_books():

    # Bước 2: FastAPI tìm đúng route "/books/available".

    # Bước 3: Hàm get_available_books() được thực thi.

    # Bước 4: Tạo danh sách rỗng để lưu các sách còn có thể mượn.
    available_books = []

    # Bước 5: Duyệt từng quyển sách trong danh sách books.
    for book in books:

        # Nếu sách còn có thể mượn thì thêm vào danh sách kết quả.
        if book["is_available"] == True:
            available_books.append(book)

    # Bước 6: Trả về danh sách sách còn có thể mượn.
    return available_books


# API 2: Lấy danh sách sách đang được mượn
# Bước 1: Client gửi yêu cầu GET /books/borrowed
@app.get("/books/borrowed")
def get_borrowed_books():

    # Bước 2: FastAPI tìm đúng route "/books/borrowed".

    # Bước 3: Hàm get_borrowed_books() được thực thi.

    # Bước 4: Tạo danh sách rỗng để lưu các sách đang được mượn.
    borrowed_books = []

    # Bước 5: Duyệt từng quyển sách trong danh sách books.
    for book in books:

        # Nếu sách đang được mượn thì thêm vào danh sách kết quả.
        if book["is_available"] == False:
            borrowed_books.append(book)

    # Bước 6: Trả về danh sách sách đang được mượn.
    return borrowed_books