from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

# Создаем книгу
wb = Workbook()
wb.title = "Агропищепром - Управление изготовлением"

# Стили
header_font = Font(bold=True, size=11, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
cell_alignment = Alignment(horizontal="left", vertical="center")
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

def apply_header_style(ws, row, start_col=1, end_col=None):
    if end_col is None:
        end_col = ws.max_column
    for col in range(start_col, end_col + 1):
        cell = ws.cell(row=row, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = border

def apply_cell_style(ws, start_row, end_row, start_col=1, end_col=None):
    if end_col is None:
        end_col = ws.max_column
    for row in range(start_row, end_row + 1):
        for col in range(start_col, end_col + 1):
            cell = ws.cell(row=row, column=col)
            cell.border = border
            cell.alignment = cell_alignment

# ЛИСТ 1: РЕЕСТР КД
ws_kd = wb.active
ws_kd.title = "Реестр КД"

kd_headers = [
    "№ п/п", "Дата внесения", "Номер КД", "Наименование изделия", "Шифр изделия",
    "Кто выдал КД (ФИО)", "Подразделение", "Дата выдачи КД", "Статус КД", "Примечание"
]

for col, header in enumerate(kd_headers, 1):
    ws_kd.cell(row=1, column=col, value=header)

apply_header_style(ws_kd, 1, 1, len(kd_headers))
apply_cell_style(ws_kd, 2, 100, 1, len(kd_headers))

ws_kd.column_dimensions['A'].width = 5
ws_kd.column_dimensions['B'].width = 12
ws_kd.column_dimensions['C'].width = 15
ws_kd.column_dimensions['D'].width = 25
ws_kd.column_dimensions['E'].width = 15
ws_kd.column_dimensions['F'].width = 25
ws_kd.column_dimensions['G'].width = 20
ws_kd.column_dimensions['H'].width = 12
ws_kd.column_dimensions['I'].width = 15
ws_kd.column_dimensions['J'].width = 20

status_dv = DataValidation(type="list", formula1='"В работе;На согласовании;Утверждено;Архив"', allow_blank=True)
ws_kd.add_data_validation(status_dv)
status_dv.add("I2:I100")

# ЛИСТ 2: УЗЛЫ И ДЕТАЛИ
ws_ud = wb.create_sheet(title="Узлы и детали")

ud_headers = [
    "№ п/п", "Номер КД (из Реестра)", "Наименование изделия", "Обозначение узла/детали",
    "Наименование узла/детали", "Тип узла/детали", "Количество на изделие", "Ед. изм.",
    "Маршрут обработки", "Участок назначения", "Норма времени (нормо-час)", "Материал",
    "Заготовка", "Ответственный исполнитель", "Статус изготовления", "Примечание"
]

for col, header in enumerate(ud_headers, 1):
    ws_ud.cell(row=1, column=col, value=header)

apply_header_style(ws_ud, 1, 1, len(ud_headers))
apply_cell_style(ws_ud, 2, 100, 1, len(ud_headers))

ws_ud.column_dimensions['A'].width = 5
ws_ud.column_dimensions['B'].width = 18
ws_ud.column_dimensions['C'].width = 25
ws_ud.column_dimensions['D'].width = 20
ws_ud.column_dimensions['E'].width = 30
ws_ud.column_dimensions['F'].width = 15
ws_ud.column_dimensions['G'].width = 10
ws_ud.column_dimensions['H'].width = 8
ws_ud.column_dimensions['I'].width = 20
ws_ud.column_dimensions['J'].width = 18
ws_ud.column_dimensions['K'].width = 12
ws_ud.column_dimensions['L'].width = 20
ws_ud.column_dimensions['M'].width = 15
ws_ud.column_dimensions['N'].width = 20
ws_ud.column_dimensions['O'].width = 15
ws_ud.column_dimensions['P'].width = 20

type_dv = DataValidation(type="list", formula1='"Узел;Деталь;Покупное изделие;Стандартное изделие"', allow_blank=True)
ws_ud.add_data_validation(type_dv)
type_dv.add("F2:F100")

route_dv = DataValidation(type="list", formula1='"Заготовка;Мехобработка;Сборка;Сварка;Покраска;Комплектация"', allow_blank=True)
ws_ud.add_data_validation(route_dv)
route_dv.add("I2:I100")

status_mfg_dv = DataValidation(type="list", formula1='"Не начато;В работе;Готово;Брак;На контроле"', allow_blank=True)
ws_ud.add_data_validation(status_mfg_dv)
status_mfg_dv.add("O2:O100")

# ЛИСТ 3: СМЕННЫЕ ЗАДАНИЯ - ЗАГОТОВКА
ws_zag = wb.create_sheet(title="Сменное задание_Заготовка")

zag_headers = [
    "№ п/п", "Дата смены", "Смена", "Номер КД", "Наименование изделия", "Обозначение детали",
    "Наименование детали", "Маршрут", "Операция", "Количество план", "Количество факт",
    "Норма времени на ед.", "Общее время (нормо-час)", "Исполнитель (ФИО)", "Фактическое время",
    "% выполнения", "Примечание"
]

for col, header in enumerate(zag_headers, 1):
    ws_zag.cell(row=1, column=col, value=header)

apply_header_style(ws_zag, 1, 1, len(zag_headers))
apply_cell_style(ws_zag, 2, 100, 1, len(zag_headers))

ws_zag.column_dimensions['A'].width = 5
ws_zag.column_dimensions['B'].width = 12
ws_zag.column_dimensions['C'].width = 8
ws_zag.column_dimensions['D'].width = 18
ws_zag.column_dimensions['E'].width = 25
ws_zag.column_dimensions['F'].width = 20
ws_zag.column_dimensions['G'].width = 30
ws_zag.column_dimensions['H'].width = 15
ws_zag.column_dimensions['I'].width = 20
ws_zag.column_dimensions['J'].width = 10
ws_zag.column_dimensions['K'].width = 10
ws_zag.column_dimensions['L'].width = 12
ws_zag.column_dimensions['M'].width = 12
ws_zag.column_dimensions['N'].width = 25
ws_zag.column_dimensions['O'].width = 12
ws_zag.column_dimensions['P'].width = 12
ws_zag.column_dimensions['Q'].width = 20

shift_dv = DataValidation(type="list", formula1='"1;2;3"', allow_blank=True)
ws_zag.add_data_validation(shift_dv)
shift_dv.add("C2:C100")

# ЛИСТ 4: СМЕННЫЕ ЗАДАНИЯ - МЕХАОБРАБОТКА
ws_meh = wb.create_sheet(title="Сменное задание_Мехобработка")

meh_headers = [
    "№ п/п", "Дата смены", "Смена", "Номер КД", "Наименование изделия", "Обозначение детали",
    "Наименование детали", "Маршрут", "Операция", "Станок/Участок", "Количество план",
    "Количество факт", "Норма времени на ед.", "Общее время (нормо-час)", "Исполнитель (ФИО)",
    "Фактическое время", "% выполнения", "Примечание"
]

for col, header in enumerate(meh_headers, 1):
    ws_meh.cell(row=1, column=col, value=header)

apply_header_style(ws_meh, 1, 1, len(meh_headers))
apply_cell_style(ws_meh, 2, 100, 1, len(meh_headers))

ws_meh.column_dimensions['A'].width = 5
ws_meh.column_dimensions['B'].width = 12
ws_meh.column_dimensions['C'].width = 8
ws_meh.column_dimensions['D'].width = 18
ws_meh.column_dimensions['E'].width = 25
ws_meh.column_dimensions['F'].width = 20
ws_meh.column_dimensions['G'].width = 30
ws_meh.column_dimensions['H'].width = 15
ws_meh.column_dimensions['I'].width = 20
ws_meh.column_dimensions['J'].width = 18
ws_meh.column_dimensions['K'].width = 10
ws_meh.column_dimensions['L'].width = 10
ws_meh.column_dimensions['M'].width = 12
ws_meh.column_dimensions['N'].width = 12
ws_meh.column_dimensions['O'].width = 25
ws_meh.column_dimensions['P'].width = 12
ws_meh.column_dimensions['Q'].width = 12
ws_meh.column_dimensions['R'].width = 20

shift_dv2 = DataValidation(type="list", formula1='"1;2;3"', allow_blank=True)
ws_meh.add_data_validation(shift_dv2)
shift_dv2.add("C2:C100")

# ЛИСТ 5: ПЛАН НА МЕСЯЦ
ws_plan = wb.create_sheet(title="План на месяц")

plan_headers = [
    "№ п/п", "Месяц", "Год", "Номер КД", "Наименование изделия", "План выпуска (шт)",
    "Узлов всего", "Деталей всего", "Заготовка план (нормо-час)", "Мехобработка план (нормо-час)",
    "Сборка план (нормо-час)", "Итого нормо-час", "Дата начала", "Дата окончания",
    "Ответственный", "Статус выполнения", "Примечание"
]

for col, header in enumerate(plan_headers, 1):
    ws_plan.cell(row=1, column=col, value=header)

apply_header_style(ws_plan, 1, 1, len(plan_headers))
apply_cell_style(ws_plan, 2, 100, 1, len(plan_headers))

ws_plan.column_dimensions['A'].width = 5
ws_plan.column_dimensions['B'].width = 12
ws_plan.column_dimensions['C'].width = 6
ws_plan.column_dimensions['D'].width = 18
ws_plan.column_dimensions['E'].width = 30
ws_plan.column_dimensions['F'].width = 12
ws_plan.column_dimensions['G'].width = 12
ws_plan.column_dimensions['H'].width = 12
ws_plan.column_dimensions['I'].width = 15
ws_plan.column_dimensions['J'].width = 15
ws_plan.column_dimensions['K'].width = 15
ws_plan.column_dimensions['L'].width = 15
ws_plan.column_dimensions['M'].width = 12
ws_plan.column_dimensions['N'].width = 12
ws_plan.column_dimensions['O'].width = 20
ws_plan.column_dimensions['P'].width = 15
ws_plan.column_dimensions['Q'].width = 20

month_dv = DataValidation(type="list", formula1='"Январь;Февраль;Март;Апрель;Май;Июнь;Июль;Август;Сентябрь;Октябрь;Ноябрь;Декабрь"', allow_blank=True)
ws_plan.add_data_validation(month_dv)
month_dv.add("B2:B100")

status_plan_dv = DataValidation(type="list", formula1='"В плане;В работе;Выполнено;Отложено"', allow_blank=True)
ws_plan.add_data_validation(status_plan_dv)
status_plan_dv.add("P2:P100")

# ЛИСТ 6: СВОДНАЯ ТАБЛИЦА
ws_svod = wb.create_sheet(title="Сводная таблица")

svod_headers = [
    "№ п/п", "Дата формирования", "Номер КД", "Наименование изделия", "Обозначение узла/детали",
    "Наименование узла/детали", "Участок", "Операция", "План количество", "Факт количество",
    "Норма времени", "Факт время", "% выполнения", "Статус", "Смена", "Дата смены",
    "Исполнитель", "Примечание"
]

for col, header in enumerate(svod_headers, 1):
    ws_svod.cell(row=1, column=col, value=header)

apply_header_style(ws_svod, 1, 1, len(svod_headers))
apply_cell_style(ws_svod, 2, 100, 1, len(svod_headers))

ws_svod.column_dimensions['A'].width = 5
ws_svod.column_dimensions['B'].width = 12
ws_svod.column_dimensions['C'].width = 18
ws_svod.column_dimensions['D'].width = 25
ws_svod.column_dimensions['E'].width = 20
ws_svod.column_dimensions['F'].width = 30
ws_svod.column_dimensions['G'].width = 18
ws_svod.column_dimensions['H'].width = 20
ws_svod.column_dimensions['I'].width = 10
ws_svod.column_dimensions['J'].width = 10
ws_svod.column_dimensions['K'].width = 12
ws_svod.column_dimensions['L'].width = 12
ws_svod.column_dimensions['M'].width = 12
ws_svod.column_dimensions['N'].width = 15
ws_svod.column_dimensions['O'].width = 8
ws_svod.column_dimensions['P'].width = 12
ws_svod.column_dimensions['Q'].width = 20
ws_svod.column_dimensions['R'].width = 20

# ЛИСТ 7: СПРАВОЧНИКИ
ws_ref = wb.create_sheet(title="Справочники")

ws_ref.cell(row=1, column=1, value="Маршруты обработки:")
ws_ref.cell(row=2, column=1, value="Заготовка")
ws_ref.cell(row=3, column=1, value="Мехобработка")
ws_ref.cell(row=4, column=1, value="Сборка")
ws_ref.cell(row=5, column=1, value="Сварка")
ws_ref.cell(row=6, column=1, value="Покраска")
ws_ref.cell(row=7, column=1, value="Комплектация")

ws_ref.cell(row=1, column=3, value="Операции заготовки:")
ws_ref.cell(row=2, column=3, value="Резка")
ws_ref.cell(row=3, column=3, value="Штамповка")
ws_ref.cell(row=4, column=3, value="Гибка")
ws_ref.cell(row=5, column=3, value="Лазерная резка")
ws_ref.cell(row=6, column=3, value="Плазменная резка")

ws_ref.cell(row=1, column=5, value="Операции мехобработки:")
ws_ref.cell(row=2, column=5, value="Токарная")
ws_ref.cell(row=3, column=5, value="Фрезерная")
ws_ref.cell(row=4, column=5, value="Сверлильная")
ws_ref.cell(row=5, column=5, value="Шлифовальная")
ws_ref.cell(row=6, column=5, value="Зуборезная")
ws_ref.cell(row=7, column=5, value="Расточная")

ws_ref.cell(row=1, column=7, value="Статусы КД:")
ws_ref.cell(row=2, column=7, value="В работе")
ws_ref.cell(row=3, column=7, value="На согласовании")
ws_ref.cell(row=4, column=7, value="Утверждено")
ws_ref.cell(row=5, column=7, value="Архив")

ws_ref.cell(row=1, column=9, value="Статусы изготовления:")
ws_ref.cell(row=2, column=9, value="Не начато")
ws_ref.cell(row=3, column=9, value="В работе")
ws_ref.cell(row=4, column=9, value="Готово")
ws_ref.cell(row=5, column=9, value="Брак")
ws_ref.cell(row=6, column=9, value="На контроле")

ws_ref.cell(row=10, column=1, value="=== Система управления изготовлением ===")
ws_ref.cell(row=11, column=1, value="Компания: Агропищепром")
ws_ref.cell(row=12, column=1, value="Версия: 1.0")

apply_header_style(ws_ref, 1, 1, 1)
apply_header_style(ws_ref, 1, 3, 3)
apply_header_style(ws_ref, 1, 5, 5)
apply_header_style(ws_ref, 1, 7, 7)
apply_header_style(ws_ref, 1, 9, 9)

# Сохраняем файл
output_path = "/workspace/Агропищепром_Управление_изготовлением.xlsx"
wb.save(output_path)

print(f"Файл успешно создан: {output_path}")
print("\nСтруктура файла:")
print("1. Реестр КД - регистрация входящей конструкторской документации")
print("2. Узлы и детали - спецификация изделий с маршрутами")
print("3. Сменное задание_Заготовка - задания для заготовительного участка")
print("4. Сменное задание_Мехобработка - задания для механоучастка")
print("5. План на месяц - месячное планирование производства")
print("6. Сводная таблица - консолидация данных для отчетности")
print("7. Справочники - справочные данные (маршруты, операции, статусы)")
