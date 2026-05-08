/**
 * ERP System for LLC "AgroPishcheProm"
 * Setup script to create initial structure
 */

function setupERPSystem() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  
  // 1. Create "DB_Details" (База деталей)
  let sheet = getOrCreateSheet(ss, "DB_Details");
  setHeaders(sheet, [
    "ID Детали", "Наименование", "Чертеж №", "Материал", 
    "Заготовка (кг)", "Готовая деталь (кг)", "Маршрут (Операции)", 
    "Норма времени (ч)", "Статус МК", "Дата обновления"
  ]);
  // Добавляем колонку для кнопки (визуально)
  sheet.getRange(1, 11).setValue("Действие");
  sheet.getRange(1, 11).setFontWeight("bold");
  sheet.getRange(1, 11).setBackground("#ffff00");

  // 2. Create "Plan_Month" (План изделий на месяц)
  sheet = getOrCreateSheet(ss, "Plan_Month");
  setHeaders(sheet, [
    "Дата начала", "Дата окончания", "Изделие", "Количество", 
    "Приоритет", "Статус", "Комментарий"
  ]);

  // 3. Create "Task_Turning" (Сменное задание - Токарный участок)
  sheet = getOrCreateSheet(ss, "Task_Turning");
  setHeaders(sheet, [
    "Дата смены", "№ Заказа", "Деталь (Наименование)", "Чертеж №", 
    "Кол-во к изготовлению", "Материал", "Операция", "Норма времени (итого)", 
    "Факт выполнения", "Мастер", "Статус"
  ]);
  // Настройка форматирования для задания
  sheet.setFrozenRows(1);
  sheet.setColumnWidth(1, 100); // Дата
  sheet.setColumnWidth(3, 200); // Деталь

  // 4. Create "Route_Cards_Template" (Шаблон для генерации)
  sheet = getOrCreateSheet(ss, "Route_Cards_Generated");
  setHeaders(sheet, [
    "Дата генерации", "ID Детали", "Наименование", "Чертеж №", 
    "Маршрутная карта (Текст операций)", "Ответственный конструктор"
  ]);
  sheet.setFrozenRows(1);

  // 5. Create "Import_Log" (Журнал импорта)
  sheet = getOrCreateSheet(ss, "Import_Log");
  setHeaders(sheet, [
    "Дата импорта", "Источник (Имя файла)", "Кол-во строк", "Статус", "Ошибки"
  ]);

  SpreadsheetApp.getUi().alert("Система успешно инициализирована!\nСозданы листы: DB_Details, Plan_Month, Task_Turning, Route_Cards_Generated.\nТеперь можно загружать данные.");
}

// Вспомогательная функция создания листа
function getOrCreateSheet(ss, name) {
  let sheet = ss.getSheetByName(name);
  if (!sheet) {
    sheet = ss.insertSheet(name);
  } else {
    // Очистка если лист уже есть (для повторного запуска)
    sheet.clearContents();
    sheet.clearFormats();
  }
  return sheet;
}

// Вспомогательная функция заголовков
function setHeaders(sheet, headers) {
  sheet.getRange(1, 1, 1, headers.length).setValues([headers]);
  sheet.getRange(1, 1, 1, headers.length).setFontWeight("bold").setBackground("#4a86e8").setFontColor("white");
  sheet.setFrozenRows(1);
}

/**
 * Функция для импорта данных из Excel (CSV) отчета конструктора.
 * Предполагается, что пользователь загрузил файл в Google Диск или скопировал данные.
 * Для упрощения сделаем импорт через буфер обмена или выбор файла (упрощенно - вставка данных).
 * В реальном проекте тут будет парсер Excel файла.
 */
function importDesignerReport() {
  const ui = SpreadsheetApp.getUi();
  const response = ui.prompt("Импорт отчета конструктора", "Вставьте данные из Excel (Ctrl+C -> Ctrl+V в первое поле) или введите имя файла если он уже в папке проекта:", ui.ButtonSet.OK_CANCEL);
  
  if (response.getSelectedButton() == ui.Button.OK) {
    // Логика обработки данных (здесь нужна доработка под конкретный формат XLS)
    // Пока заглушка для демонстрации
    ui.alert("Функция импорта готова к подключению парсера XLS. \nДля теста данные можно внести вручную в лист 'DB_Details'.");
  }
}

/**
 * Генерация сменного задания для токарного участка
 */
