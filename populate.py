import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker
from datetime import date
import models as m #custom



if __name__ == "__main__":
    #DSN = "postgresql://postgres:postgres@localhost:5432/library"
    #engine = sq.create_engine(DSN)

    engine = sq.create_engine(
        "postgresql+psycopg2://",
        connect_args={
            "host": "localhost",
            "database": "library",
            "user": "postgres",
            "password": "admin"
        }
    )

    m.create_tables(engine)

    # сессия
    Session = sessionmaker(bind=engine)
    session = Session()

    # создание объектов
    # Publisher
    for p in range(1, 4):
        pub = m.Publisher(name='Издатель ' + str(p))
        session.add(pub)
    session.commit()

    # Book
    book1 = m.Book(title="Капитанская дочка", id_publisher=1)
    book2 = m.Book(title="Руслан и Людмила", id_publisher=2)
    book3 = m.Book(title="Евгений Онегин", id_publisher=3)
    session.add_all([book1, book2, book3])
    session.commit()  # фиксируем изменения

    # Shop
    shop1 = m.Shop(name="Буквоед")
    shop2 = m.Shop(name="Лабиринт")
    shop3 = m.Shop(name='Книжный дом')
    session.add_all([shop1, shop2, shop3])
    session.commit()  # фиксируем изменения

    # Stock
    stock1 = m.Stock(id_book=1, id_shop=1, count=100)
    stock2 = m.Stock(id_book=2, id_shop=1, count=100)
    stock3 = m.Stock(id_book=1, id_shop=2, count=100)
    stock4 = m.Stock(id_book=3, id_shop=3, count=100)
    session.add_all([stock1, stock2, stock3, stock4])
    
    # Sale
    stock1 = session.get(m.Stock, 1)
    sale5 = m.Sale(price=600, date_sale=date(2022, 10, 26), id_stock=1, count=stock1.count - 1)
    sale1 = m.Sale(price=600, date_sale=date(2022, 11, 9), id_stock=1, count=stock1.count - 2)
    stock1.count -= 2  # Update stock

    stock2 = session.get(m.Stock, 2)
    sale2 = m.Sale(price=500, date_sale=date(2022, 11, 8), id_stock=2, count=stock2.count - 1)
    stock2.count -= 1

    stock3 = session.get(m.Stock, 3)
    sale3 = m.Sale(price=580, date_sale=date(2022, 11, 5), id_stock=3, count=stock3.count - 1)
    stock3.count -= 1

    stock4 = session.get(m.Stock, 4)
    sale4 = m.Sale(price=490, date_sale=date(2022, 11, 2), id_stock=4, count=stock4.count - 1)
    stock4.count -= 1

    session.add_all([sale5, sale1, sale2, sale3, sale4])
    session.commit()
    