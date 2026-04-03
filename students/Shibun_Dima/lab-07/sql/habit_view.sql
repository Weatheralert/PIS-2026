CREATE MATERIALIZED VIEW habit_view AS
SELECT 
    h.id,
    h.name,
    h.daily_goal,
    h.progress,
    (CASE WHEN h.progress >= h.daily_goal AND h.daily_goal IS NOT NULL THEN TRUE ELSE FALSE END) AS goal_completed
FROM habit h;

CREATE INDEX idx_habit_view_goal_completed ON habit_view(goal_completed);
CREATE INDEX idx_habit_view_name ON habit_view(name);