function generateTurningTask() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const planSheet = ss.getSheetByName("Plan_Month");
  const dbSheet = ss.getSheetByName("DB_Details");
  const taskSheet = ss.getSheetByName("Task_Turning");
  
  // Очищаем старое задание
  taskSheet.getRange(2, 1, taskSheet.getLastRow(), taskSheet.getLastColumn()).clearContent();
  
  const planData = planSheet.getDataRange().getValues();
  const dbData = dbSheet.getDataRange().getValues();
  
  // Создаем карту деталей для быстрого поиска: Key = Name, Value = Row Data
  const detailsMap = {};
  for (let i = 1; i < dbData.length; i++) {
    const name = dbData[i][1]; // Наименование
    if (name) detailsMap[name] = dbData[i];
  }
  
  let newRow = 2;
  
  // Проходим по плану
  for (let i = 1; i < planData.length; i++) {
    const startDate = planData[i][0];
    const item_name = planData[i][2];
    const qty = planData[i][3];
    
    if (!startDate || !item_name) continue;
    
    // Ищем детали изделия в базе (упрощенно: считаем что имя изделия совпадает с группой деталей или нужно мапить)
    // В реальности тут связь Изделие -> Спецификация -> Детали.
    // Для примера: ищем детали, содержащие имя изделия в названии или просто берем все токарные.
    
    // Фильтруем базу на наличие токарных операций (предполагаем, что в маршруте есть слово "Токарная")
    for (const key in detailsMap) {
      const detail = detailsMap[key];
      const route = detail[6] || ""; // Колонка Маршрут
      
      // Простая логика: если деталь относится к изделию (тут нужна более сложная логика связей)
      // Для демо: берем все детали с токарной операцией
      if (route.includes("Токарная") || route.includes("Точить")) {
         const ops = route.split(";");
         for (let op of ops) {
           if (op.trim().includes("Токарная")) {
             const timeNorm = detail[7] || 0;
             const totalQty = qty; // Условно 1 деталь на 1 изделие, иначе нужен коэффициент
             
             taskSheet.getRange(newRow, 1).setValue(startDate);
             taskSheet.getRange(newRow, 3).setValue(detail[1]); // Наименование
             taskSheet.getRange(newRow, 4).setValue(detail[2]); // Чертеж
             taskSheet.getRange(newRow, 5).setValue(totalQty);
             taskSheet.getRange(newRow, 6).setValue(detail[3]); // Материал
             taskSheet.getRange(newRow, 7).setValue(op.trim());
             taskSheet.getRange(newRow, 8).setValue(timeNorm * totalQty);
             taskSheet.getRange(newRow, 11).setValue("В плане");
             
             newRow++;
           }
         }
      }
    }
  }
  
  SpreadsheetApp.getUi().alert(`Сменное задание сформировано! Строк создано: ${newRow - 2}`);
}

/**
 * Формирование маршрутной карты для конкретной строки
 * Вызывается через кнопку или меню
 */
function createRouteCardForSelectedRow() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("DB_Details");
  const row = sheet.getActiveCell().getRow();
  
  if (row <= 1) {
    SpreadsheetApp.getUi().alert("Выберите строку с деталью (не заголовок)!");
    return;
  }
  
  const data = sheet.getRange(row, 1, 1, 10).getValues()[0];
  const id = data[0];
  const name = data[1];
  const drawing = data[2];
  const route = data[6];
  
  if (!name) {
    SpreadsheetApp.getUi().alert("В выбранной строке нет данных!");
    return;
  }
  
  // Запись в лист генерации
  const targetSheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Route_Cards_Generated");
  const newRow = targetSheet.getLastRow() + 1;
  
  targetSheet.getRange(newRow, 1).setValue(new Date());
  targetSheet.getRange(newRow, 2).setValue(id);
  targetSheet.getRange(newRow, 3).setValue(name);
  targetSheet.getRange(newRow, 4).setValue(drawing);
  targetSheet.getRange(newRow, 5).setValue(route);
  targetSheet.getRange(newRow, 6).setValue("Конструктор ОК");
  
  SpreadsheetApp.getUi().alert(`Маршрутная карта для "${name}" сформирована на листе Route_Cards_Generated!`);
}

function onOpen() {
  const ui = SpreadsheetApp.getUi();
  ui.createMenu('🛠 Техконтроль')
      .addItem('📥 Импорт отчета конструктора', 'importDesignerReport')
      .addSeparator()
      .addItem('📋 Сформировать задание (Токарка)', 'generateTurningTask')
      .addItem('🗺 Создать МК для выбранной детали', 'createRouteCardForSelectedRow')
      .addToUi();
}
