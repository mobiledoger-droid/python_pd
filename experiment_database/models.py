from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from datetime import datetime


class Base(DeclarativeBase):
    pass


class Experiment(Base):
    __tablename__ = 'experiments'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
    created_at: Mapped[datetime] = mapped_column()
    type: Mapped[int] = mapped_column()
    finished: Mapped[bool] = mapped_column(default=False)

    data_points: Mapped[list["DataPoint"]] = relationship(
        back_populates="experiment"
    )


class DataPoint(Base):
    __tablename__ = 'data_points'

    id: Mapped[int] = mapped_column(primary_key=True)
    real_value: Mapped[float] = mapped_column()
    target_value: Mapped[float] = mapped_column()

    experiment_id: Mapped[int] = mapped_column(
        ForeignKey("experiments.id")
    )

    experiment: Mapped["Experiment"] = relationship(
        back_populates="data_points"
    )