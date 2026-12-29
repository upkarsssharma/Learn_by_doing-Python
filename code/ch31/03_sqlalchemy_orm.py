from sqlalchemy import String, create_engine, func, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    mapped_column,
)


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(60))
    price: Mapped[int]


if __name__ == "__main__":
    # MySQL: "mysql+mysqlconnector://root:<pwd>@localhost/shop_db"
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as s:
        s.add_all(
            [
                Product(name="Rice", price=420),
                Product(name="Atta", price=310),
                Product(name="Dal", price=150),
            ]
        )
        s.commit()

        stmt = (
            select(Product)
            .where(Product.price < 400)
            .order_by(Product.price)
        )
        print("Under 400:", [p.name for p in s.scalars(stmt)])

        rice = s.scalars(
            select(Product).filter_by(name="Rice")
        ).one()
        rice.price = 399  # auto UPDATE on commit
        s.commit()
        avg = s.scalar(select(func.avg(Product.price)))
        print("Avg price:", round(avg, 2))
