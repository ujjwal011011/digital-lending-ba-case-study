-- One row per stage. A NULL on the terminal stage means no next stage.
CREATE VIEW funnel AS
WITH steps AS (
  SELECT step, stage, entrants, LEAD(entrants) OVER (ORDER BY step) AS advanced
  FROM stages
)
SELECT step, stage, entrants, advanced, entrants - advanced AS lost,
       ROUND(100.0 * (entrants - advanced) / entrants, 2) AS stage_loss_pct
FROM steps;

-- These populations are nested. Each denominator belongs to its own population.
CREATE VIEW outcome_mix AS
SELECT population, outcome, cases,
       ROUND(100.0 * cases / SUM(cases) OVER (PARTITION BY population), 2) AS share_pct,
       ROUND(100.0 * SUM(cases) OVER (
         PARTITION BY population ORDER BY cases DESC, outcome
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) / SUM(cases) OVER (PARTITION BY population), 2) AS cumulative_pct
FROM outcomes;

CREATE VIEW segment_risk AS
SELECT segment, loans, dpd60,
       ROUND(100.0 * dpd60 / loans, 2) AS six_month_60plus_pct
FROM segments
UNION ALL
SELECT 'All new loans', SUM(loans), SUM(dpd60),
       ROUND(100.0 * SUM(dpd60) / SUM(loans), 2)
FROM segments;
