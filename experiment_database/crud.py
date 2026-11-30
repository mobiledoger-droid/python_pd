from sqlalchemy.orm import Session
from database import engine
from datetime import datetime
from models import Experiment, DataPoint
import random
from sqlalchemy import select

with Session(engine) as session:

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

    for experiment in [experiment1, experiment2]:
        for i in range(10):
            data_point = DataPoint(
                real_value=random.random(),
                target_value=random.random(),
                experiment=experiment,
            )
            session.add(data_point)

    session.commit()

    experiments = session.scalars(select(Experiment)).all()

    for experiment in experiments:
        print(experiment.id, experiment.title)

        for datapoint in experiment.data_points:
            print(datapoint.id,
                  datapoint.real_value,
                  datapoint.target_value)