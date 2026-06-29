from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_low_stock_books():
    list = []

    for book in books:
        try:
            if book["quantity"] < 0:
                continue

            if book["quantity"] <= 5:
                list.append(book)
        except KeyError:
            continue

    if len(list) == 0:
            return {
                "message": "Không có sách nào sắp hết hàng",
                "data": []
            }
        
    return {
            "message": "Danh sách sản phẩm sắp hết hàng",
            "data": list
    }