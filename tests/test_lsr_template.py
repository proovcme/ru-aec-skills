import importlib.util
from pathlib import Path

import pytest
from openpyxl import load_workbook


PATH = Path(__file__).parents[1] / "prepare-local-cost-estimate" / "scripts" / "build_lsr_template.py"
SPEC = importlib.util.spec_from_file_location("build_lsr_template", PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.mark.parametrize("source", ["built", "packaged"])
def test_template_contains_full_rim_shell(tmp_path, source):
    template = PATH.parents[1] / "assets" / "lsr-rim-template.xlsx"
    if source == "built":
        template = tmp_path / template.name
        MODULE.build(template)

    workbook = load_workbook(template, data_only=False)
    try:
        sheet = workbook["ЛСР РИМ"]
        assert sheet.max_column == 12
        assert sheet.freeze_panes is None
        assert sheet["A5"].value.startswith("Реквизиты приказа Минстроя России")
        assert sheet["A68"].value == "ИТОГИ ПО СМЕТЕ"
        assert sheet["A82"].value == "ВСЕГО ПО СМЕТЕ"

        audit = workbook["Обоснования ЛСР"]
        assert tuple(cell.value for cell in audit[1]) == (
            "LSR-ID",
            "ВОР-ID",
            "Раздел / зона",
            "Код нормы / ресурса",
            "Редакция / GUID",
            "Ед. нормы",
            "Объём ВОР",
            "Объём нормы",
            "Коэффициент и пункт",
            "Источник цены",
            "Субъект / зона / период",
            "Строка ЛСР",
            "Доказательство применимости",
            "Статус применимости нормы",
            "Матрица сопоставления",
            "Границы учтённых работ",
            "Статус расчёта",
            "Ответ / уточнение пользователя",
            "Решение после ответа",
            "price_kind",
            "price_base",
            "index",
            "Группа однородных ресурсов",
            "resolved_price",
            "zone_id",
            "period_id",
            "dataset / source row",
            "provenance",
        )
    finally:
        workbook.close()
