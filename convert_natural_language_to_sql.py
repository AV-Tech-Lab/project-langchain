import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_core.prompts import PromptTemplate
from langchain.messages import HumanMessage

# -----------------------------
# 1. Environment Configuration
# -----------------------------
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

DB_URI = "postgresql+psycopg2://user:password@localhost:5432/salesdb"

# -----------------------------
# 2. Initialize Database (READ-ONLY)
# -----------------------------
db = SQLDatabase.from_uri(
    DB_URI,
    include_tables=["sales"],   # limit exposure
    sample_rows_in_table_info=2
)

# -----------------------------
# 3. Initialize LLM
# -----------------------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# -----------------------------
# 4. Guardrail Prompt (READ-ONLY)
# -----------------------------
SQL_AGENT_PREFIX = """
You are a SQL expert.

CRITICAL RULES:
- You MUST generate READ-ONLY SQL queries only.
- ONLY use SELECT statements.
- DO NOT use INSERT, UPDATE, DELETE, DROP, ALTER, or TRUNCATE.
- If the question cannot be answered using a SELECT query, respond with:
  "This question cannot be answered with a read-only query."

Use the database schema provided.
"""

# -----------------------------
# 5. Create SQL Agent
# -----------------------------
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

sql_agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    prefix=SQL_AGENT_PREFIX,
    verbose=True
)

# -----------------------------
# 6. User Natural Language Query
# -----------------------------
question = "Show me last month's revenue by region"

# -----------------------------
# 7. Run SQL Agent (NL → SQL → Execute)
# -----------------------------
sql_result = sql_agent.invoke(
    {
        "input": question
    }
)

# sql_result contains raw rows + agent reasoning
query_output = sql_result["output"]

# -----------------------------
# 8. Summarization Prompt
# -----------------------------
summary_prompt = PromptTemplate(
    input_variables=["result"],
    template="""
You are a business analyst.

Summarize the following SQL query result in clear, concise business language.
Highlight key insights.

SQL Result:
{result}
"""
)

summary_chain = summary_prompt | llm

summary = summary_chain.invoke(
    {"result": query_output}
)

# -----------------------------
# 9. Final Output
# -----------------------------
print("\n--- RAW QUERY RESULT ---")
print(query_output)

print("\n--- BUSINESS SUMMARY ---")
print(summary.content)
