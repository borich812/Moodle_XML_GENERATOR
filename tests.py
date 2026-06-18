digraph G {
  graph [rankdir=TB, bgcolor="white", pad="0.35", nodesep="0.45", ranksep="0.6"];
  node [shape=rect, style="rounded,filled", fontname="DejaVu Sans", fontsize=18, margin="0.16,0.12", color="#bfdbfe", fillcolor="#ffffff", fontcolor="#0f172a"];
  edge [fontname="DejaVu Sans", fontsize=14, color="#2563eb", arrowsize=0.8];

  start [label="1. Открыть сайт", fillcolor="#dbeafe"];
  text [label="2. Вставить текст лекции"];
  params [label="3. Выбрать количество, сложность, тип вопроса и модель"];
  validate [label="4. Проверка формы", fillcolor="#ecfdf5"];
  gen [label="5. Генерация Moodle XML", fillcolor="#fef3c7"];
  preview [label="6. Предпросмотр результата", fillcolor="#f8fafc"];
  download [label="7. Скачать moodle_questions.xml", fillcolor="#dcfce7"];
  moodle [label="8. Импортировать в банк вопросов Moodle", fillcolor="#ffedd5"];
  history [label="9. Сохранение в истории генераций", fillcolor="#f5f3ff"];

  start -> text -> params -> validate -> gen -> preview -> download -> moodle;
  gen -> history [label="если пользователь авторизован"];
}
