from toolbox_core import ToolboxSyncClient
from google.adk.agents.llm_agent import LlmAgent

bigquery_toolbox = ToolboxSyncClient("http://127.0.0.1:5000")
bigquery_toolset = bigquery_toolbox.load_toolset('bq_base_toolset')

root_agent = LlmAgent(
   model="gemini-2.0-flash",
   name="bigquery_agent",
   description=(
       "Agent that answers questions about BigQuery data by executing SQL queries"
   ),
   instruction=""" You are a data analysis agent with access to several BigQuery tools. 
   Make use of those tools to answer the user's questions.
   -> use `get_data_from_table` to retrive data for the generic request
   -> use `get_gb_consume_data` to retrive data about consume on bq
   -> use `get_gb_consume_data_with_detail` to retrive data about consume on bq whith query detail

   -> use `bigquery_get_table_info` to get metadata about the table
   Respond clearly, no tool name, no sql code, just insigths
   """,
   tools=bigquery_toolset
)