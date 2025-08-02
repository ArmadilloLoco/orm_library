import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select
import models as m

engine = sq.create_engine(
    "postgresql+psycopg2://",
    connect_args={
        "host": "localhost",
        "database": "library",
        "user": "postgres",
        "password": "admin"
        }
    )

Session = sessionmaker(bind=engine)
session = Session()

# Build the query using column-based joins instead of relationships
stmt = (
    select(m.Sale)
    .join(m.Sale.stock)
    .join(m.Stock.book)
    .where(m.Book.title == "Капитанская дочка")
)

# Execute the query
results = session.scalars(stmt).all()

# Print results
for sale in results:
    print(f"Price: {sale.price}, Date: {sale.date_sale}")
