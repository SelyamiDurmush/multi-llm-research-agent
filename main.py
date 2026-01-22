from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from tools import search_tool, wikipedia_tool

# Load environment variables from .env file
load_dotenv()

# specify all of the field that I want in the response from the LLM model
class SearchResponseModel(BaseModel):
    topic: str
    summary: str
    source_urls: list[str] = Field(default_factory=list)
    tools_used: list[str] = Field(default_factory=list)

language_models = {
    "openai": {
        "enabled": False,
        "client": lambda: ChatOpenAI(model_name="gpt-3.5-turbo")
    },
    "gemini": {
        "enabled": True,
        "client": lambda: ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    },
    "anthropic": {
        "enabled": False,
        "client": lambda: ChatAnthropic(model_name="claude-3-5-sonnet-20241022")
    }
}

# parser using pydantic model to structure the response from the LLM
parser  = PydanticOutputParser(pydantic_object=SearchResponseModel) 

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            "You are a research assistant that will help generate a research paper."
            Answer the user's query in this format and use necessary tools to gather information.
            Wrap the output in this format and provide no other text\n{format_instructions}.
            """,   
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())


tools = [search_tool, wikipedia_tool]

agent = create_tool_calling_agent(
    llm=next(model["client"]() for model in language_models.values() if model["enabled"]), # select the first enabled LLM
    tools=tools,
    prompt=prompt,
)

query = "Toolbox for Developing Physics-Informed Neural Networks for Inverter Control Systems and how to use KANs for interpretability and explainability in this context?"

agent_executer = AgentExecutor(agent=agent, tools=tools, verbose=False)
raw_response = agent_executer.invoke({"query": query})

try:
    output = raw_response["output"]
    # Some providers (e.g. Google GenAI) return output as a list of content blocks
    # We normalize it into a single readable string
    if isinstance(output, list):
        normalized_text = []

        for block in output:
            if isinstance(block, dict):
                normalized_text.append(block.get("text", ""))
            else:
                normalized_text.append(str(block))

        output = "\n".join(normalized_text)
    else:
        output = str(output)

    structured_response = parser.parse(output)
    print(structured_response)

except Exception as e:
    print("Error parsing response:", e, "Raw response was:", raw_response["output"])