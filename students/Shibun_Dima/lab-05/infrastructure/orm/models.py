from sqlalchemy import Column, String, Integer, DateTime, ForeignKey # type: ignore
from sqlalchemy.orm import declarative_base, relationship # type: ignore

Base = declarative_base()

class HabitModel(Base):
    __tablename__ = "habits"

    id = Column(String, primary_key=True)

    daily_goal = relationship("DailyGoalModel", uselist=False, back_populates="habit")
    water_entries = relationship("WaterEntryModel", back_populates="habit")


class DailyGoalModel(Base):
    __tablename__ = "daily_goals"

    habit_id = Column(String, ForeignKey("habits.id"), primary_key=True)
    goal_ml = Column(Integer, nullable=False)

    habit = relationship("HabitModel", back_populates="daily_goal")


class WaterEntryModel(Base):
    __tablename__ = "water_entries"

    id = Column(String, primary_key=True)
    habit_id = Column(String, ForeignKey("habits.id"))
    volume_ml = Column(Integer, nullable=False)
    timestamp = Column(DateTime, nullable=False)

    habit = relationship("HabitModel", back_populates="water_entries")
