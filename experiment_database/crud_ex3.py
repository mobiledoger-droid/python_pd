from sqlalchemy.orm import Session
from database import engine
from datetime import datetime
from models import Experiment, DataPoint
import random
from sqlalchemy import select

with Session(engine) as session:
    # experiment = session.get(Experiment, 1)
    # if experiment is not None:
    #     session.delete(experiment)
    #     session.commit()

    experiment1 = Experiment(
        title="Eksperyment 1",
        created_at=datetime(2020, 1, 1),
        type=1,
    )

    experiment2 = Experiment(
        title="Eksperyment 2",
        created_at=datetime(2020, 1, 2),
        type=2,
    )

    session.add_all([experiment1, experiment2])
    session.commit()

    for i in range(10):
        data_point = DataPoint(
            real_value= random.random(),
            target_value= random.random(),
        )
        session.add(data_point)

    session.commit()

    # Pobieranie eksperymentów
    experiments = session.scalars(select(Experiment)).all()

    # Wyświetlanie eksperymentów
    for experiment in experiments:
        print(experiment.id, experiment.title,
              experiment.created_at, experiment.type,
              experiment.finished)

    # Pobieranie i wyświetlanie DataPoint
    data_points = session.scalars(select(DataPoint)).all()

    for datapoint in data_points:
        print(datapoint.id, datapoint.real_value,
              datapoint.target_value)

    # Aktualizowanie eksperymentów
    for experiment in experiments:
        experiment.finished = True

    session.commit()

    # Usuwanie eksperymentów
    for experiment in experiments:
        session.delete(experiment)

    # Usuwanie DataPoint
    for datapoint in data_points:
        session.delete(datapoint)

    session.commit()