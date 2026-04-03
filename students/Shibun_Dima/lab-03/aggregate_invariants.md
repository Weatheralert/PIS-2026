### Инварианты агрегата Habit

| **Инвариант** | **Проверка** | **Где выполняется** | **Исключение** |
|---------------|--------------|----------------------|-----------------|
| Нельзя логировать воду без установленной дневной цели | `if self._daily_goal is None:` | `Habit.log_water()` | `DomainException("Cannot log water without a daily goal")` |
| Объём воды должен быть > 0 | `if entry.volume_ml <= 0:` | `Habit.log_water()` и `WaterEntry.__init__()` | `DomainException("Water volume must be > 0")` |
| Объём воды за один приём ≤ 2000 мл | проверка в VO `WaterVolume` | `WaterVolume.__init__()` | `DomainException("Single water entry cannot exceed 2000 ml")` |
| Время записи не может быть в будущем | `if timestamp > now:` | `Timestamp.__init__()` или `WaterEntry.__init__()` | `DomainException("Timestamp cannot be in the future")` |
| Цель должна быть в диапазоне 200–5000 мл | `if value < MIN or value > MAX:` | `GoalValue.__init__()` | `DomainException("Invalid goal value")` |
| Нельзя обновить цель на недопустимое значение | проверка в `update_goal()` | `DailyGoal.update_goal()` | `DomainException("Invalid goal value")` |
| Агрегат должен обеспечивать консистентность записей | проверка всех VO перед добавлением | `Habit.log_water()` | `DomainException("Invalid water entry")` |
| Дневная цель считается достигнутой только если сумма ≥ goal | `sum(entries) >= goal` | `Habit.is_goal_reached()` | — |
| Нельзя добавить запись, если она нарушает инварианты VO | проверка через конструкторы VO | `Habit.log_water()` | `DomainException` |
| Habit не может иметь пустой ID | проверка при создании | `Habit.__init__()` | `DomainException("Habit ID cannot be null")` |


