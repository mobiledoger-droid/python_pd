from sqlalchemy.orm import Session
from sqlalchemy import select, func
from database import engine
from models import Experiment, DataPoint

with Session(engine) as session:

    results = session.execute(
        select(
            Experiment.id,
            Experiment.title,
            func.sum(DataPoint.real_value),
            func.avg(DataPoint.real_value),
            func.sum(DataPoint.target_value),
            func.avg(DataPoint.target_value)
        )
        .join(DataPoint)
        .group_by(Experiment.id, Experiment.title)
    ).all()

    for result in results:
        print("Eksperyment:", result[1])
        print("Suma wartości rzeczywistych:", result[2])
        print("Średnia wartości rzeczywistych:", result[3])
        print("Suma wartości zadanych:", result[4])
        print("Średnia wartości zadanych:", result[5])
        print()