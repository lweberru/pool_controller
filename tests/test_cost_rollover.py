"""Calendar regression tests using the coordinator methods without a HA install."""

import ast
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
import unittest
from zoneinfo import ZoneInfo


def load_update():
    source = Path(__file__).parents[1] / "custom_components/pool_controller/coordinator.py"
    tree = ast.parse(source.read_text())
    method = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)
                  and n.name == "_update_derived_energy_from_daily")
    ns = {"datetime": datetime, "dt_util": SimpleNamespace(
        as_local=lambda t: t.astimezone(ZoneInfo("Europe/Berlin")))}
    exec(compile(ast.Module([method], []), str(source), "exec"), ns)
    return ns[method.name]


update = load_update()


class CostRolloverTest(unittest.TestCase):
    def test_calendar_boundaries(self):
        for prefix in ("cost", "cost_net", "grid"):
            obj = SimpleNamespace()
            for timestamp, daily, month, year in [
                ("2026-10-30T22:59Z", 5, 5, 5),
                ("2026-10-30T23:00Z", 0, 5, 5),
                ("2026-10-31T22:59Z", 3, 8, 8),
                ("2026-10-31T23:00Z", 0, 0, 8),
                ("2026-11-01T04:00Z", 2, 2, 10),
                ("2026-12-31T22:59Z", 4, 4, 14),
                ("2026-12-31T23:00Z", 1, 1, 1),
                ("2027-01-02T00:00Z", 2, 3, 3),
                ("2028-01-02T00:00Z", 3, 3, 3),
            ]:
                with self.subTest(prefix=prefix, timestamp=timestamp):
                    now = datetime.fromisoformat(timestamp)
                    self.assertEqual(update(obj, prefix, daily, now), (month, year, True))
                    self.assertEqual(update(obj, prefix, daily, now), (month, year, False))
                    self.assertEqual(update(obj, prefix, None, now), (None, None, False))

    def test_restore_summer_midnight(self):
        obj = SimpleNamespace(_derived_cost_daily_last_date="2026-05-31",
                              _derived_cost_daily_last_value=2.25,
                              _derived_cost_month_total=15, _derived_cost_year_total=70,
                              _derived_cost_month_id="2026-05", _derived_cost_year_id="2026")
        self.assertEqual(update(obj, "cost", 0.5, datetime.fromisoformat("2026-05-31T22:00Z")),
                         (0.5, 72.75, True))
