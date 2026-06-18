digraph G {
  graph [rankdir=LR, bgcolor="white", pad="0.35", nodesep="0.7", ranksep="0.8"];
  node [shape=plain, fontname="DejaVu Sans"];
  edge [fontname="DejaVu Sans", fontsize=14, color="#2563eb", arrowsize=0.8];

  User [label=<
    <TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="#bfdbfe">
      <TR><TD BGCOLOR="#dbeafe"><B>User</B></TD></TR>
      <TR><TD ALIGN="LEFT">id: integer</TD></TR>
      <TR><TD ALIGN="LEFT">username: varchar</TD></TR>
      <TR><TD ALIGN="LEFT">password: hash</TD></TR>
    </TABLE>
  >];

  AISettings [label=<
    <TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="#99f6e4">
      <TR><TD BGCOLOR="#ccfbf1"><B>AISettings</B></TD></TR>
      <TR><TD ALIGN="LEFT">id: integer</TD></TR>
      <TR><TD ALIGN="LEFT">name: varchar(100)</TD></TR>
      <TR><TD ALIGN="LEFT">api_key: text</TD></TR>
      <TR><TD ALIGN="LEFT">base_url: varchar(255)</TD></TR>
    </TABLE>
  >];

  GenerationHistory [label=<
    <TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8" COLOR="#c4b5fd">
      <TR><TD BGCOLOR="#ede9fe"><B>GenerationHistory</B></TD></TR>
      <TR><TD ALIGN="LEFT">id: integer</TD></TR>
      <TR><TD ALIGN="LEFT">user_id: foreign key</TD></TR>
      <TR><TD ALIGN="LEFT">created_at: datetime</TD></TR>
      <TR><TD ALIGN="LEFT">lecture_text: text</TD></TR>
      <TR><TD ALIGN="LEFT">model_name: varchar(100)</TD></TR>
      <TR><TD ALIGN="LEFT">question_type: varchar(100)</TD></TR>
      <TR><TD ALIGN="LEFT">xml_result: text</TD></TR>
    </TABLE>
  >];

  User -> GenerationHistory [label="1 : N"];
  AISettings -> GenerationHistory [style=dashed, label="используется при генерации"];
}
