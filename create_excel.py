import xlsxwriter

# Создаем файл Excel
workbook = xlsxwriter.Workbook('InstrumentalWarehouse.xlsx')

# ==================== ЛИСТ 1: Список сотрудников ====================
sheet_employees = workbook.add_worksheet('Список сотрудников')

# Форматы
header_format = workbook.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': 'white', 'align': 'center', 'border': 1})
cell_format = workbook.add_format({'border': 1, 'align': 'left'})

# Заголовки
headers_emp = ['Должность', 'Ф.И.О']
sheet_employees.write_row('A1', headers_emp, header_format)

# Данные сотрудников
employees_data = [
    ['Мастера', 'Петрухно А.В.'],
    ['Токаря', 'Батура И.А.'],
    ['Токаря', 'Гиро Ф.А.'],
    ['Токаря', 'Деткович В.К.'],
    ['Токаря', 'Корнелюк А.М.'],
    ['Токаря', 'Мегель О.А.'],
    ['Токаря', 'Омелюк С.В.'],
    ['Токаря', 'Охремчук А.И.'],
    ['Токаря', 'Середа А.А.'],
    ['Токаря', 'Гук В.П.'],
    ['Токаря', 'Сегенчук А.В'],
    ['Токаря', 'Миронов В.В.'],
    ['ЧПУ', 'Денисович К.П.'],
    ['ЧПУ', 'Пупенок С.Н.'],
    ['ЧПУ', 'Смирнов Г.В.'],
    ['ЧПУ', 'Шиш В.И.'],
    ['ЧПУ', 'Проваторов С.Д.'],
    ['ЧПУ', 'Годуйко Н.С.'],
    ['ЧПУ', 'Ясьменович М.Н.'],
    ['ЧПУ', 'Смотритель Д.А.'],
    ['Фрез.', 'Шило В.С.'],
    ['Фрез.', 'Никонюк Д.А.'],
    ['Фрез. с ЧПУ', 'Левчук А.П.'],
    ['Фрез. с ЧПУ', 'Невертович В.А.'],
    ['Свер.', 'Корнелюк Д.С.'],
    ['Свер.', 'Черняк В.Г.'],
    ['Свер.', 'Сливка И.В.']
]

for row_num, data in enumerate(employees_data, start=1):
    sheet_employees.write_row(row_num, 0, data, cell_format)

# Ширина колонок
sheet_employees.set_column('A:A', 15)
sheet_employees.set_column('B:B', 25)

# ==================== ЛИСТ 2: Справочник (База РИ) ====================
sheet_tools = workbook.add_worksheet('Справочник (База РИ)')

# Заголовки
headers_tools = ['Артикул', 'Наименование', 'Тип', 'Диаметр/Размер,мм', 'Место хранения', 'Минимальный остаток,шт', 'Фото']
sheet_tools.write_row('A1', headers_tools, header_format)

# Пример данных (можно удалить или дополнить)
tools_data = [
    ['SV-001', 'Сверло спиральное 5мм', 'Сверло', 5.0, 'Шкаф 1 - Полка 1', 10, ''],
    ['FR-002', 'Фреза концевая 10мм', 'Фреза', 10.0, 'Шкаф 1 - Полка 2', 5, ''],
    ['RS-003', 'Резец токарный проходной', 'Резец', 0, 'Шкаф 2 - Полка 1', 8, '']
]

for row_num, data in enumerate(tools_data, start=1):
    sheet_tools.write_row(row_num, 0, data, cell_format)

# Ширина колонок
sheet_tools.set_column('A:A', 12)
sheet_tools.set_column('B:B', 30)
sheet_tools.set_column('C:C', 15)
sheet_tools.set_column('D:D', 18)
sheet_tools.set_column('E:E', 20)
sheet_tools.set_column('F:F', 20)
sheet_tools.set_column('G:G', 25)

# Заморозка первой строки
sheet_tools.freeze_panes(1, 0)

# ==================== ЛИСТ 3: Журнал операций ====================
sheet_journal = workbook.add_worksheet('Журнал операций')

# Заголовки
headers_journal = ['Дата и Время', 'Тип операции', 'Артикул', 'Наименование', 'Количество', 'Сотрудник', 'Комментарий']
sheet_journal.write_row('A1', headers_journal, header_format)

# Настройка ширины колонок
sheet_journal.set_column('A:A', 18)
sheet_journal.set_column('B:B', 15)
sheet_journal.set_column('C:C', 12)
sheet_journal.set_column('D:D', 30)
sheet_journal.set_column('E:E', 12)
sheet_journal.set_column('F:F', 25)
sheet_journal.set_column('G:G', 30)

# Заморозка первой строки
sheet_journal.freeze_panes(1, 0)

# Примечание для пользователя
note_cell = workbook.add_format({'italic': True, 'font_color': 'red'})
sheet_journal.write('A2', '* Дата заполняется автоматически при выборе операции (требуется макрос в Excel)', note_cell)
sheet_journal.set_row(1, 30) # Высота строки с примечанием

# Инструкция по настройке выпадающих списков и формул в Excel
instruction_text = (
    "ИНСТРУКЦИЯ ПО НАСТРОЙКЕ В EXCEL:\n\n"
    "1. ТИП ОПЕРАЦИИ (Колонка B):\n"
    "   - Выделите ячейки B2:B1000\n"
    "   - Данные -> Проверка данных -> Список\n"
    "   - Источник: Поступление,Выдача\n\n"
    "2. АРТИКУЛ (Колонка C):\n"
    "   - Выделите ячейки C2:C1000\n"
    "   - Данные -> Проверка данных -> Список\n"
    "   - Источник: =Справочник (База РИ)!$A$2:$A$100\n\n"
    "3. НАИМЕНОВАНИЕ (Колонка D) - АВТОМАТИЧЕСКИ:\n"
    "   - В ячейку D2 вставьте формулу:\n"
    "     =ЕСЛИОШИБКА(ВПР(C2;'Справочник (База РИ)'!$A:$D;2;ЛОЖЬ);\"\")\n"
    "   - Протяните формулу вниз.\n\n"
    "4. СОТРУДНИК (Колонка F):\n"
    "   - Выделите ячейки F2:F1000\n"
    "   - Данные -> Проверка данных -> Список\n"
    "   - Источник: ='Список сотрудников'!$B$2:$B$30\n\n"
    "5. ДАТА И ВРЕМЯ (Колонка A) - АВТОМАТИЧЕСКИ:\n"
    "   - Для полной автоматизации в Excel требуется макрос VBA.\n"
    "   - Нажмите Alt+F11, вставьте код из файла 'auto_date_macro.txt' (будет создан отдельно) или используйте ручное введение."
)

# Создаем лист с инструкцией
sheet_instructions = workbook.add_worksheet('ИНСТРУКЦИЯ')
sheet_instructions.set_column('A:A', 50)
row = 0
for line in instruction_text.split('\n'):
    sheet_instructions.write(row, 0, line, workbook.add_format({'text_wrap': True}))
    row += 1

workbook.close()
print("Файл 'InstrumentalWarehouse.xlsx' успешно создан!")
