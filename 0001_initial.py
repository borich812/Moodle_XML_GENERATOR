digraph G {
  graph [rankdir=LR, bgcolor="white", pad="0.35", nodesep="0.55", ranksep="0.75"];
  node [shape=rect, style="rounded,filled", fontname="DejaVu Sans", fontsize=18, margin="0.18,0.14", color="#bfdbfe", fillcolor="#eff6ff", fontcolor="#0f172a"];
  edge [fontname="DejaVu Sans", fontsize=14, color="#2563eb", fontcolor="#334155", arrowsize=0.8];

  user [label="Пользователь\nпреподаватель / разработчик курса", fillcolor="#dbeafe", color="#93c5fd"];
  browser [label="Frontend\nHTML · CSS · JavaScript\nDjango Templates", fillcolor="#ffffff", color="#cbd5e1"];
  django [label="Django backend\nвалидация · prompt · views", fillcolor="#ecfdf5", color="#99f6e4"];
  llm [label="OpenAI-compatible API\nLLM-генерация", fillcolor="#fef3c7", color="#fcd34d"];
  demo [label="Демо-генератор\nесли API-ключ не задан", fillcolor="#f8fafc", color="#cbd5e1"];
  db [label="База данных\nUser · AISettings · GenerationHistory", fillcolor="#f5f3ff", color="#c4b5fd"];
  xml [label="Moodle XML\nпредпросмотр · скачивание", fillcolor="#dcfce7", color="#86efac"];
  moodle [label="Moodle\nбанк вопросов", fillcolor="#ffedd5", color="#fdba74"];

  user -> browser [label="вводит текст и параметры"];
  browser -> django [label="POST-запрос"];
  django -> llm [label="prompt", style=dashed];
  django -> demo [label="fallback", style=dashed];
  llm -> django [label="XML"];
  demo -> django [label="XML"];
  django -> db [label="сохраняет историю"];
  django -> browser [label="результат"];
  browser -> xml [label="просмотр / скачать"];
  xml -> moodle [label="импорт файла"];
}
